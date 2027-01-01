"""Personal security blog HTML parser and Markdown converter.

Tailored for popular Simplified Chinese independent security blog frameworks:
- Hugo (FixIt, LoveIt, PaperMod, Stack, DoIt)
- Hexo (Fluid, Butterfly, Cactus, NexT, Matery, Keep)
- Typecho, WordPress, Halo, VitePress, Docsify, Ghost, Jekyll
With readability-lxml fallback for custom sites.
"""

from __future__ import annotations

import html as html_lib
import json
import re
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup, NavigableString, Tag
from markdownify import MarkdownConverter
from readability import Document

from scripts.common import extract_domain, find_blog_profile

# High-confidence personal-blog article body containers.
SPECIFIC_CONTENT_SELECTORS = [
    "article .markdown-body",
    ".markdown-body",
    "div.content.e-content[itemprop='articleBody']",
    "[itemprop='articleBody']",
    "article div#content.content",
    "div#content.content",
    "#article-container",
    "div.post-content.md-content",
    "article .post-content",
    "div.post-content",
    "article .entry-content",
    "div.entry-content",
    "article .post-body",
    "div.post-body",
    ".vp-doc",
    ".theme-default-content",
    ".article-content",
    ".typo",
]

GENERIC_CONTENT_SELECTORS = [
    "article",
    "main",
]

# Non-body UI noise inside article containers.
NOISE_SELECTORS = [
    "script",
    "style",
    "noscript",
    "iframe[src*='giscus']",
    "iframe[src*='utteranc']",
    ".toc",
    ".toc-content",
    "#toc",
    "#toc-content-static",
    ".table-of-contents",
    ".collection-content",
    ".related-content",
    ".post-toc",
    ".headerlink",
    ".header-anchor",
    "a.anchor",
    "a.anchorjs-link",
    ".copy-code",
    ".copy-btn",
    ".code-copy-btn",
    ".btn-copy",
    ".post-nav",
    ".post-footer",
    ".post-copyright",
    ".copyright-info",
    ".post-reward",
    ".reward-container",
    ".comments",
    "#comments",
    "#gitalk-container",
    "#waline",
    "#twikoo",
    "#vcomments",
    ".share-buttons",
    ".social-share",
    ".post-share",
    ".breadcrumb",
]

GENERIC_AUTHORS = {"me", "admin", "author", "root", "user", "blogger", "anonymous"}

PLACEHOLDER_IMG_PATTERNS = (
    "loading.gif",
    "placeholder",
    "lazy.gif",
    "spinner.gif",
    "blank.gif",
    "data:image/",
)


@dataclass
class ExtractedArticle:
    """Structured output from parsing a personal blog HTML page."""

    title: str
    author: str
    blog_name: str
    blog_url: str
    source_url: str
    published_at: str
    tags: list[str] = field(default_factory=list)
    summary: str = ""
    license: str = "版权归原作者所有"
    markdown_body: str = ""
    image_urls: list[str] = field(default_factory=list)


REPRINT_PROHIBITION_RE = re.compile(
    r"(?:未经(?:授权|允许|许可|授權|允許|許可)[，,\s]*)?"
    r"(?<!并非)(?<!非)(?<!不)"
    r"(?:禁止|严禁|谢绝|不得|请勿|拒绝|嚴禁|謝絕|請勿|拒絕)"
    r"(?:任何|一切)?(?:形式|方式)?(?:的)?"
    r"(?:转载|镜像|归档|轉載|鏡像|歸檔)"
)


def detect_reprint_prohibition(html_content: str) -> tuple[bool, str]:
    """Detect explicit non-reprint / noarchive notices in raw HTML before noise removal."""
    if not html_content or not html_content.strip():
        return False, ""

    soup = BeautifulSoup(html_content, "lxml")

    for meta in soup.find_all("meta"):
        name = str(meta.get("name") or "").strip().lower()
        if name == "robots":
            content = str(meta.get("content") or "")
            if re.search(r"\bnoarchive\b", content, re.IGNORECASE):
                return True, "meta robots noarchive"

    for tag in soup.find_all(["script", "style", "pre", "code"]):
        tag.decompose()

    for block in soup.find_all(
        ["p", "div", "li", "section", "footer", "header", "article", "blockquote", "h1", "h2", "h3", "h4", "h5", "h6", "br", "tr", "td", "th"]
    ):
        block.append("\n")

    text = re.sub(r"[ \t\r\f\v]+", " ", soup.get_text())
    match = REPRINT_PROHIBITION_RE.search(text)
    if match:
        return True, match.group(0).strip()

    return False, ""


def _clean_text(value: str | None) -> str:
    if not value:
        return ""
    text = html_lib.unescape(value)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _extract_date_str(raw: str | None) -> str:
    if not raw:
        return ""
    m = re.search(r"(\d{4})[-/年.](\d{1,2})[-/月.](\d{1,2})", raw)
    if not m:
        return ""
    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if 2000 <= y <= 2099 and 1 <= mo <= 12 and 1 <= d <= 31:
        return f"{y:04d}-{mo:02d}-{d:02d}"
    return ""


def _get_meta(soup: BeautifulSoup, *names: str) -> list[str]:
    results: list[str] = []
    lower_names = {n.lower() for n in names}
    for tag in soup.find_all("meta"):
        key = (tag.get("property") or tag.get("name") or tag.get("itemprop") or "").strip().lower()
        if key in lower_names:
            content = tag.get("content")
            if content and str(content).strip():
                results.append(str(content).strip())
    return results


GENERIC_SITE_TITLES = {
    "home",
    "index",
    "blog",
    "首页",
    "个人博客",
    "博客",
    "untitled",
    "未命名",
}

EXPLICIT_TITLE_SELECTORS = [
    "h1.single-title",
    "h1.post-title",
    "h1.posttitle",
    "h1.article-title",
    "h1.entry-title",
    "h1#seo-header",
    "h1.joe_detail__title",
    "header .post-title",
    ".post-header .post-title",
    "h2.post-title",
    ".post-title",
    ".article-title",
    ".entry-title",
    "[itemprop='headline']",
    "[itemprop='name headline']",
]

_CONTENT_CONTAINER_CLASSES = {
    "markdown-body",
    "post-content",
    "entry-content",
    "article-content",
    "e-content",
    "post-body",
    "vp-doc",
    "theme-default-content",
    "typo",
    "post-container",
}

_NON_TITLE_REGION_CLASSES = {
    "sidebar",
    "widget",
    "related-posts",
    "related-content",
    "post-nav",
    "comments",
    "post-copyright",
    "copyright-info",
}

_TITLE_SEP_RE = re.compile(r"\s+(?:\||-|–|—|·)\s+")


def _element_classes(node: Tag) -> set[str]:
    cls = node.get("class") or []
    if isinstance(cls, str):
        return set(cls.split())
    return {str(c) for c in cls}


def _is_inside_content_container(node: Tag, *, allow_article_tag_wrapper: bool) -> bool:
    for parent in node.parents:
        if not isinstance(parent, Tag):
            continue
        p_id = str(parent.get("id") or "")
        p_classes = _element_classes(parent)
        if p_id == "article-container":
            return True
        if parent.name == "div" and p_id == "content" and "content" in p_classes:
            return True
        matched = p_classes & _CONTENT_CONTAINER_CLASSES
        if matched:
            if (
                allow_article_tag_wrapper
                and parent.name == "article"
                and matched <= {"post-content", "entry-content", "article-content", "e-content"}
            ):
                continue
            return True
    return False


def _is_inside_non_title_region(node: Tag) -> bool:
    for el in (node, *node.parents):
        if not isinstance(el, Tag):
            continue
        if el.name in ("aside", "nav", "footer"):
            return True
        if str(el.get("id") or "") in ("comments", "gitalk-container", "waline", "twikoo", "vcomments"):
            return True
        if _element_classes(el) & _NON_TITLE_REGION_CLASSES:
            return True
    return False


def _is_site_title_node(node: Tag) -> bool:
    for el in (node, *node.parents):
        if not isinstance(el, Tag):
            continue
        if _element_classes(el) & {"site-title", "blog-title"}:
            return True
    return False


def _rsplit_title_suffix(text: str) -> tuple[str, str]:
    matches = list(_TITLE_SEP_RE.finditer(text))
    if not matches:
        return text.strip(), ""
    last = matches[-1]
    return text[: last.start()].strip(), text[last.end() :].strip()


def _is_rejected_title(text: str, site_names: set[str]) -> bool:
    low = text.strip().lower()
    return not low or low in site_names or low in GENERIC_SITE_TITLES


def _strip_site_suffix(
    text: str,
    blog_site_names: set[str],
    all_site_names: set[str],
    *,
    allow_generic_rsplit: bool = False,
) -> str:
    candidate = text.strip()
    if not candidate:
        return ""

    # First strip exact known site suffixes (including space-less `-SiteName` for blog names)
    for sname in sorted(all_site_names, key=len, reverse=True):
        if not sname:
            continue
        allow_spaceless = sname in blog_site_names and len(sname) >= 3
        sep_pattern = r"\s*[-|—–·]\s*" if allow_spaceless else r"\s+[-|—–·]\s+"
        m = re.match(r"^(.*?)" + sep_pattern + re.escape(sname) + r"$", candidate, re.IGNORECASE)
        if m and m.group(1).strip():
            return m.group(1).strip()

    if allow_generic_rsplit:
        left, right = _rsplit_title_suffix(candidate)
        if left and right and right.lower() in all_site_names:
            return left

    return candidate


def _extract_title(soup: BeautifulSoup, profile: dict[str, Any] | None = None) -> str:
    explicit_blog_names: set[str] = set()
    site_names: set[str] = set()

    def _add_site(val: str | None, *, is_blog_name: bool) -> None:
        cleaned = _clean_text(val).lower()
        if not cleaned:
            return
        site_names.add(cleaned)
        if is_blog_name:
            explicit_blog_names.add(cleaned)
            if cleaned.endswith("-null") and len(cleaned) > 5:
                base = cleaned[:-5].strip()
                if base:
                    site_names.add(base)
                    explicit_blog_names.add(base)

    for v in _get_meta(soup, "og:site_name", "application-name"):
        _add_site(v, is_blog_name=True)

    if profile:
        _add_site(str(profile.get("blog_name") or ""), is_blog_name=True)
        _add_site(str(profile.get("author") or ""), is_blog_name=False)

    raw_doc_title = _clean_text(soup.title.get_text(" ", strip=True)) if soup.title else ""
    if raw_doc_title:
        left, right = _rsplit_title_suffix(raw_doc_title)
        if left and right:
            r_low = right.lower()
            if (
                not explicit_blog_names
                or r_low in explicit_blog_names
                or any(s in r_low for s in explicit_blog_names if len(s) >= 3)
                or re.search(r"(?:blog|博客|笔记|小站|空间)", right, re.IGNORECASE)
            ):
                _add_site(right, is_blog_name=True)

    fallback_meta_title = ""
    # 1) og:title / twitter:title
    for meta_val in _get_meta(soup, "og:title", "twitter:title"):
        t = _clean_text(meta_val)
        if not t:
            continue
        if not fallback_meta_title:
            fallback_meta_title = t
        if _is_rejected_title(t, site_names):
            continue
        stripped = _strip_site_suffix(t, explicit_blog_names, site_names, allow_generic_rsplit=False)
        if not _is_rejected_title(stripped, site_names):
            return stripped

    # 2) Explicit article title selectors ONLY (never body section headings)
    for sel in EXPLICIT_TITLE_SELECTORS:
        for node in soup.select(sel):
            if _is_site_title_node(node):
                continue
            if _is_inside_content_container(node, allow_article_tag_wrapper=True):
                continue
            if _is_inside_non_title_region(node):
                continue
            t = _clean_text(node.get_text(" ", strip=True))
            if t and not _is_rejected_title(t, site_names):
                return t

    # 3) <title> with right-side site-name stripping
    if raw_doc_title:
        candidate = _strip_site_suffix(
            raw_doc_title,
            explicit_blog_names,
            site_names,
            allow_generic_rsplit=True,
        )
        if not _is_rejected_title(candidate, site_names):
            return candidate

    # 4) Bare <h1> fallback outside content containers and site-title/blog-title
    for h1 in soup.find_all("h1"):
        if _is_site_title_node(h1):
            continue
        if _is_inside_content_container(h1, allow_article_tag_wrapper=False):
            continue
        if _is_inside_non_title_region(h1):
            continue
        t = _clean_text(h1.get_text(" ", strip=True))
        if t and not _is_rejected_title(t, site_names):
            return t

    return fallback_meta_title or raw_doc_title or "未命名文章"


def _is_inside_date_noise_region(node: Tag) -> bool:
    for parent in node.parents:
        if not isinstance(parent, Tag):
            continue
        if parent.name in ("aside", "nav"):
            return True
        if str(parent.get("id") or "") in ("comments", "gitalk-container", "waline", "twikoo", "vcomments"):
            return True
        if _element_classes(parent) & {"comments", "related-posts", "related-content", "post-copyright", "copyright-info", "post-footer"}:
            return True
    return False


def _extract_published_at(soup: BeautifulSoup, source_url: str) -> str:
    for meta_val in _get_meta(
        soup,
        "article:published_time",
        "og:article:published_time",
        "datePublished",
        "publishdate",
        "pubdate",
        "DC.date.issued",
        "date",
    ):
        dt = _extract_date_str(meta_val)
        if dt:
            return dt
    for time_tag in soup.find_all("time"):
        if _is_inside_date_noise_region(time_tag):
            continue
        for candidate in (time_tag.get("datetime"), time_tag.get_text(" ", strip=True)):
            dt = _extract_date_str(str(candidate or ""))
            if dt:
                return dt
    # JSON-LD fallback (<script type="application/ld+json">)
    for script in soup.find_all("script", attrs={"type": re.compile(r"application/ld\+json", re.I)}):
        raw_json = script.string or script.get_text()
        if not raw_json or not raw_json.strip():
            continue
        try:
            payload = json.loads(raw_json)
        except Exception:
            continue
        dt = _extract_date_from_json_ld(payload)
        if dt:
            return dt
    # Visible post-date / post-meta / post-info selectors fallback
    for sel in (
        ".post-date",
        ".post-time",
        "span.date",
        ".date",
        "[class*='publish']",
        ".post-info",
        ".article-info",
        ".entry-info",
        ".joe_detail__count",
        ".joe_detail__meta",
        ".post-meta-item",
        ".post-meta",
        ".article-meta",
        ".entry-meta",
        ".post-header",
        ".intro-header",
        ".post-heading",
    ):
        for node in soup.select(sel):
            if _is_inside_date_noise_region(node) or node.find_parent("footer"):
                continue
            dt = _extract_date_str(node.get_text(" ", strip=True))
            if dt:
                return dt
    # Fallback: date embedded in URL path like /2026/05/13/slug/ or /2026-05-29-slug/
    dt = _extract_date_str(source_url)
    if dt:
        return dt
    # Fallback: /YYYY/MM/ in URL path -> YYYY-MM-01
    url_path = urlsplit(source_url).path or source_url
    ym = re.search(r"(?:^|/)((?:19|20)\d{2})/(\d{1,2})(?:/|$)", url_path)
    if ym:
        y, mo = int(ym.group(1)), int(ym.group(2))
        if 2000 <= y <= 2099 and 1 <= mo <= 12:
            return f"{y:04d}-{mo:02d}-01"
    return ""


def _extract_date_from_json_ld(payload: Any) -> str:
    if isinstance(payload, list):
        for item in payload:
            dt = _extract_date_from_json_ld(item)
            if dt:
                return dt
        return ""
    if isinstance(payload, dict):
        for key in ("datePublished", "dateCreated"):
            val = payload.get(key)
            if isinstance(val, str):
                dt = _extract_date_str(val)
                if dt:
                    return dt
        graph = payload.get("@graph")
        if graph is not None:
            return _extract_date_from_json_ld(graph)
    return ""


def _extract_tags(soup: BeautifulSoup) -> list[str]:
    raw_tags: list[str] = []
    for meta_val in _get_meta(soup, "article:tag", "keywords"):
        for part in re.split(r"[,，;；|]", meta_val):
            cleaned = _clean_text(part).lstrip("#")
            if cleaned and len(cleaned) <= 32:
                raw_tags.append(cleaned)
    if not raw_tags:
        for sel in [
            ".post-tags a",
            ".tags a",
            "a[rel='tag']",
            ".article-tag a",
            ".post-meta-tags a",
        ]:
            for node in soup.select(sel):
                cleaned = _clean_text(node.get_text(" ", strip=True)).lstrip("#")
                if cleaned and len(cleaned) <= 32:
                    raw_tags.append(cleaned)
            if raw_tags:
                break
    if not raw_tags:
        generic_labels = {"tags", "tag", "标签", "标签列表", "所有标签", "标签云"}
        for node in soup.select("a[href*='/tags/'], a[href*='/tag/']"):
            href_path = urlsplit(str(node.get("href") or "")).path.lower()
            m = re.search(r"/tags?/([^/?#]+)/?$", href_path)
            if not m or m.group(1) in ("page", "index.html", "index.php"):
                continue
            cleaned = _clean_text(node.get_text(" ", strip=True)).lstrip("#")
            if cleaned and cleaned.lower() not in generic_labels and len(cleaned) <= 32:
                raw_tags.append(cleaned)
    # Deduplicate preserving order (case-insensitive)
    seen: set[str] = set()
    deduped: list[str] = []
    for t in raw_tags:
        key = t.lower()
        if key not in seen:
            seen.add(key)
            deduped.append(t)
    return deduped[:12]


def _extract_summary(soup: BeautifulSoup, markdown_body: str) -> str:
    for meta_val in _get_meta(soup, "og:description", "description"):
        cleaned = _clean_text(meta_val)
        # Skip boilerplate disclaimers if description starts with generic legal warning
        if cleaned and not cleaned.startswith("免责声明"):
            return _truncate_summary(cleaned)
    # Fallback: first meaningful text lines from body
    lines = []
    in_code = False
    for line in markdown_body.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not stripped or stripped.startswith(("#", "!", ">", "|", "---")):
            continue
        plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", stripped)
        plain = re.sub(r"[`*_~]+", "", plain).strip()
        if plain and not plain.startswith("免责声明"):
            lines.append(plain)
        if sum(len(x) for x in lines) >= 160:
            break
    return _truncate_summary(" ".join(lines))


def _truncate_summary(text: str, limit: int = 160) -> str:
    text = _clean_text(text)
    if len(text) <= limit:
        return text
    cut = text[:limit].rstrip()
    return cut + "..."


def _detect_code_language(node: Tag) -> str:
    """Infer programming language from Hugo/Hexo/Prism/Highlight.js attributes."""
    candidates: list[str] = []
    for el in [node, *node.find_all(["code", "pre", "figure", "div", "span"], limit=8)]:
        for attr in ("data-lang", "data-language", "lang"):
            val = el.get(attr)
            if val:
                candidates.append(str(val))
        classes = el.get("class") or []
        if isinstance(classes, str):
            classes = classes.split()
        for cls in classes:
            if cls.startswith(("language-", "lang-")):
                candidates.append(cls.split("-", 1)[1])
            elif cls in ("highlight", "hljs", "chroma", "code", "lntable", "lntd", "line", "cl", "code-block"):
                continue
            elif el.name == "figure" and "highlight" in classes:
                candidates.append(cls)
        if "code-title" in (el.get("class") or []):
            candidates.append(el.get_text(strip=True))

    ignore = {
        "highlight", "hljs", "chroma", "plaintext", "plain", "text", "fallback",
        "code", "line-numbers", "language-none", "none", "unknown", "nohighlight",
    }
    for cand in candidates:
        c = cand.strip().lower()
        c = re.sub(r"[^a-z0-9_+#.-]", "", c)
        if c and c not in ignore:
            return c
    return ""


def _extract_pre_code_text(container: Tag) -> str:
    """Extract clean multi-line code text while preserving <br> and span.line breaks."""
    # Clone via fresh soup to avoid mutating caller unexpectedly
    code_el = container.find("code") or container.find("pre") or container

    # If Hexo/Hugo wraps lines in <span class="line">
    line_spans = code_el.find_all("span", class_="line", recursive=False)
    if not line_spans:
        # Check one level deeper (some themes wrap inside <pre><code><span class="line">)
        inner_code = code_el.find("code")
        if inner_code:
            line_spans = inner_code.find_all("span", class_="line", recursive=False)

    if line_spans:
        lines: list[str] = []
        for sp in line_spans:
            # Remove inline line-number spans inside span.line (Hugo Chroma inline mode)
            for ln in sp.select("span.ln, span.lnt"):
                ln.decompose()
            text = sp.get_text()
            # Keep line text without duplicating trailing newline
            lines.append(text.rstrip("\r\n"))
        return "\n".join(lines).strip("\n")

    # Handle <br> tags used by Hexo highlight tables
    for br in code_el.find_all("br"):
        br.replace_with("\n")
    for ln in code_el.select("span.ln, span.lnt, .gutter, .line-numbers-rows"):
        ln.decompose()

    raw = code_el.get_text()
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    return raw.strip("\n")


def _normalize_code_blocks(root: Tag, soup: BeautifulSoup) -> None:
    """Rewrite Hugo/Hexo/FixIt complex code block wrappers into clean <pre><code class='language-X'>."""
    # 1. Hugo FixIt <div class="code-block"> wrapper (contains header + .chroma/.highlight)
    for wrapper in list(root.select("div.code-block")):
        lang = _detect_code_language(wrapper)
        # Prefer second td.lntd if lntable exists
        lntable = wrapper.select_one("table.lntable")
        if lntable:
            tds = lntable.select("td.lntd")
            code_holder = tds[-1] if tds else lntable
        else:
            code_holder = wrapper.select_one("pre") or wrapper
        code_text = _extract_pre_code_text(code_holder)
        _replace_with_clean_pre(wrapper, soup, code_text, lang)

    # 2. Hexo <figure class="highlight ..."><table>...<td class="gutter">...<td class="code">
    for fig in list(root.select("figure.highlight")):
        lang = _detect_code_language(fig)
        code_td = fig.select_one("td.code") or fig.select_one("pre") or fig
        code_text = _extract_pre_code_text(code_td)
        _replace_with_clean_pre(fig, soup, code_text, lang)

    # 3. Hugo Chroma / generic <div class="highlight">
    for div in list(root.select("div.highlight")):
        # Skip if already replaced or nested inside another processed pre
        if div.parent is None:
            continue
        lang = _detect_code_language(div)
        lntable = div.select_one("table.lntable")
        if lntable:
            tds = lntable.select("td.lntd")
            code_holder = tds[-1] if tds else lntable
        else:
            code_holder = div.select_one("pre") or div
        code_text = _extract_pre_code_text(code_holder)
        _replace_with_clean_pre(div, soup, code_text, lang)

    # 3b. Hexo/Prism gutter+code table even if <figure> wrapper was stripped
    for tbl in list(root.find_all("table")):
        if tbl.parent is None:
            continue
        code_td = tbl.select_one("td.code")
        gutter_td = tbl.select_one("td.gutter")
        if code_td and gutter_td:
            lang = _detect_code_language(tbl)
            code_text = _extract_pre_code_text(code_td)
            _replace_with_clean_pre(tbl, soup, code_text, lang)

    # 4. Standalone <pre> blocks (Typecho, WordPress, Halo, VitePress)
    for pre in list(root.find_all("pre")):
        if pre.parent is None or pre.get("data-normalized") == "1":
            continue
        lang = _detect_code_language(pre)
        code_text = _extract_pre_code_text(pre)
        _replace_with_clean_pre(pre, soup, code_text, lang)


def _replace_with_clean_pre(target: Tag, soup: BeautifulSoup, code_text: str, lang: str) -> None:
    new_pre = soup.new_tag("pre")
    new_pre["data-normalized"] = "1"
    new_code = soup.new_tag("code")
    if lang:
        new_code["class"] = [f"language-{lang}"]
    new_code.string = code_text
    new_pre.append(new_code)
    target.replace_with(new_pre)


def _resolve_image_src(img: Tag, base_url: str) -> str:
    """Resolve real image URL from lazy-loading attributes, ignoring loading placeholders."""
    candidates: list[str] = []
    for attr in (
        "data-original",
        "data-src",
        "data-lazy-src",
        "data-lazyload",
        "data-echo",
        "data-actualsrc",
        "data-url",
        "src",
    ):
        val = img.get(attr)
        if val and str(val).strip():
            candidates.append(str(val).strip())

    # Check srcset only as last resort (Hexo Fluid puts /img/loading.gif in srcset!)
    srcset = img.get("srcset") or img.get("data-srcset")
    if srcset:
        for entry in str(srcset).split(","):
            tokens = entry.strip().split()
            if tokens:
                candidates.append(tokens[0])

    # Check <picture><source srcset=...> fallback when <img> only holds a placeholder
    picture_parent = img.find_parent("picture")
    if picture_parent:
        for source_tag in picture_parent.find_all("source"):
            s_val = source_tag.get("srcset") or source_tag.get("data-srcset")
            if s_val:
                for entry in str(s_val).split(","):
                    tokens = entry.strip().split()
                    if tokens:
                        candidates.append(tokens[0])

    for cand in candidates:
        low = cand.lower()
        if any(pat in low for pat in PLACEHOLDER_IMG_PATTERNS):
            continue
        if cand.startswith("//"):
            scheme = urlsplit(base_url).scheme or "https"
            return f"{scheme}:{cand}"
        return urljoin(base_url, cand)
    return ""


def _normalize_images(root: Tag, base_url: str) -> list[str]:
    """Rewrite <img> tags to use resolved absolute URLs and return unique image URL list."""
    found: list[str] = []
    seen: set[str] = set()
    for img in list(root.find_all("img")):
        resolved = _resolve_image_src(img, base_url)
        if not resolved:
            img.decompose()
            continue
        img["src"] = resolved
        # Remove misleading srcset / lazy attributes so markdownify uses src cleanly
        for attr in ("srcset", "data-src", "data-original", "data-lazy-src"):
            if attr in img.attrs:
                del img.attrs[attr]
        if resolved not in seen:
            seen.add(resolved)
            found.append(resolved)
    return found


def _select_content_node(soup: BeautifulSoup, raw_html: str) -> BeautifulSoup:
    """Find the best article body node; fall back to readability-lxml if needed."""
    for sel in SPECIFIC_CONTENT_SELECTORS:
        node = soup.select_one(sel)
        if node and (
            len(_clean_text(node.get_text(" ", strip=True))) >= 20
            or node.find(["pre", "figure", "img"])
        ):
            return BeautifulSoup(str(node), "lxml")

    for sel in GENERIC_CONTENT_SELECTORS:
        node = soup.select_one(sel)
        if node and len(_clean_text(node.get_text(" ", strip=True))) >= 120:
            return BeautifulSoup(str(node), "lxml")

    # Fallback: readability-lxml
    doc = Document(raw_html)
    summary_html = doc.summary(html_partial=True)
    return BeautifulSoup(summary_html, "lxml")


class _BlogMarkdownConverter(MarkdownConverter):
    """Customized markdownify converter preserving code languages and clean formatting."""

    def convert_pre(self, el: Tag, text: str, parent_tags: set[str] | None = None) -> str:
        code_el = el.find("code")
        lang = ""
        if code_el:
            classes = code_el.get("class") or []
            if isinstance(classes, str):
                classes = classes.split()
            for cls in classes:
                if cls.startswith("language-"):
                    lang = cls[len("language-") :]
                    break
            code_text = code_el.get_text()
        else:
            code_text = el.get_text()

        code_text = code_text.replace("\r\n", "\n").strip("\n")
        # Choose a fence longer than any backtick sequence inside the code
        fence = "```"
        while fence in code_text:
            fence += "`"
        return f"\n\n{fence}{lang}\n{code_text}\n{fence}\n\n"

    def convert_img(self, el: Tag, text: str, parent_tags: set[str] | None = None) -> str:
        src = (el.get("src") or "").strip()
        if not src:
            return ""
        alt = _clean_text(el.get("alt") or "")
        # Avoid noisy auto-generated file path alts if identical to URL basename
        alt = alt.replace("[", r"\[").replace("]", r"\]")
        return f"\n\n![{alt}]({src})\n\n"


def _postprocess_markdown(md: str) -> str:
    md = md.replace("\r\n", "\n")
    # Remove trailing spaces on lines
    md = "\n".join(line.rstrip() for line in md.splitlines())
    # Collapse 3+ consecutive blank lines down to 2 newlines
    md = re.sub(r"\n{3,}", "\n\n", md)
    # Remove empty heading links left behind by themes like `## [](...) Title`
    md = re.sub(r"^(#{1,6})\s*\[\]\([^)]*\)\s*", r"\1 ", md, flags=re.M)
    return md.strip()


def extract_article(
    html_content: str,
    source_url: str,
    blogs_config: list[dict[str, Any]] | None = None,
) -> ExtractedArticle:
    """Parse an independent personal blog HTML page into clean Markdown + metadata."""
    soup = BeautifulSoup(html_content, "lxml")

    profile = find_blog_profile(source_url, blogs_config)
    title = _extract_title(soup, profile=profile)
    published_at = _extract_published_at(soup, source_url)
    tags = _extract_tags(soup)
    parsed_url = urlsplit(source_url)
    default_blog_url = f"{parsed_url.scheme or 'https'}://{parsed_url.netloc}/" if parsed_url.netloc else ""
    domain = extract_domain(source_url)

    # Resolve author
    meta_authors = _get_meta(soup, "author", "article:author")
    detected_author = _clean_text(meta_authors[0]) if meta_authors else ""
    if detected_author.lower() in GENERIC_AUTHORS:
        detected_author = ""

    author = (
        (profile.get("author") if profile else "")
        or detected_author
        or (domain.split(".")[0] if domain else "unknown")
    )

    # Resolve blog_name
    meta_site = _get_meta(soup, "og:site_name", "application-name")
    detected_site = _clean_text(meta_site[0]) if meta_site else ""
    blog_name = (
        (profile.get("blog_name") if profile else "")
        or detected_site
        or domain
        or author
    )
    blog_url = (profile.get("blog_url") if profile else "") or default_blog_url
    license_str = (profile.get("license") if profile else "") or "版权归原作者所有"

    # Extract and clean body container
    body_soup = _select_content_node(soup, html_content)
    root = body_soup.body or body_soup

    for sel in NOISE_SELECTORS:
        for noise in root.select(sel):
            noise.decompose()

    # Remove duplicate top-level H1 if it exactly repeats the article title
    first_h1 = root.find("h1")
    if first_h1 and _clean_text(first_h1.get_text(" ", strip=True)) == title:
        first_h1.decompose()

    _normalize_code_blocks(root, body_soup)
    image_urls = _normalize_images(root, source_url)

    # Strip empty anchor links inside headings
    for heading in root.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        for a in list(heading.find_all("a")):
            if not _clean_text(a.get_text()):
                a.decompose()
            elif (a.get("href") or "").startswith("#") and len(list(heading.children)) == 1:
                a.unwrap()

    converter = _BlogMarkdownConverter(heading_style="ATX", bullets="-", escape_asterisks=False, escape_underscores=False)
    markdown_body = _postprocess_markdown(converter.convert_soup(root))

    summary = _extract_summary(soup, markdown_body)

    return ExtractedArticle(
        title=title,
        author=str(author).strip(),
        blog_name=str(blog_name).strip(),
        blog_url=str(blog_url).strip(),
        source_url=source_url,
        published_at=published_at,
        tags=tags,
        summary=summary,
        license=str(license_str).strip(),
        markdown_body=markdown_body,
        image_urls=image_urls,
    )
