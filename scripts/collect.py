"""CLI entry point for archiving independent personal security blog posts."""

from __future__ import annotations

import argparse
import datetime as dt
import shutil
import sys
import time
from pathlib import Path
from typing import Any

import httpx

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.build_index import build_all_indexes
from scripts.common import (
    ARTICLES_DIR,
    CONFIG_DIR,
    ArticleRecord,
    dump_frontmatter,
    find_blog_profile,
    guess_category,
    is_blocked_domain,
    iter_articles,
    load_blocklist,
    load_blogs,
    load_categories,
    normalize_url,
    sanitize_slug,
    sha256_text,
)
from scripts.extractor import extract_article
from scripts.image_handler import (
    DEFAULT_USER_AGENT,
    download_and_localize_images,
    rewrite_markdown_images,
)


class CollectError(RuntimeError):
    """Domain-level error during article collection."""


def fetch_html(url: str, timeout: float = 25.0, client: httpx.Client | None = None) -> tuple[str, str]:
    """Fetch article HTML with retries; return (html_text, final_url)."""
    headers = {
        "User-Agent": DEFAULT_USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    }
    owns_client = client is None
    http = client or httpx.Client(follow_redirects=True, timeout=timeout, headers=headers)
    try:
        last_exc: Exception | None = None
        for attempt in range(3):
            try:
                resp = http.get(url, headers=headers)
                resp.raise_for_status()
                # Respect UTF-8 by default if charset is missing/ISO-8859-1 on Chinese blogs
                if not resp.encoding or resp.encoding.lower() in ("iso-8859-1", "latin-1"):
                    resp.encoding = resp.apparent_encoding or "utf-8"
                return resp.text, str(resp.url)
            except Exception as exc:
                last_exc = exc
                if attempt < 2:
                    time.sleep(1.0 * (attempt + 1))
        raise CollectError(f"抓取网页失败 ({url}): {last_exc}") from last_exc
    finally:
        if owns_client:
            http.close()


def _find_existing_by_url(canonical_url: str, articles_dir: Path) -> ArticleRecord | None:
    for rec in iter_articles(articles_dir):
        existing_url = str(rec.meta.get("source_url", "")).strip()
        if existing_url and normalize_url(existing_url) == canonical_url:
            return rec
    return None


def _build_attribution_header(meta: dict[str, Any]) -> str:
    author = meta.get("author", "unknown")
    blog_name = meta.get("blog_name", "")
    blog_url = meta.get("blog_url", "")
    if blog_name and blog_url:
        author_line = f"{author}（[{blog_name}]({blog_url})）"
    elif blog_name:
        author_line = f"{author}（{blog_name}）"
    else:
        author_line = str(author)

    pub = meta.get("published_at") or "未知"
    arch = meta.get("archived_at") or ""
    source = meta.get("source_url") or ""

    return (
        f"> **原文标题**：{meta.get('title', '')}\n"
        f"> **作者 / 博客**：{author_line}\n"
        f"> **原文链接**：<{source}>\n"
        f"> **发布日期**：{pub} ｜ **归档日期**：{arch}\n"
        f"> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。"
        f"如原作者不希望被收录，请提交 Issue，我们将第一时间移除。\n\n"
        f"---\n\n"
    )


def collect_one(
    url: str,
    *,
    category: str | None = None,
    tags: list[str] | None = None,
    author_override: str | None = None,
    blog_name_override: str | None = None,
    published_at_override: str | None = None,
    local_html_path: Path | None = None,
    compress_webp: bool = True,
    force: bool = False,
    allow_blocked: bool = False,
    repo_root: Path = REPO_ROOT,
    http_client: httpx.Client | None = None,
) -> dict[str, Any]:
    """Collect a single personal blog article and write its Page Bundle to articles/."""
    config_dir = repo_root / "config"
    articles_dir = repo_root / "articles"

    categories = load_categories(config_dir)
    valid_cat_ids = {str(c["id"]) for c in categories}
    blogs = load_blogs(config_dir)
    blocklist = load_blocklist(config_dir)

    if category and category not in valid_cat_ids:
        raise CollectError(f"无效的分类 '{category}'，可选值：{', '.join(sorted(valid_cat_ids))}")

    # 1. Block major forums & aggregators unless explicitly allowed
    if not allow_blocked:
        blocked, matched = is_blocked_domain(url, blocklist)
        if blocked:
            raise CollectError(
                f"链接域名命中大型论坛/聚合平台拦截规则 ({matched})。"
                f"本仓库仅收录独立个人安全博客（如需强行收录请加 --allow-blocked）。"
            )

    # 2. Respect explicit opt-out in config/blogs.yml
    profile = find_blog_profile(url, blogs)
    if profile and profile.get("allow_archive") is False:
        raise CollectError(
            f"该独立博客 ({profile.get('domain')}) 在 config/blogs.yml 中标记为 allow_archive: false（禁止收录）。"
        )

    canonical_input_url = normalize_url(url)
    existing = _find_existing_by_url(canonical_input_url, articles_dir)
    if existing and not force:
        raise CollectError(
            f"文章已存在，跳过重复抓取：{existing.index_path.relative_to(repo_root).as_posix()}（如需覆盖请加 --force）"
        )

    # 3. Load HTML (from local file or HTTP)
    if local_html_path is not None:
        if not local_html_path.exists():
            raise CollectError(f"本地 HTML 文件不存在：{local_html_path}")
        html_content = local_html_path.read_text(encoding="utf-8", errors="replace")
        final_url = url
    else:
        html_content, final_url = fetch_html(url, client=http_client)
        # Re-check canonical URL after redirects
        canonical_final = normalize_url(final_url)
        if canonical_final != canonical_input_url:
            existing_final = _find_existing_by_url(canonical_final, articles_dir)
            if existing_final and not force:
                raise CollectError(
                    f"重定向后文章已存在：{existing_final.index_path.relative_to(repo_root).as_posix()}（如需覆盖请加 --force）"
                )
            existing = existing or existing_final

    # 4. Extract Markdown + metadata
    extracted = extract_article(html_content, final_url, blogs_config=blogs)
    if len(extracted.markdown_body.strip()) < 40:
        raise CollectError(
            "提取到的正文内容过短（<40 字符），该页面可能是纯前端动态渲染或需要人机验证。"
            "建议在浏览器打开后保存为本地 HTML，再用 --local-html 导入。"
        )

    author = (author_override or "").strip() or extracted.author
    blog_name = (blog_name_override or "").strip() or extracted.blog_name
    published_at = (published_at_override or "").strip() or extracted.published_at
    today_str = dt.date.today().isoformat()

    # Merge user tags + extracted tags (deduplicated)
    merged_tags: list[str] = []
    seen_tags: set[str] = set()
    for t in [*(tags or []), *extracted.tags]:
        cleaned = t.strip().lstrip("#")
        if cleaned and cleaned.lower() not in seen_tags:
            seen_tags.add(cleaned.lower())
            merged_tags.append(cleaned)

    chosen_category = category or guess_category(
        extracted.title, merged_tags, extracted.summary, categories
    )

    # 5. Prepare Page Bundle directory
    date_prefix = published_at or today_str
    author_slug = sanitize_slug(author, max_len=24, fallback="author")
    title_slug = sanitize_slug(extracted.title, max_len=48, fallback="post")
    bundle_name = f"{date_prefix}_{author_slug}_{title_slug}"

    target_dir = articles_dir / chosen_category / bundle_name
    if existing and force:
        # Clean previous directory before rewriting
        if existing.article_dir.exists():
            shutil.rmtree(existing.article_dir)
        target_dir = articles_dir / chosen_category / bundle_name
    elif target_dir.exists():
        # Avoid folder name collision for distinct URLs with same title/date
        suffix = sha256_text(final_url)[-6:]
        target_dir = articles_dir / chosen_category / f"{bundle_name}-{suffix}"

    target_dir.mkdir(parents=True, exist_ok=True)

    # 6. Download & optimize images locally
    img_result = download_and_localize_images(
        image_urls=extracted.image_urls,
        article_dir=target_dir,
        referer_url=final_url,
        compress_webp=compress_webp,
        client=http_client,
    )
    localized_body = rewrite_markdown_images(extracted.markdown_body, img_result.url_map)

    meta: dict[str, Any] = {
        "title": extracted.title,
        "author": author,
        "blog_name": blog_name,
        "blog_url": extracted.blog_url,
        "source_url": normalize_url(final_url),
        "published_at": published_at or today_str,
        "archived_at": today_str,
        "category": chosen_category,
        "tags": merged_tags,
        "summary": extracted.summary,
        "license": extracted.license,
        "content_hash": sha256_text(localized_body),
    }

    full_body = _build_attribution_header(meta) + localized_body
    index_path = target_dir / "index.md"
    index_path.write_text(dump_frontmatter(meta, full_body), encoding="utf-8")

    return {
        "title": extracted.title,
        "author": author,
        "blog_name": blog_name,
        "category": chosen_category,
        "source_url": meta["source_url"],
        "index_path": index_path,
        "rel_path": index_path.relative_to(repo_root).as_posix(),
        "images_total": len(extracted.image_urls),
        "images_downloaded": img_result.downloaded,
        "images_failed": img_result.failed,
        "saved_bytes": img_result.saved_bytes,
    }


def _parse_batch_file(batch_path: Path) -> list[tuple[str, str | None, list[str]]]:
    entries: list[tuple[str, str | None, list[str]]] = []
    for raw_line in batch_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        url = parts[0]
        cat = parts[1] if len(parts) > 1 and parts[1] else None
        tags = (
            [t.strip() for t in parts[2].replace("，", ",").split(",") if t.strip()]
            if len(parts) > 2 and parts[2]
            else []
        )
        entries.append((url, cat, tags))
    return entries


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="抓取简体中文独立个人网络安全博客并归档为本地 Markdown + WebP 图片包"
    )
    parser.add_argument("url", nargs="?", help="个人博客文章 URL")
    parser.add_argument("--batch", type=Path, help="批量 URL 文本文件（支持 `URL | 分类 | 标签1,标签2`）")
    parser.add_argument("--local-html", type=Path, help="从浏览器另存的本地 HTML 文件导入")
    parser.add_argument("--source-url", help="配合 --local-html 使用的原文章 URL")
    parser.add_argument("-c", "--category", help="指定一级安全分类目录 ID（见 config/categories.yml）")
    parser.add_argument("-t", "--tags", default="", help="逗号分隔的技术标签，如 'Java,反序列化'")
    parser.add_argument("--author", help="手动覆盖博主昵称")
    parser.add_argument("--blog-name", help="手动覆盖博客名称")
    parser.add_argument("--published-at", help="手动覆盖发表日期 (YYYY-MM-DD)")
    parser.add_argument("--no-compress", action="store_true", help="禁用 WebP 压缩，保留原始图片格式")
    parser.add_argument("--force", action="store_true", help="若原文链接已存在，强制重新抓取覆盖")
    parser.add_argument("--allow-blocked", action="store_true", help="允许绕过大论坛黑名单拦截")
    parser.add_argument("--skip-index", action="store_true", help="抓取后不自动重建 README 与 indexes/")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    user_tags = [t.strip() for t in args.tags.replace("，", ",").split(",") if t.strip()]
    compress_webp = not args.no_compress

    tasks: list[tuple[str, str | None, list[str], Path | None]] = []
    if args.batch:
        if not args.batch.exists():
            print(f"[ERROR] 批量文件不存在: {args.batch}", file=sys.stderr)
            return 2
        for url, cat, row_tags in _parse_batch_file(args.batch):
            tasks.append((url, cat or args.category, row_tags or user_tags, None))
    elif args.local_html:
        src = args.source_url or args.url
        if not src:
            print("[ERROR] 使用 --local-html 时必须提供 --source-url 或文章 URL", file=sys.stderr)
            return 2
        tasks.append((src, args.category, user_tags, args.local_html))
    elif args.url:
        tasks.append((args.url, args.category, user_tags, None))
    else:
        print("[ERROR] 请提供文章 URL、--batch 或 --local-html 参数（运行 -h 查看帮助）", file=sys.stderr)
        return 2

    succeeded = 0
    failed = 0
    for url, cat, tags, local_html in tasks:
        try:
            res = collect_one(
                url,
                category=cat,
                tags=tags,
                author_override=args.author,
                blog_name_override=args.blog_name,
                published_at_override=args.published_at,
                local_html_path=local_html,
                compress_webp=compress_webp,
                force=args.force,
                allow_blocked=args.allow_blocked,
            )
            succeeded += 1
            saved_kb = res["saved_bytes"] / 1024.0
            print(
                f"[OK] 已归档: {res['title']}\n"
                f"     路径: {res['rel_path']}\n"
                f"     作者: {res['author']} ({res['blog_name']}) | 分类: {res['category']}\n"
                f"     图片: {res['images_downloaded']}/{res['images_total']} 本地化"
                + (f" (WebP 节省 {saved_kb:.1f} KB)" if res["saved_bytes"] > 0 else "")
            )
            if res["images_failed"]:
                for img_url, err in res["images_failed"]:
                    print(f"     [WARN] 图片下载失败（保留原链）: {img_url} -> {err}")
        except CollectError as exc:
            failed += 1
            print(f"[ERROR] {url} -> {exc}", file=sys.stderr)

    if succeeded > 0 and not args.skip_index:
        build_all_indexes(REPO_ROOT)
        print("[OK] 已自动更新 README.md 与 indexes/*.md")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
