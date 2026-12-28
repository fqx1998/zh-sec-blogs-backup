"""Image downloader, validator, and lossless/high-quality WebP optimizer."""

from __future__ import annotations

import io
import mimetypes
import re
import time
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from PIL import Image, ImageOps

DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

# Images wider than this will be smoothly downscaled while keeping aspect ratio.
MAX_IMAGE_WIDTH = 1920
WEBP_QUALITY = 85
MAX_IMAGE_BYTES = 25 * 1024 * 1024  # 25 MB safety limit per image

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
    if _looks_like_html_or_text(data, content_type):
        raise ValueError(f"non-image payload returned (Content-Type={content_type!r})")

    images_dir.mkdir(parents=True, exist_ok=True)
    prefix = f"{index:02d}"

    # Keep SVG untouched
    if _is_svg_bytes(data, content_type, url):
        filename = f"{prefix}.svg"
        (images_dir / filename).write_bytes(data)
        return filename, 0

    # Validate raster image with Pillow
    try:
        img = Image.open(io.BytesIO(data))
        img.load()
    except Exception as exc:
        raise ValueError(f"invalid image bytes: {exc}") from exc

    is_animated = bool(getattr(img, "is_animated", False)) and getattr(img, "n_frames", 1) > 1
    raw_ext = _detect_raw_ext(data, content_type, url)

    # Preserve animated GIFs or when compression is explicitly disabled
    if is_animated or not compress_webp:
        filename = f"{prefix}{raw_ext}"
        (images_dir / filename).write_bytes(data)
        return filename, 0

    # Normalize EXIF orientation and resize very wide screenshots
    img = ImageOps.exif_transpose(img)
    if img.width > MAX_IMAGE_WIDTH:
        ratio = MAX_IMAGE_WIDTH / float(img.width)
        new_height = max(1, int(img.height * ratio))
        img = img.resize((MAX_IMAGE_WIDTH, new_height), Image.Resampling.LANCZOS)

    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGBA" if "A" in img.getbands() else "RGB")

    buf = io.BytesIO()
    img.save(buf, format="WEBP", quality=WEBP_QUALITY, method=6)
    webp_bytes = buf.getvalue()

    # If the source was already a smaller WebP/PNG, keep whichever is smaller
    if raw_ext in (".webp", ".png", ".jpg") and len(data) < len(webp_bytes) and img.width <= MAX_IMAGE_WIDTH:
        filename = f"{prefix}{raw_ext}"
        (images_dir / filename).write_bytes(data)
        return filename, 0

    filename = f"{prefix}.webp"
    (images_dir / filename).write_bytes(webp_bytes)
    saved = max(0, len(data) - len(webp_bytes))
    return filename, saved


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

    if not image_urls:
        return ImageProcessResult(url_map=url_map, downloaded=0, failed=failed, saved_bytes=0)

    images_dir = article_dir / "images"
    headers = {
        "User-Agent": DEFAULT_USER_AGENT,
        "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
        "Referer": referer_url,
    }

    owns_client = client is None
    http = client or httpx.Client(follow_redirects=True, timeout=timeout, headers=headers)
    try:
        img_idx = 0
        for url in image_urls:
            if url in url_map:
                continue
            last_err = ""
            data = b""
            ct = ""
            for attempt in range(3):
                try:
                    resp = http.get(url, headers=headers)
                    if resp.status_code == 403 and attempt == 0:
                        # Retry once without Referer for CDNs that reject cross-origin referer
                        resp = http.get(url, headers={"User-Agent": DEFAULT_USER_AGENT})
                    resp.raise_for_status()
                    data = resp.content
                    ct = resp.headers.get("content-type", "")
                    last_err = ""
                    break
                except Exception as exc:
                    last_err = str(exc)
                    if attempt < 2:
                        time.sleep(0.8 * (attempt + 1))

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

    def _repl(match: re.Match[str]) -> str:
        alt = match.group(1)
        raw_url = match.group(2).strip()
        # Handle optional Markdown title syntax ![alt](url "title")
        parts = raw_url.split(None, 1)
        target_url = parts[0].strip("<>")
        title_suffix = f" {parts[1]}" if len(parts) > 1 else ""
        if target_url in url_map:
            return f"![{alt}]({url_map[target_url]}{title_suffix})"
        return match.group(0)

    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", _repl, markdown_body)
