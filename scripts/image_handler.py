"""Image downloader, validator, and lossless/high-quality WebP optimizer."""

from __future__ import annotations

import argparse
import io
import mimetypes
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

import httpx
from PIL import Image, ImageOps, ImageSequence

DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

# Images wider than this will be smoothly downscaled while keeping aspect ratio.
MAX_IMAGE_WIDTH = 1080
WEBP_QUALITY = 65
MAX_IMAGE_BYTES = 25 * 1024 * 1024  # 25 MB safety limit per image
MAX_SAVED_IMAGE_BYTES = 44_500_000  # Must fit cleanly inside <= 45 MB git batch commits
ANIMATED_GIF_WEBP_THRESHOLD = 512 * 1024  # 512 KB

EXT_BY_CONTENT_TYPE = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/webp": ".webp",
    "image/gif": ".gif",
    "image/svg+xml": ".svg",
    "image/bmp": ".bmp",
    "image/avif": ".avif",
}


@dataclass
class ImageProcessResult:
    """Summary of localized image downloads for an article."""

    url_map: dict[str, str]
    downloaded: int
    failed: list[tuple[str, str]]
    saved_bytes: int


def _is_svg_bytes(data: bytes, content_type: str, url: str) -> bool:
    if "svg" in content_type.lower() or urlsplit(url).path.lower().endswith(".svg"):
        head = data[:512].lstrip().lower()
        return b"<svg" in head or head.startswith(b"<?xml")
    return False


def _detect_raw_ext(data: bytes, content_type: str, url: str) -> str:
    ct = content_type.split(";")[0].strip().lower()
    if ct in EXT_BY_CONTENT_TYPE:
        return EXT_BY_CONTENT_TYPE[ct]
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith((b"GIF87a", b"GIF89a")):
        return ".gif"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    path_ext = Path(urlsplit(url).path).suffix.lower()
    if path_ext in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".bmp", ".avif"}:
        return ".jpg" if path_ext == ".jpeg" else path_ext
    guessed, _ = mimetypes.guess_type(url)
    return EXT_BY_CONTENT_TYPE.get(guessed or "", ".png")


def _looks_like_html_or_text(data: bytes, content_type: str) -> bool:
    ct = content_type.split(";")[0].strip().lower()
    if ct.startswith("text/html") or ct == "application/json":
        return True
    head = data[:256].lstrip().lower()
    if head.startswith((b"<!doctype html", b"<html", b"<head", b"<body", b'{"')):
        return True
    return False


def _encode_animated_webp(img: Image.Image) -> bytes | None:
    """Try converting an animated GIF into animated WebP; return None on failure."""
    try:
        frames: list[Image.Image] = []
        durations: list[int] = []
        default_dur = int(img.info.get("duration", 100) or 100)
        for frame in ImageSequence.Iterator(img):
            dur = int(frame.info.get("duration", default_dur) or default_dur)
            durations.append(max(10, dur))
            rgba = frame.convert("RGBA")
            if rgba.width > MAX_IMAGE_WIDTH:
                ratio = MAX_IMAGE_WIDTH / float(rgba.width)
                new_height = max(1, int(rgba.height * ratio))
                rgba = rgba.resize((MAX_IMAGE_WIDTH, new_height), Image.Resampling.LANCZOS)
            frames.append(rgba)
        if not frames:
            return None
        loop = int(img.info.get("loop", 0) or 0)
        buf = io.BytesIO()
        frames[0].save(
            buf,
            format="WEBP",
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=loop,
            quality=WEBP_QUALITY,
            method=4,
        )
        return buf.getvalue()
    except Exception:
        return None


def _encode_static_webp(img: Image.Image) -> tuple[bytes, int]:
    """Normalize orientation, resize if wider than MAX_IMAGE_WIDTH, and encode static WebP.

    Returns (webp_bytes, original_width_after_exif_transpose).
    """
    transposed = ImageOps.exif_transpose(img)
    orig_width = transposed.width
    resized = transposed
    if transposed.width > MAX_IMAGE_WIDTH:
        ratio = MAX_IMAGE_WIDTH / float(transposed.width)
        new_height = max(1, int(transposed.height * ratio))
        resized = transposed.resize((MAX_IMAGE_WIDTH, new_height), Image.Resampling.LANCZOS)

    if resized.mode not in ("RGB", "RGBA"):
        resized = resized.convert("RGBA" if "A" in resized.getbands() else "RGB")

    buf = io.BytesIO()
    resized.save(buf, format="WEBP", quality=WEBP_QUALITY, method=4)
    return buf.getvalue(), orig_width


def _write_validated_image(target_path: Path, payload: bytes) -> None:
    if len(payload) > MAX_SAVED_IMAGE_BYTES:
        raise ValueError(
            f"saved image exceeds {MAX_SAVED_IMAGE_BYTES:,} byte limit ({len(payload):,} bytes)"
        )
    target_path.write_bytes(payload)
    try:
        actual_size = target_path.stat().st_size
        if actual_size > MAX_SAVED_IMAGE_BYTES:
            target_path.unlink(missing_ok=True)
            raise ValueError(
                f"saved image file exceeds {MAX_SAVED_IMAGE_BYTES:,} byte limit ({actual_size:,} bytes)"
            )
    except OSError:
        target_path.unlink(missing_ok=True)
        raise


def _save_image_bytes(
    data: bytes,
    content_type: str,
    url: str,
    images_dir: Path,
    index: int,
    compress_webp: bool = True,
) -> tuple[str, int]:
    """Validate and save one image into images_dir; return (filename, saved_bytes)."""
    if not data:
        raise ValueError("empty response body")
    if len(data) > MAX_IMAGE_BYTES:
        raise ValueError(f"image exceeds safety limit ({len(data)} bytes)")
    if len(data) > MAX_SAVED_IMAGE_BYTES:
        raise ValueError(f"image exceeds {MAX_SAVED_IMAGE_BYTES:,} byte limit ({len(data):,} bytes)")
    if _looks_like_html_or_text(data, content_type):
        raise ValueError(f"non-image payload returned (Content-Type={content_type!r})")

    images_dir.mkdir(parents=True, exist_ok=True)
    prefix = f"{index:02d}"

    # Keep SVG untouched
    if _is_svg_bytes(data, content_type, url):
        filename = f"{prefix}.svg"
        _write_validated_image(images_dir / filename, data)
        return filename, 0

    # Validate raster image with Pillow
    try:
        img = Image.open(io.BytesIO(data))
        img.load()
    except Exception as exc:
        raise ValueError(f"invalid image bytes: {exc}") from exc

    is_animated = bool(getattr(img, "is_animated", False)) and getattr(img, "n_frames", 1) > 1
    raw_ext = _detect_raw_ext(data, content_type, url)

    if is_animated:
        if compress_webp and raw_ext == ".gif" and len(data) > ANIMATED_GIF_WEBP_THRESHOLD:
            anim_webp = _encode_animated_webp(img)
            if anim_webp is not None and len(anim_webp) < len(data):
                filename = f"{prefix}.webp"
                _write_validated_image(images_dir / filename, anim_webp)
                return filename, len(data) - len(anim_webp)
        filename = f"{prefix}{raw_ext}"
        _write_validated_image(images_dir / filename, data)
        return filename, 0

    # Preserve original format when compression is explicitly disabled
    if not compress_webp:
        filename = f"{prefix}{raw_ext}"
        _write_validated_image(images_dir / filename, data)
        return filename, 0

    webp_bytes, orig_width = _encode_static_webp(img)

    # If the source was already a smaller WebP/PNG/JPG within width limit, keep whichever is smaller
    if raw_ext in (".webp", ".png", ".jpg") and len(data) < len(webp_bytes) and orig_width <= MAX_IMAGE_WIDTH:
        filename = f"{prefix}{raw_ext}"
        _write_validated_image(images_dir / filename, data)
        return filename, 0

    filename = f"{prefix}.webp"
    _write_validated_image(images_dir / filename, webp_bytes)
    saved = max(0, len(data) - len(webp_bytes))
    return filename, saved


_PERMANENT_HTTP_STATUS = frozenset({400, 401, 403, 404, 410, 451})
_DEAD_HOST_THRESHOLD = 3
_MAX_CONCURRENT_IMAGES = 6


def _fetch_single_image(
    http: httpx.Client,
    url: str,
    headers: dict[str, str],
    base_timeout: float,
    dead_host_counts: dict[str, int],
    dead_host_lock: threading.Lock,
) -> tuple[bytes, str, str]:
    """Fetch one image with fast fail on permanent errors and dead-host timeout throttling."""
    host = (urlsplit(url).hostname or "").lower()
    with dead_host_lock:
        is_degraded = bool(host and dead_host_counts.get(host, 0) >= _DEAD_HOST_THRESHOLD)

    max_attempts = 1 if is_degraded else 2
    req_kwargs: dict[str, object] = {"headers": headers}
    if is_degraded and isinstance(http, httpx.Client):
        short_t = min(3.0, base_timeout)
        req_kwargs["timeout"] = httpx.Timeout(short_t, connect=min(2.0, short_t), read=short_t)

    last_err = ""
    for attempt in range(max_attempts):
        try:
            resp = http.get(url, **req_kwargs)
            if resp.status_code == 403 and attempt == 0:
                # Retry once without Referer for CDNs that reject cross-origin referer
                no_ref_kwargs = dict(req_kwargs)
                no_ref_kwargs["headers"] = {"User-Agent": DEFAULT_USER_AGENT}
                resp = http.get(url, **no_ref_kwargs)
            resp.raise_for_status()
            if host:
                with dead_host_lock:
                    dead_host_counts[host] = 0
            return resp.content, resp.headers.get("content-type", ""), ""
        except httpx.HTTPStatusError as exc:
            last_err = str(exc)
            if exc.response.status_code in _PERMANENT_HTTP_STATUS:
                break
            if attempt + 1 < max_attempts:
                time.sleep(0.3)
        except (httpx.TimeoutException, httpx.ConnectError) as exc:
            last_err = str(exc)
            now_degraded = False
            if host:
                with dead_host_lock:
                    new_count = dead_host_counts.get(host, 0) + 1
                    dead_host_counts[host] = new_count
                    now_degraded = new_count >= _DEAD_HOST_THRESHOLD
            if now_degraded:
                break
            if attempt + 1 < max_attempts:
                time.sleep(0.3)
        except Exception as exc:
            last_err = str(exc)
            if attempt + 1 < max_attempts:
                time.sleep(0.3)

    return b"", "", last_err


def download_and_localize_images(
    image_urls: list[str],
    article_dir: Path,
    referer_url: str,
    compress_webp: bool = True,
    timeout: float = 20.0,
    client: httpx.Client | None = None,
) -> ImageProcessResult:
    """Download all article images to <article_dir>/images/ and return URL -> relative path mapping."""
    url_map: dict[str, str] = {}
    failed: list[tuple[str, str]] = []
    saved_bytes = 0
    downloaded = 0

    unique_urls = list(dict.fromkeys(image_urls))
    if not unique_urls:
        return ImageProcessResult(url_map=url_map, downloaded=0, failed=failed, saved_bytes=0)

    images_dir = article_dir / "images"
    headers = {
        "User-Agent": DEFAULT_USER_AGENT,
        "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
        "Referer": referer_url,
    }

    owns_client = client is None
    if owns_client:
        http_timeout = httpx.Timeout(
            timeout,
            connect=min(5.0, timeout),
            read=min(12.0, timeout),
        )
        http = httpx.Client(
            follow_redirects=True,
            timeout=http_timeout,
            limits=httpx.Limits(max_connections=20, max_keepalive_connections=10),
            headers=headers,
        )
    else:
        http = client

    dead_host_counts: dict[str, int] = {}
    dead_host_lock = threading.Lock()

    try:
        can_parallel = len(unique_urls) > 1 and (owns_client or type(http) is httpx.Client)
        if can_parallel:
            max_workers = min(_MAX_CONCURRENT_IMAGES, len(unique_urls))
            with ThreadPoolExecutor(max_workers=max_workers) as pool:
                futures = [
                    pool.submit(
                        _fetch_single_image,
                        http,
                        url,
                        headers,
                        timeout,
                        dead_host_counts,
                        dead_host_lock,
                    )
                    for url in unique_urls
                ]
                fetched = [fut.result() for fut in futures]
        else:
            fetched = [
                _fetch_single_image(
                    http,
                    url,
                    headers,
                    timeout,
                    dead_host_counts,
                    dead_host_lock,
                )
                for url in unique_urls
            ]

        img_idx = 0
        for url, (data, ct, last_err) in zip(unique_urls, fetched):
            if last_err:
                failed.append((url, last_err))
                continue

            try:
                img_idx += 1
                filename, saved = _save_image_bytes(
                    data=data,
                    content_type=ct,
                    url=url,
                    images_dir=images_dir,
                    index=img_idx,
                    compress_webp=compress_webp,
                )
                url_map[url] = f"./images/{filename}"
                downloaded += 1
                saved_bytes += saved
            except Exception as exc:
                img_idx -= 1
                failed.append((url, str(exc)))
    finally:
        if owns_client:
            http.close()

    return ImageProcessResult(
        url_map=url_map,
        downloaded=downloaded,
        failed=failed,
        saved_bytes=saved_bytes,
    )


def rewrite_markdown_images(markdown_body: str, url_map: dict[str, str]) -> str:
    """Replace remote image URLs in Markdown with localized ./images/ paths."""
    if not url_map:
        return markdown_body

    def _lookup(cand: str) -> str | None:
        if cand in url_map:
            return url_map[cand]
        pct = cand.replace(" ", "%20")
        if pct in url_map:
            return url_map[pct]
        sp = cand.replace("%20", " ")
        if sp in url_map:
            return url_map[sp]
        uq = unquote(cand)
        if uq in url_map:
            return url_map[uq]
        return None

    def _split_dest_and_title(inner: str) -> tuple[str, str]:
        stripped = inner.strip()
        if not stripped:
            return "", ""
        if stripped.startswith("<"):
            end_ang = -1
            idx = 1
            while idx < len(stripped):
                ch = stripped[idx]
                if ch == "\\":
                    idx += 2
                    continue
                if ch == ">":
                    end_ang = idx
                    break
                idx += 1
            if end_ang != -1:
                dest = stripped[1:end_ang]
                rest = stripped[end_ang + 1 :].strip()
                return dest, (f" {rest}" if rest else "")

        if _lookup(stripped) is not None:
            return stripped, ""

        title_m = re.search(r'\s+("(?:\\.|[^"])*"|\'(?:\\.|[^\'])*\'|\([^)]*\))\s*$', stripped)
        if title_m:
            cand_dest = stripped[: title_m.start()].rstrip()
            if cand_dest:
                return cand_dest, f" {title_m.group(1)}"

        parts = stripped.split(None, 1)
        return parts[0], (f" {parts[1]}" if len(parts) > 1 else "")

    out: list[str] = []
    n = len(markdown_body)
    pos = 0

    while pos < n:
        start = markdown_body.find("![", pos)
        if start == -1:
            out.append(markdown_body[pos:])
            break

        out.append(markdown_body[pos:start])

        # Parse balanced/escaped [alt]
        k = start + 2
        close_bracket = -1
        while k < n:
            ch = markdown_body[k]
            if ch == "\\":
                k += 2
                continue
            if ch == "]":
                close_bracket = k
                break
            if ch == "\n" and k + 1 < n and markdown_body[k + 1] == "\n":
                break
            k += 1

        if close_bracket == -1 or close_bracket + 1 >= n or markdown_body[close_bracket + 1] != "(":
            out.append("![")
            pos = start + 2
            continue

        alt = markdown_body[start + 2 : close_bracket]

        # Parse balanced (...) destination, ignoring escaped chars and quotes/angle brackets
        paren_start = close_bracket + 1
        k = paren_start + 1
        depth = 1
        in_angle = False
        in_quote = ""
        close_paren = -1

        while k < n:
            ch = markdown_body[k]
            if ch == "\\":
                k += 2
                continue
            if in_quote:
                if ch == in_quote:
                    in_quote = ""
            elif in_angle:
                if ch == ">":
                    in_angle = False
            else:
                if ch == "<":
                    in_angle = True
                elif ch in ('"', "'") and k > paren_start + 1 and markdown_body[k - 1].isspace():
                    in_quote = ch
                elif ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
                    if depth == 0:
                        close_paren = k
                        break
                elif ch == "\n" and k + 1 < n and markdown_body[k + 1] == "\n":
                    break
            k += 1

        if close_paren == -1:
            out.append("![")
            pos = start + 2
            continue

        inner = markdown_body[paren_start + 1 : close_paren]
        target_url, title_suffix = _split_dest_and_title(inner)
        mapped = _lookup(target_url) if target_url else None
        if mapped is not None:
            out.append(f"![{alt}]({mapped}{title_suffix})")
        else:
            out.append(markdown_body[start : close_paren + 1])
        pos = close_paren + 1

    return "".join(out)


def recompress_articles_images(articles_dir: Path) -> dict[str, int]:
    """Re-optimize existing archived images under MAX_IMAGE_WIDTH and WEBP_QUALITY."""
    stats: dict[str, int] = {
        "articles_scanned": 0,
        "images_scanned": 0,
        "images_recompressed": 0,
        "images_converted_ext": 0,
        "images_skipped": 0,
        "images_failed": 0,
        "bytes_before": 0,
        "bytes_after": 0,
        "bytes_saved": 0,
    }
    if not articles_dir.exists():
        return stats

    for article_dir in sorted(articles_dir.glob("*/*")):
        if not article_dir.is_dir():
            continue
        images_dir = article_dir / "images"
        if not images_dir.is_dir():
            continue

        stats["articles_scanned"] += 1
        index_path = article_dir / "index.md"
        index_text: str | None = None
        if index_path.is_file():
            try:
                index_text = index_path.read_text(encoding="utf-8")
            except OSError as exc:
                print(f"[WARN] 跳过无法读取的文章索引 {index_path}: {exc}", file=sys.stderr)
                continue

        pending_ext_changes: list[tuple[Path, Path]] = []

        for img_path in sorted(images_dir.iterdir()):
            if not img_path.is_file() or img_path.is_symlink():
                continue
            ext = img_path.suffix.lower()
            if ext not in {".webp", ".png", ".jpg", ".jpeg", ".gif"}:
                continue

            try:
                data = img_path.read_bytes()
            except OSError as exc:
                print(f"[WARN] 跳过无法读取的图片 {img_path}: {exc}", file=sys.stderr)
                stats["images_failed"] += 1
                continue

            orig_size = len(data)
            stats["images_scanned"] += 1
            stats["bytes_before"] += orig_size

            try:
                img = Image.open(io.BytesIO(data))
                img.load()
            except Exception as exc:
                print(f"[WARN] 跳过无效图片 {img_path}: {exc}", file=sys.stderr)
                stats["images_failed"] += 1
                stats["bytes_after"] += orig_size
                continue

            is_animated = bool(getattr(img, "is_animated", False)) and getattr(img, "n_frames", 1) > 1
            new_bytes: bytes | None = None

            if is_animated:
                if ext == ".gif" and orig_size > ANIMATED_GIF_WEBP_THRESHOLD:
                    new_bytes = _encode_animated_webp(img)
                else:
                    stats["images_skipped"] += 1
                    stats["bytes_after"] += orig_size
                    continue
            else:
                try:
                    new_bytes, _ = _encode_static_webp(img)
                except Exception as exc:
                    print(f"[WARN] 图片重编码失败 {img_path}: {exc}", file=sys.stderr)
                    stats["images_failed"] += 1
                    stats["bytes_after"] += orig_size
                    continue

            if new_bytes is None or len(new_bytes) >= orig_size:
                stats["images_skipped"] += 1
                stats["bytes_after"] += orig_size
                continue

            if ext == ".webp":
                try:
                    img_path.write_bytes(new_bytes)
                    stats["images_recompressed"] += 1
                    stats["bytes_after"] += len(new_bytes)
                    stats["bytes_saved"] += orig_size - len(new_bytes)
                except OSError as exc:
                    print(f"[WARN] 写入重压缩图片失败 {img_path}: {exc}", file=sys.stderr)
                    stats["images_failed"] += 1
                    stats["bytes_after"] += orig_size
            else:
                target_path = img_path.with_suffix(".webp")
                if target_path.exists():
                    target_path = images_dir / f"{img_path.stem}-recomp.webp"
                    if target_path.exists():
                        stats["images_skipped"] += 1
                        stats["bytes_after"] += orig_size
                        continue
                try:
                    target_path.write_bytes(new_bytes)
                except OSError as exc:
                    print(f"[WARN] 写入转换图片失败 {target_path}: {exc}", file=sys.stderr)
                    stats["images_failed"] += 1
                    stats["bytes_after"] += orig_size
                    continue

                pending_ext_changes.append((img_path, target_path))
                stats["images_recompressed"] += 1
                stats["images_converted_ext"] += 1
                stats["bytes_after"] += len(new_bytes)
                stats["bytes_saved"] += orig_size - len(new_bytes)

        if pending_ext_changes:
            if index_text is not None:
                updated_text = index_text
                for old_p, new_p in pending_ext_changes:
                    pattern = re.compile(rf"\./images/{re.escape(old_p.name)}(?=[)\s\"'<>]|$)")
                    updated_text = pattern.sub(f"./images/{new_p.name}", updated_text)
                try:
                    index_path.write_text(updated_text, encoding="utf-8")
                    for old_p, _ in pending_ext_changes:
                        try:
                            old_p.unlink()
                        except OSError:
                            pass
                except OSError as exc:
                    print(f"[WARN] 更新文章索引失败 {index_path}: {exc}", file=sys.stderr)
                    for _, new_p in pending_ext_changes:
                        try:
                            new_p.unlink()
                        except OSError:
                            pass
            else:
                for old_p, _ in pending_ext_changes:
                    try:
                        old_p.unlink()
                    except OSError:
                        pass

    return stats


def _main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="图片本地化与存量 WebP 压缩优化工具")
    parser.add_argument("--recompress", action="store_true", help="对已归档文章图片执行安全重压缩")
    parser.add_argument(
        "--articles-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "articles",
        help="文章目录路径（默认仓库 articles/）",
    )
    args = parser.parse_args(argv)

    if not args.recompress:
        parser.print_help()
        return 0

    stats = recompress_articles_images(args.articles_dir)
    saved_mb = stats["bytes_saved"] / 1_000_000.0
    print(
        f"[OK] 图片重压缩完成：扫描 {stats['articles_scanned']} 篇文章 / {stats['images_scanned']} 张图片，"
        f"优化 {stats['images_recompressed']} 张（格式转 WebP {stats['images_converted_ext']} 张），"
        f"跳过 {stats['images_skipped']} 张，失败 {stats['images_failed']} 张，"
        f"累计节省 {saved_mb:.2f} MB ({stats['bytes_saved']:,} bytes)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
