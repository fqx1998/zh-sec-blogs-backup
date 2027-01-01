"""CLI entry point for archiving independent personal security blog posts."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
import time
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit

import httpx
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.build_index import build_all_indexes
from scripts.common import (
    ARTICLES_DIR,
    CONFIG_DIR,
    ArticleRecord,
    compute_author_boilerplate_tags,
    dump_frontmatter,
    dump_yaml_indented,
    extract_domain,
    find_blog_profile,
    get_repo_size_bytes,
    guess_category,
    is_blocked_domain,
    iter_articles,
    load_author_boilerplate_map,
    load_blocklist,
    load_blogs,
    load_categories,
    normalize_url,
    redact_push_protection_secrets,
    sanitize_slug,
    sha256_text,
)
from scripts.discover import discover_blog_articles
from scripts.extractor import detect_reprint_prohibition, extract_article
from scripts.image_handler import (
    DEFAULT_USER_AGENT,
    download_and_localize_images,
    rewrite_markdown_images,
)


MAX_INDEX_MD_BYTES = 44_500_000

_FUNCTIONAL_PAGE_TITLES = {
    "关于",
    "关于我",
    "友链",
    "友情链接",
    "归档",
    "文章归档",
    "留言板",
    "标签",
    "分类",
    "目录",
    "歌单",
    "影单",
    "追番",
    "相册",
    "招聘",
    "招新",
    "about",
    "about me",
    "friends",
    "friend links",
    "links",
    "archive",
    "archives",
    "tags",
    "categories",
    "guestbook",
    "recruitment",
    "项目",
    "项目列表",
    "赞助",
    "赞助我们",
    "sponsor",
    "donate",
    "projects",
}

_FUNCTIONAL_PATH_SEGMENT_RE = re.compile(
    r"(?:^|/)(?:about|about-me|friends?|friendlinks?|links?|archive|archives|tags?|categor(?:y|ies)|"
    r"guestbook|comments?|recruitment|recruit|careers?|life|social|box|personal|randomacg|"
    r"关于|关于我|友链|友情链接|归档|留言板|招聘)(?:\.html?)?$",
    re.IGNORECASE,
)


_FUNCTIONAL_PAGE_PATTERNS = (
    re.compile(r"^/index\.php/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/index(?:\.html?)?/?$", re.IGNORECASE),
    re.compile(
        r"^(?:.*/)?index\.php/(?:category|categories|tag|tags|author|authors|search|feed|rss|page/\d+)(?:/.*)?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:.*/)?index\.php/(?:archive|archives)(?:/(?:page/\d+|(?:19|20)\d{2}(?:/\d{2})?)?)?/?$",
        re.IGNORECASE,
    ),
    re.compile(r"^(?:/index\.php)?/(?:archive|archives)(?:/(?:page/\d+|(?:19|20)\d{2}(?:/\d{2})?)?)?/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/(?:19|20)\d{2}/\d{2}/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/atom(?:\.xml)?/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/page/(?:cc(?:/.*)?|tools(?:/.*)?|\d+)/?$", re.IGNORECASE),
    re.compile(
        r"^(?:/index\.php)?/page/(?:friends?|friendlinks?|links?|sponsor|donate|atom|rss|feed|projects?)(?:\.html?|/.*)?$",
        re.IGNORECASE,
    ),
    re.compile(r"^(?:/index\.php)?/(?:sponsor|sponsorship|donate|now|works)(?:\.html?|/)?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/blog/\d+/?$", re.IGNORECASE),
    re.compile(r"^(?:.*/)?google[0-9a-f]+\.html$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/directory/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/thanks(?:/index\.html?)?/?$", re.IGNORECASE),
    re.compile(r"^(?:.*/)?about-me(?:\.html?)?/?$", re.IGNORECASE),
    re.compile(r"^(?:.*/)?static/404(?:\.html?)?/?$", re.IGNORECASE),
    re.compile(r"^/images/.*\.html?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/box/nav(?:/index\.html?)?/?$", re.IGNORECASE),
    re.compile(
        r"^(?:/index\.php)?/(?:tags?|categories|category|collections?|series?|about|about-me|"
        r"friends?|friendlinks?|links?|comments?|guestbook|games?|movies?|music|cinemas?|"
        r"bangumis?|authors?|search|feed|rss|404|recruitment|recruit|careers?|join-?us|hiring|"
        r"fcircle|moments?|gallery|bb|shuoshuo|randomacg)(?:\.html?|/.*)?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:/index\.php)?/life(?:/(?:music|movies|games?|bangumis?|anime|acg|gallery|photos?|bb|shuoshuo)(?:\.html?|/.*)?)?/?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:/index\.php)?/social(?:/(?:link|links|friends?|fcircle|moments?)(?:\.html?|/.*)?)?/?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:/index\.php)?/box(?:/.*)?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:/index\.php)?/personal(?:/(?:bb|talk|shuoshuo|about|links?)(?:\.html?|/.*)?)?/?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:/index\.php)?/(?:友链|友情链接|留言板|图片墙|关于|关于我|归档|资源库|追番|追剧|游戏库|歌单|影单|碎碎念|说说|招聘|招新|加入我们)(?:\.html?|/page/\d+|/.*)?$"
    ),
)

_FUNCTIONAL_TITLE_PREFIX_RE = re.compile(
    r"^(?:归档|文章归档|友链|友情链接|留言板|标签|分类|关于|关于我|Archives?|Tags?|Categories|Friends?|Links?|Guestbook|Recruitment)\s*[-–—|·]\s*\S+",
    re.IGNORECASE,
)


def _detect_stub_or_functional_page(title: str, final_url: str, body: str) -> str:
    title_str = (title or "").strip()
    raw_path = re.sub(r"/{2,}", "/", unquote(urlsplit(final_url).path or "/"))
    final_path = raw_path.rstrip("/").lower() or "/"

    if final_path in ("/404", "/404.html", "/404.htm"):
        return f"404 页面 ({final_url})"
    for pat in _FUNCTIONAL_PAGE_PATTERNS:
        if pat.match(raw_path):
            return f"非文章功能页路径 ({final_url})"

    if re.match(r"^Redirecting\s+to:\s*", title_str, re.IGNORECASE):
        return f"重定向占位页 ({title_str!r})"
    if title_str in {"#", "404", "404 Not Found", "Page Not Found", "Not Found", "页面未找到"} or re.match(
        r"^404\b.*(?:not\s*found|未找到|不存在)", title_str, re.IGNORECASE
    ):
        return f"404/无效占位标题 ({title_str!r})"
    if _FUNCTIONAL_TITLE_PREFIX_RE.match(title_str):
        return f"非文章功能页标题 ({title_str!r})"

    title_low = title_str.lower()
    if title_low in _FUNCTIONAL_PAGE_TITLES:
        always_functional = {
            "友链", "友情链接", "归档", "文章归档", "留言板", "标签", "分类",
            "friends", "friend links", "links", "archive", "archives",
            "tags", "categories", "guestbook", "recruitment",
        }
        if (
            title_low in always_functional
            or _FUNCTIONAL_PATH_SEGMENT_RE.search(final_path)
            or len(body.strip()) < 400
        ):
            return f"非文章功能页 ({title_str!r}, {final_url})"
    return ""


class CollectError(RuntimeError):
    """Domain-level error during article collection."""


class DuplicateArticleError(CollectError):
    """Article already exists in the archive."""

    def __init__(self, message: str, existing_rel_path: str = "") -> None:
        super().__init__(message)
        self.existing_rel_path = existing_rel_path


class NonReprintError(CollectError):
    """Blog or article prohibits reprinting / archiving."""

    def __init__(self, message: str, reason: str = "") -> None:
        super().__init__(message)
        self.reason = reason


class BlockedDomainError(CollectError):
    """URL domain matches config/blocklist.yml."""

    def __init__(self, message: str, rule: str = "") -> None:
        super().__init__(message)
        self.rule = rule


class RepoBudgetError(CollectError):
    """Projected repository size exceeds configured --max-repo-mb limit."""


def _parse_retry_after(value: str | None, default: float) -> float:
    if not value:
        return default
    raw = value.strip()
    if raw.isdigit():
        return float(int(raw))
    try:
        target_dt = parsedate_to_datetime(raw)
        return max(0.0, target_dt.timestamp() - time.time())
    except Exception:
        return default


def fetch_html(
    url: str,
    timeout: float = 25.0,
    client: httpx.Client | None = None,
    *,
    min_interval: float = 0.0,
    last_request_ts: dict[str, float] | None = None,
) -> tuple[str, str]:
    """Fetch article HTML with polite rate limiting and retries; return (html_text, final_url)."""
    headers = {
        "User-Agent": DEFAULT_USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    }
    dom = extract_domain(url)
    owns_client = client is None
    http = client or httpx.Client(follow_redirects=True, timeout=timeout, headers=headers)
    try:
        last_exc: Exception | None = None
        for attempt in range(3):
            if min_interval > 0 and last_request_ts is not None and dom:
                if dom in last_request_ts:
                    elapsed = time.monotonic() - last_request_ts[dom]
                    if elapsed < min_interval:
                        time.sleep(min_interval - elapsed)
                last_request_ts[dom] = time.monotonic()

            try:
                resp = http.get(url, headers=headers)
                if resp.status_code in (429, 503):
                    retry_after = _parse_retry_after(
                        resp.headers.get("Retry-After"),
                        default=1.0 * (attempt + 1),
                    )
                    if retry_after > 15.0:
                        raise CollectError(
                            f"抓取网页失败 ({url}): HTTP {resp.status_code} Retry-After={retry_after:.1f}s 超过 15s 上限"
                        )
                    if attempt < 2:
                        time.sleep(min(15.0, max(0.0, retry_after)))
                        continue
                resp.raise_for_status()
                # Respect UTF-8 by default if charset is missing/ISO-8859-1 on Chinese blogs
                if not resp.encoding or resp.encoding.lower() in ("iso-8859-1", "latin-1"):
                    resp.encoding = resp.apparent_encoding or "utf-8"
                return resp.text, str(resp.url)
            except CollectError:
                raise
            except httpx.HTTPStatusError as exc:
                last_exc = exc
                if exc.response.status_code in (400, 401, 403, 404, 410):
                    break
                if attempt < 2:
                    time.sleep(1.0 * (attempt + 1))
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


def _lookup_existing(
    canonical_url: str,
    articles_dir: Path,
    existing_urls: dict[str, Path] | None,
) -> tuple[Path, Path] | None:
    if existing_urls is not None:
        hit = existing_urls.get(canonical_url)
        if hit is None:
            return None
        if hit.name == "index.md":
            return hit.parent, hit
        return hit, hit / "index.md"
    rec = _find_existing_by_url(canonical_url, articles_dir)
    if rec is None:
        return None
    return rec.article_dir, rec.index_path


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


def enforce_blog_opt_out(domain: str, reason: str, repo_root: Path = REPO_ROOT) -> list[str]:
    """Purge archived articles from an opted-out domain and mark allow_archive: false in blogs.yml."""
    removed_paths: list[str] = []
    target_dom = domain.lower().lstrip(".")
    if target_dom.startswith("www."):
        target_dom = target_dom[4:]

    articles_dir = repo_root / "articles"
    for rec in iter_articles(articles_dir):
        src = str(rec.meta.get("source_url") or "")
        src_dom = extract_domain(src)
        if src_dom == target_dom or src_dom.endswith("." + target_dom):
            removed_paths.append(rec.index_path.relative_to(repo_root).as_posix())
            if rec.article_dir.exists():
                shutil.rmtree(rec.article_dir)

    blogs_yml = repo_root / "config" / "blogs.yml"
    if blogs_yml.exists():
        raw_text = blogs_yml.read_text(encoding="utf-8")
        data = yaml.safe_load(raw_text)
        if isinstance(data, dict) and isinstance(data.get("blogs"), list):
            updated = False
            for entry in data["blogs"]:
                if not isinstance(entry, dict):
                    continue
                entry_dom = str(entry.get("domain", "")).strip().lower()
                if entry_dom.startswith("www."):
                    entry_dom = entry_dom[4:]
                if entry_dom == target_dom:
                    entry["allow_archive"] = False
                    if reason:
                        entry["skip_reason"] = reason
                    updated = True
            if updated:
                header_lines: list[str] = []
                for line in raw_text.splitlines():
                    if line.startswith("#") or not line.strip():
                        header_lines.append(line)
                    else:
                        break
                header_prefix = ("\n".join(header_lines).rstrip() + "\n\n") if header_lines else ""
                blogs_yml.write_text(
                    header_prefix + dump_yaml_indented(data),
                    encoding="utf-8",
                )
    return removed_paths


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
    respect_reprint: bool = False,
    repo_root: Path | None = None,
    http_client: httpx.Client | None = None,
    min_interval: float = 0.0,
    last_request_ts: dict[str, float] | None = None,
    existing_urls: dict[str, Path] | None = None,
    boilerplate_tags: set[str] | None = None,
    author_boilerplate_cache: dict[str, set[str]] | None = None,
) -> dict[str, Any]:
    """Collect a single personal blog article and write its Page Bundle to articles/."""
    effective_root = repo_root if repo_root is not None else REPO_ROOT
    config_dir = effective_root / "config"
    articles_dir = effective_root / "articles"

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
            raise BlockedDomainError(
                f"链接域名命中大型论坛/聚合平台拦截规则 ({matched})。"
                f"本仓库仅收录独立个人安全博客（如需强行收录请加 --allow-blocked）。",
                rule=matched,
            )

    # 2. Respect explicit opt-out in config/blogs.yml
    profile = find_blog_profile(url, blogs)
    if profile and profile.get("allow_archive") is False:
        reason = str(profile.get("skip_reason") or "config/blogs.yml allow_archive: false")
        raise NonReprintError(
            f"该独立博客 ({profile.get('domain')}) 在 config/blogs.yml 中标记为 allow_archive: false（禁止收录）。",
            reason=reason,
        )

    canonical_input_url = normalize_url(url)
    existing_pair = _lookup_existing(canonical_input_url, articles_dir, existing_urls)
    if existing_pair and not force:
        _, existing_index_path = existing_pair
        try:
            rel_existing = existing_index_path.relative_to(effective_root).as_posix()
        except ValueError:
            rel_existing = existing_index_path.as_posix()
        raise DuplicateArticleError(
            f"文章已存在，跳过重复抓取：{rel_existing}（如需覆盖请加 --force）",
            existing_rel_path=rel_existing,
        )

    # 3. Load HTML (from local file or HTTP)
    if local_html_path is not None:
        if not local_html_path.exists():
            raise CollectError(f"本地 HTML 文件不存在：{local_html_path}")
        html_content = local_html_path.read_text(encoding="utf-8", errors="replace")
        final_url = url
    else:
        html_content, final_url = fetch_html(
            url,
            client=http_client,
            min_interval=min_interval,
            last_request_ts=last_request_ts,
        )
        # Re-check blocklist and blog opt-out after HTTP redirects
        if not allow_blocked:
            blocked_final, matched_final = is_blocked_domain(final_url, blocklist)
            if blocked_final:
                raise BlockedDomainError(
                    f"重定向后域名命中大型论坛/聚合平台拦截规则 ({matched_final})。",
                    rule=matched_final,
                )
        profile_final = find_blog_profile(final_url, blogs)
        if profile_final and profile_final.get("allow_archive") is False:
            reason_final = str(profile_final.get("skip_reason") or "config/blogs.yml allow_archive: false")
            raise NonReprintError(
                f"重定向后所属博客 ({profile_final.get('domain')}) 在 config/blogs.yml 中标记为 allow_archive: false（禁止收录）。",
                reason=reason_final,
            )

        # Re-check canonical URL after redirects
        canonical_final = normalize_url(final_url)
        if canonical_final != canonical_input_url:
            existing_final_pair = _lookup_existing(canonical_final, articles_dir, existing_urls)
            if existing_final_pair and not force:
                _, existing_index_path = existing_final_pair
                try:
                    rel_existing = existing_index_path.relative_to(effective_root).as_posix()
                except ValueError:
                    rel_existing = existing_index_path.as_posix()
                raise DuplicateArticleError(
                    f"重定向后文章已存在：{rel_existing}（如需覆盖请加 --force）",
                    existing_rel_path=rel_existing,
                )
            existing_pair = existing_pair or existing_final_pair

    # 3b. Optional non-reprint / noarchive check (disabled by default per user archival policy)
    if respect_reprint:
        prohibited, prohibit_reason = detect_reprint_prohibition(html_content)
        if prohibited:
            raise NonReprintError(
                f"目标页面包含禁止转载声明（{prohibit_reason}），遵守原作者意愿跳过收录。",
                reason=prohibit_reason,
            )

    # 4. Extract Markdown + metadata
    extracted = extract_article(html_content, final_url, blogs_config=blogs)
    stub_reason = _detect_stub_or_functional_page(extracted.title, final_url, extracted.markdown_body)
    if stub_reason:
        raise CollectError(f"跳过 404/重定向/功能页占位内容：{stub_reason}")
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

    if category:
        chosen_category = category
    else:
        if boilerplate_tags is not None:
            resolved_bp_tags = boilerplate_tags
        elif author_boilerplate_cache is not None:
            resolved_bp_tags = author_boilerplate_cache.get(author, set())
        else:
            resolved_bp_tags = load_author_boilerplate_map(articles_dir).get(author, set())
        chosen_category = guess_category(
            extracted.title,
            merged_tags,
            extracted.summary,
            categories,
            body=extracted.markdown_body,
            author=author,
            boilerplate_tags=resolved_bp_tags,
        )

    # 5. Prepare Page Bundle directory
    date_prefix = published_at or today_str
    author_slug = sanitize_slug(author, max_len=24, fallback="author")
    title_slug = sanitize_slug(extracted.title, max_len=48, fallback="post")
    bundle_name = f"{date_prefix}_{author_slug}_{title_slug}"

    target_dir = articles_dir / chosen_category / bundle_name
    if existing_pair and force:
        existing_article_dir, _ = existing_pair
        # Clean previous directory before rewriting
        if existing_article_dir.exists():
            shutil.rmtree(existing_article_dir)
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
    localized_body = redact_push_protection_secrets(localized_body)

    clean_title = redact_push_protection_secrets(extracted.title)
    clean_author = redact_push_protection_secrets(author)
    clean_blog_name = redact_push_protection_secrets(blog_name)
    clean_tags = [redact_push_protection_secrets(t) for t in merged_tags]
    clean_summary = redact_push_protection_secrets(extracted.summary)

    meta: dict[str, Any] = {
        "title": clean_title,
        "author": clean_author,
        "blog_name": clean_blog_name,
        "blog_url": extracted.blog_url,
        "source_url": normalize_url(final_url),
        "published_at": published_at or today_str,
        "archived_at": today_str,
        "category": chosen_category,
        "tags": clean_tags,
        "summary": clean_summary,
        "license": extracted.license,
        "content_hash": sha256_text(localized_body),
    }

    full_body = _build_attribution_header(meta) + localized_body
    rendered_md = dump_frontmatter(meta, full_body)
    encoded_len = len(rendered_md.encode("utf-8"))
    if encoded_len > MAX_INDEX_MD_BYTES:
        shutil.rmtree(target_dir, ignore_errors=True)
        raise CollectError(
            f"生成的 index.md 体积 ({encoded_len:,} bytes) 超过单文件 {MAX_INDEX_MD_BYTES:,} bytes 上限"
        )

    index_path = target_dir / "index.md"
    try:
        index_path.write_text(rendered_md, encoding="utf-8")
        index_path.read_text(encoding="utf-8")
    except OSError as exc:
        shutil.rmtree(target_dir, ignore_errors=True)
        raise CollectError(f"本地文件系统/安全软件拦截读写: {exc}") from exc

    if existing_urls is not None:
        existing_urls[meta["source_url"]] = target_dir

    return {
        "title": clean_title,
        "author": clean_author,
        "blog_name": clean_blog_name,
        "category": chosen_category,
        "source_url": meta["source_url"],
        "index_path": index_path,
        "rel_path": index_path.relative_to(effective_root).as_posix(),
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
    parser.add_argument("--blog", help="博客首页或归档入口 URL，自动发现并抓取全站文章")
    parser.add_argument("--local-html", type=Path, help="从浏览器另存的本地 HTML 文件导入")
    parser.add_argument("--source-url", help="配合 --local-html 使用的原文章 URL")
    parser.add_argument("-c", "--category", help="指定一级安全分类目录 ID（见 config/categories.yml）")
    parser.add_argument("-t", "--tags", default="", help="逗号分隔的技术标签，如 'Java,反序列化'")
    parser.add_argument("--author", help="手动覆盖博主昵称")
    parser.add_argument("--blog-name", help="手动覆盖博客名称")
    parser.add_argument("--published-at", help="手动覆盖发表日期 (YYYY-MM-DD)")
    parser.add_argument("--no-compress", action="store_true", help="禁用 WebP 压缩，保留原始图片格式")
    parser.add_argument("--force", action="store_true", help="若原文链接已存在，强制重新抓取覆盖")
    parser.add_argument("--skip-existing", action="store_true", help="批量抓取时跳过已归档链接而非报错")
    parser.add_argument("--delay", type=float, default=0.5, help="同域名请求最小间隔秒数（默认 0.5）")
    parser.add_argument(
        "--max-repo-mb",
        type=int,
        default=4000,
        help="仓库 .git 预计体积预算上限（十进制 MB，默认 4000，即 4 GB）",
    )
    parser.add_argument("--report", type=Path, help="输出机器可读 JSON 采集报告到指定路径")
    parser.add_argument("--allow-blocked", action="store_true", help="允许绕过大论坛黑名单拦截")
    parser.add_argument("--respect-reprint", action="store_true", help="启用禁止转载/noarchive 声明跳过检查")
    parser.add_argument("--skip-index", action="store_true", help="抓取后不自动重建 README 与 indexes/")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    user_tags = [t.strip() for t in args.tags.replace("，", ",").split(",") if t.strip()]
    compress_webp = not args.no_compress

    report: dict[str, Any] = {
        "archived": [],
        "skipped_existing": [],
        "skipped_non_reprint": [],
        "skipped_blocked": [],
        "skipped_budget": [],
        "unreachable": [],
        "repo_size_bytes": 0,
    }

    is_batch_mode = bool(args.batch or args.blog)
    skip_existing = bool(args.skip_existing or (args.blog and not args.force))

    tasks: list[tuple[str, str | None, list[str], Path | None]] = []
    if args.blog:
        discovery = discover_blog_articles(
            args.blog, delay=args.delay, respect_reprint=args.respect_reprint
        )
        for u_url, u_err in discovery.unreachable:
            report["unreachable"].append({"url": u_url, "error": u_err})
        if args.respect_reprint and discovery.reprint_prohibited:
            report["skipped_non_reprint"].append({"url": args.blog, "reason": discovery.reprint_reason})
            enforce_blog_opt_out(discovery.domain, discovery.reprint_reason, REPO_ROOT)
            print(f"[SKIP] {args.blog} -> 全站禁止转载 ({discovery.reprint_reason})")
        else:
            for art_url in discovery.article_urls:
                tasks.append((art_url, args.category, user_tags, None))
    elif args.batch:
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
        print("[ERROR] 请提供文章 URL、--blog、--batch 或 --local-html 参数（运行 -h 查看帮助）", file=sys.stderr)
        return 2

    succeeded = 0
    failed = 0
    budget_exceeded = False
    max_budget_bytes = args.max_repo_mb * 1_000_000
    last_request_ts: dict[str, float] = {}
    existing_urls: dict[str, Path] = {}
    author_boilerplate_map: dict[str, set[str]] = {}
    if tasks:
        existing_records = iter_articles(REPO_ROOT / "articles")
        for rec in existing_records:
            src_u = str(rec.meta.get("source_url", "")).strip()
            if src_u:
                existing_urls[normalize_url(src_u)] = rec.article_dir
        author_boilerplate_map = compute_author_boilerplate_tags(existing_records)

    for idx, (url, cat, tags, local_html) in enumerate(tasks):
        size_info = get_repo_size_bytes(REPO_ROOT)
        projected_git = size_info.get("projected_git_bytes", size_info["projected_post_commit_bytes"])
        if projected_git >= max_budget_bytes:
            budget_exceeded = True
            remaining = [t[0] for t in tasks[idx:]]
            report["skipped_budget"].extend(remaining)
            print(
                f"[ERROR] 仓库 .git 预计大小 ({projected_git:,} bytes) "
                f"已达到或超过预算上限 ({max_budget_bytes:,} bytes)，中止后续抓取。",
                file=sys.stderr,
            )
            break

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
                respect_reprint=args.respect_reprint,
                repo_root=REPO_ROOT,
                min_interval=args.delay,
                last_request_ts=last_request_ts,
                existing_urls=existing_urls,
                author_boilerplate_cache=author_boilerplate_map,
            )
            succeeded += 1
            existing_urls[res["source_url"]] = Path(res["index_path"]).parent
            report["archived"].append(
                {
                    "url": res["source_url"],
                    "rel_path": res["rel_path"],
                    "images_downloaded": res["images_downloaded"],
                    "images_failed": [list(item) for item in res["images_failed"]],
                }
            )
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
        except DuplicateArticleError as exc:
            if skip_existing:
                report["skipped_existing"].append({"url": url, "existing_path": exc.existing_rel_path})
                print(f"[SKIP] 已存在: {url} -> {exc.existing_rel_path}")
            else:
                failed += 1
                report["unreachable"].append({"url": url, "error": str(exc)})
                print(f"[ERROR] {url} -> {exc}", file=sys.stderr)
        except NonReprintError as exc:
            report["skipped_non_reprint"].append({"url": url, "reason": exc.reason or str(exc)})
            if is_batch_mode:
                print(f"[SKIP] 禁止转载: {url} -> {exc.reason or exc}")
            else:
                failed += 1
                print(f"[ERROR] {url} -> {exc}", file=sys.stderr)
        except BlockedDomainError as exc:
            report["skipped_blocked"].append({"url": url, "rule": exc.rule or str(exc)})
            if is_batch_mode:
                print(f"[SKIP] 黑名单域名: {url} -> {exc.rule or exc}")
            else:
                failed += 1
                print(f"[ERROR] {url} -> {exc}", file=sys.stderr)
        except CollectError as exc:
            failed += 1
            report["unreachable"].append({"url": url, "error": str(exc)})
            print(f"[ERROR] {url} -> {exc}", file=sys.stderr)

    if succeeded > 0 and not args.skip_index:
        build_all_indexes(REPO_ROOT)
        print("[OK] 已自动更新 README.md 与 indexes/*.md")

    final_size = get_repo_size_bytes(REPO_ROOT)
    report["repo_size_bytes"] = final_size["total_bytes"]

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    return 0 if (failed == 0 and not budget_exceeded) else 1


if __name__ == "__main__":
    raise SystemExit(main())
