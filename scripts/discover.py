"""Blog article URL discovery, friend-link crawling, and candidate qualification."""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import deque
from dataclasses import asdict, dataclass, field
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, unquote, urljoin, urlsplit, urlunsplit

import httpx
from bs4 import BeautifulSoup

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.common import (
    extract_domain,
    find_blog_profile,
    is_blocked_domain,
    load_blocklist,
    load_blogs,
    normalize_url,
)
from scripts.extractor import _clean_text, _get_meta, detect_reprint_prohibition
from scripts.image_handler import DEFAULT_USER_AGENT


@dataclass
class DiscoveryResult:
    """Summary of article URL discovery across feeds, sitemaps, and archive pages."""

    blog_url: str
    domain: str
    article_urls: list[str] = field(default_factory=list)
    feeds_checked: list[str] = field(default_factory=list)
    sitemaps_checked: list[str] = field(default_factory=list)
    archive_pages_checked: list[str] = field(default_factory=list)
    unreachable: list[tuple[str, str]] = field(default_factory=list)
    reprint_prohibited: bool = False
    reprint_reason: str = ""


@dataclass
class FriendLinkCandidate:
    """Discovered external blog link from a friend-link / blogroll page."""

    url: str
    domain: str
    anchor_text: str
    found_on: str


@dataclass
class BlogEvaluation:
    """Qualification assessment of a candidate independent cybersecurity blog."""

    blog_url: str
    domain: str
    reachable: bool
    allowed: bool
    reject_reason: str
    is_chinese_sec_blog: bool
    framework: str
    author: str
    blog_name: str
    rss: str
    sitemap: str
    archives_url: str
    sample_post_count: int


_EXCLUDED_PATH_PATTERNS = [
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
    re.compile(r"^(?:/index\.php)?/box/nav(?:/index\.html?)?/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/(?:posts|post|blog)/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/(?:posts|post|blog)/page/\d+/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/blog/\d+/?$", re.IGNORECASE),
    re.compile(r"^(?:.*/)?google[0-9a-f]+\.html$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/directory/?$", re.IGNORECASE),
    re.compile(r"^(?:/index\.php)?/thanks(?:/index\.html?)?/?$", re.IGNORECASE),
    re.compile(r"^(?:.*/)?about-me(?:\.html?)?/?$", re.IGNORECASE),
    re.compile(r"^(?:.*/)?static/404(?:\.html?)?/?$", re.IGNORECASE),
    re.compile(r"^/images/.*\.html?$", re.IGNORECASE),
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
        r"^(?:/index\.php)?/box(?:/(?:gallery|music|movies|games?|bangumis?)(?:\.html?|/.*)?)?/?$",
        re.IGNORECASE,
    ),
    re.compile(
        r"^(?:/index\.php)?/personal(?:/(?:bb|talk|shuoshuo|about|links?)(?:\.html?|/.*)?)?/?$",
        re.IGNORECASE,
    ),
    re.compile(r"^/baidu[-_]verify[-_].*", re.IGNORECASE),
    re.compile(
        r"^(?:/index\.php)?/(?:友链|友情链接|留言板|图片墙|关于|关于我|归档|资源库|追番|追剧|游戏库|歌单|影单|碎碎念|说说|招聘|招新|加入我们)(?:\.html?|/page/\d+|/.*)?$"
    ),
    re.compile(r"^/(?:robots\.txt|sitemap[^/]*\.xml)$", re.IGNORECASE),
]

_EXCLUDED_EXTENSIONS = {
    ".xml", ".json", ".rss", ".atom", ".css", ".js", ".png", ".jpg", ".jpeg",
    ".webp", ".gif", ".svg", ".ico", ".pdf", ".zip", ".tar", ".gz", ".7z",
    ".txt", ".woff", ".woff2", ".ttf", ".eot", ".map", ".mp4", ".mp3",
}

_ARCHIVE_ARTICLE_SELECTORS = [
    "article a[href]",
    ".post-title a[href]",
    ".posttitle a[href]",
    ".archive-item a[href]",
    ".archive-post a[href]",
    ".archive-list a[href]",
    "a.archive-article-title[href]",
    ".list-group-item a[href]",
    "a.list-group-item[href]",
    ".entry-title a[href]",
    "a.post-link[href]",
    ".post-list a[href]",
    ".article-title a[href]",
    ".post-item a[href]",
    ".post-card a[href]",
]

_POST_PATH_HEURISTIC_RE = re.compile(
    r"(?:/(?:19|20)\d{2}/\d{2}/|/posts?/|/archives/\d+/?$|/archives/[^/]+\.html$|/pages/|/p/[^/]+|/article/)",
    re.IGNORECASE,
)

_PAGINATION_PATH_RE = re.compile(
    r"^/(?:archives/|posts/|post/|blog/)?page/\d+/?$|^/archives/(?:19|20)\d{2}(?:/\d{2})?/?$",
    re.IGNORECASE,
)

_NON_BLOG_DOMAINS = {
    "github.com",
    "gitlab.com",
    "gitee.com",
    "twitter.com",
    "x.com",
    "t.me",
    "telegram.me",
    "bilibili.com",
    "youtube.com",
    "youtu.be",
    "weibo.com",
    "qq.com",
    "gov.cn",
    "edu.cn",
    "hexo.io",
    "gohugo.io",
    "wordpress.org",
    "typecho.org",
    "halo.run",
    "creativecommons.org",
    "beian.miit.gov.cn",
    "beian.mps.gov.cn",
    "travellings.cn",
    "foreverblog.cn",
    "boyouquan.com",
    "shields.io",
    "gravatar.com",
    "cloudflare.com",
    "jsdelivr.net",
    "w3.org",
    "mozilla.org",
    "google.com",
    "baidu.com",
    "bing.com",
    "npmjs.com",
    "pypi.org",
    "docker.com",
    "apache.org",
    "music.163.com",
    "163.com",
    "php.net",
    "fluid-dev.com",
    "python.org",
    "rust-lang.org",
    "golang.org",
    "go.dev",
    "kernel.org",
    "debian.org",
    "ubuntu.com",
    "archlinux.org",
    "redhat.com",
    "microsoft.com",
    "apple.com",
    "oracle.com",
    "wikipedia.org",
    "wikimedia.org",
    "stackoverflow.com",
    "stackexchange.com",
    "reddit.com",
    "discord.com",
    "discord.gg",
    "linkedin.com",
    "facebook.com",
    "instagram.com",
    "douban.com",
    "xiaohongshu.com",
    "tiktok.com",
    "douyin.com",
    "iqiyi.com",
    "youku.com",
    "v2ex.com",
    "linux.do",
    "hostloc.com",
    "nodeseek.com",
    "vercel.com",
    "netlify.com",
    "vuejs.org",
    "reactjs.org",
    "react.dev",
    "vitejs.dev",
    "vitepress.dev",
    "getbootstrap.com",
    "tailwindcss.com",
    "fontawesome.com",
    "iconfont.cn",
    "butterfly.js.org",
    "theme-next.js.org",
    "theme-next.iissnan.com",
    "waline.js.org",
    "giscus.app",
    "utteranc.es",
    "disqus.com",
    "valine.js.org",
    "twikoo.js.org",
    "cve.mitre.org",
    "nvd.nist.gov",
    "cvedetails.com",
    "exploit-db.com",
    "portswigger.net",
    "owasp.org",
    "kali.org",
    "tenable.com",
    "rapid7.com",
    "aliyun.com",
    "cloud.baidu.com",
    "cloud.huawei.com",
    "aws.amazon.com",
    "spotify.com",
    "soundcloud.com",
}

_PORTAL_DOMAINS = {
    "cnblogs.com",
    "yuque.com",
    "notion.site",
    "feishu.cn",
    "wolai.com",
    "flowus.cn",
    "gitbook.io",
}

_HIGH_SPEC_CJK_SEC_KEYWORDS = (
    "漏洞", "渗透", "反序列化", "代码审计", "内网", "提权", "免杀",
    "sql注入", "内存马", "红队", "蓝队", "应急响应", "溯源", "域渗透",
    "绕过", "二进制", "缓冲区溢出", "堆溢出", "栈溢出", "加壳", "脱壳",
    "web安全", "网络安全", "信息安全", "云安全", "容器逃逸", "沙箱逃逸",
    "权限维持", "横向移动", "信息收集", "漏洞分析", "漏洞复现", "漏洞挖掘",
    "渗透测试", "安全研究", "安全笔记", "逆向分析", "密码学", "木马",
)

_HIGH_SPEC_ASCII_SEC_RE = re.compile(
    r"(?<![a-z0-9])("
    r"cve(?:-\d{4}-\d+)?|pwn|xss|sqli|rce|ssrf|csrf|xxe|ssti|jndi|"
    r"waf|ctf|webshell|shellcode|exploit|payload|kerberos|uaf|rop|frida|"
    r"fuzz|poc|shiro|fastjson|log4j|weblogic|struts|thinkphp|"
    r"cobalt\s*strike|metasploit|burp\s*suite|reverse\s*engineering|"
    r"binary\s*exploitation|privilege\s*escalation"
    r")(?![a-z0-9])",
    re.IGNORECASE,
)

_SIMPLIFIED_MARKERS = set(
    "这为国发说时来对开经与实学业动现体机点种将进问见给过长间话头门关设义认战图变应条从该记"
    "网络码审绕击载权隐构数据库务统软协议证书钥签调试编译汇运环档笔录专总结术滤验证测阶传"
    "执写读获节处扫伪恶细节"
)

_TRADITIONAL_MARKERS = set(
    "這為國發說時來對開經與實學業動現體機點種將進問見給過長間話頭門關設義認戰圖變應條從該記"
    "網絡碼審繞擊載權隱構數據庫務統軟協議證書鑰簽調試編譯匯運環檔筆錄專總結術濾驗證測階傳"
    "執寫讀獲節處掃偽惡細節"
)

_THEME_OR_DOC_TITLE_RE = re.compile(
    r"(?:theme\s*doc|使用指南|官方文档|manual|reference\s*manual|网易云音乐|hexo-theme-)",
    re.IGNORECASE,
)


def _parse_retry_after(value: str | None, default: float = 2.0) -> float:
    if not value:
        return default
    raw = value.strip()
    if raw.isdigit():
        return float(int(raw))
    try:
        target_dt = parsedate_to_datetime(raw)
        delta = target_dt.timestamp() - time.time()
        return max(0.0, delta)
    except Exception:
        return default


def _rate_limited_get(
    http: httpx.Client,
    url: str,
    *,
    delay: float,
    last_request_ts: dict[str, float],
    max_retries: int = 2,
) -> httpx.Response:
    """Perform a polite GET request with per-domain delay and Retry-After handling."""
    headers = {
        "User-Agent": DEFAULT_USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    }
    dom = extract_domain(url)
    last_exc: Exception | None = None

    for attempt in range(max_retries + 1):
        if delay > 0 and dom in last_request_ts:
            elapsed = time.monotonic() - last_request_ts[dom]
            if elapsed < delay:
                time.sleep(delay - elapsed)
        last_request_ts[dom] = time.monotonic()

        try:
            resp = http.get(url, headers=headers)
            if resp.status_code in (429, 503):
                retry_after = _parse_retry_after(resp.headers.get("Retry-After"), default=1.0 * (attempt + 1))
                if retry_after > 15.0:
                    raise RuntimeError(f"HTTP {resp.status_code} Retry-After={retry_after:.1f}s (>15s)")
                if attempt < max_retries:
                    if delay > 0 or resp.headers.get("Retry-After"):
                        time.sleep(min(15.0, max(0.0, retry_after)))
                    continue
            if 500 <= resp.status_code < 600 and attempt < max_retries:
                if delay > 0:
                    time.sleep(min(5.0, delay * (attempt + 1)))
                continue
            resp.raise_for_status()
            if not resp.encoding or resp.encoding.lower() in ("iso-8859-1", "latin-1"):
                resp.encoding = resp.apparent_encoding or "utf-8"
            return resp
        except Exception as exc:
            last_exc = exc
            if isinstance(exc, httpx.HTTPStatusError) and exc.response.status_code in (400, 401, 403, 404, 410):
                raise
            if attempt < max_retries:
                if delay > 0:
                    time.sleep(min(5.0, 0.5 * (attempt + 1)))
                continue
            raise
    raise RuntimeError(str(last_exc))


def _ensure_dir_base(blog_url: str) -> tuple[str, str, str]:
    """Return (base_dir_url, root_url, blog_subpath) for relative and root probing."""
    parsed = urlsplit(blog_url.strip())
    scheme = parsed.scheme or "https"
    netloc = parsed.netloc
    root_url = f"{scheme}://{netloc}/"
    path = parsed.path or "/"
    if not path.endswith("/") and "." not in Path(path).name:
        path = path + "/"
    base_dir_url = urlunsplit((scheme, netloc, path, "", ""))
    subpath = path.rstrip("/")
    if subpath in ("", "/archives", "/posts", "/post"):
        subpath = ""
    return base_dir_url, root_url, subpath


def _same_site(url: str, target_domain: str) -> bool:
    dom = extract_domain(url)
    return bool(dom) and dom == target_domain


def _domain_matches(host: str, rule: str) -> bool:
    h = host.lower().lstrip(".")
    if h.startswith("www."):
        h = h[4:]
    r = rule.lower().lstrip(".")
    return h == r or h.endswith("." + r)


def _is_non_blog_domain(url: str) -> bool:
    parsed = urlsplit(url)
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if not host:
        return True
    # Allow *.github.io personal pages, exclude github.com and *.github.com
    if host == "github.io":
        return True
    for rule in _NON_BLOG_DOMAINS:
        if _domain_matches(host, rule):
            return True
    return False


def _is_portal_domain(url: str) -> tuple[bool, str]:
    host = extract_domain(url)
    for rule in _PORTAL_DOMAINS:
        if _domain_matches(host, rule):
            return True, rule
    return False, ""


def _is_excluded_article_url(
    url: str,
    target_domain: str,
    blog_subpath: str,
    blocklist: set[str],
) -> bool:
    parsed = urlsplit(url.strip())
    if parsed.scheme.lower() not in ("http", "https"):
        return True
    if not _same_site(url, target_domain):
        return True
    blocked, _ = is_blocked_domain(url, blocklist)
    if blocked:
        return True

    raw_path = re.sub(r"/{2,}", "/", unquote(parsed.path or "/"))
    ext = Path(raw_path.lower()).suffix
    if ext in _EXCLUDED_EXTENSIONS:
        return True

    rel_path = raw_path
    decoded_subpath = unquote(blog_subpath) if blog_subpath else ""
    if decoded_subpath and raw_path.startswith(decoded_subpath):
        tail = raw_path[len(decoded_subpath):]
        rel_path = tail if tail.startswith("/") else "/" + tail

    # Root URL is never an article unless it carries meaningful query parameters (e.g. ?p=123)
    norm_check = normalize_url(url)
    norm_query = urlsplit(norm_check).query
    if norm_query:
        q_keys = {k.lower() for k, _ in parse_qsl(norm_query, keep_blank_values=True)}
        if q_keys & {"tag", "cat", "paged", "s"}:
            return True
    if rel_path in ("", "/") and not norm_query:
        return True

    for pat in _EXCLUDED_PATH_PATTERNS:
        if pat.match(rel_path) or pat.match(raw_path):
            return True

    return False


def _probe_candidates(base_dir_url: str, root_url: str, rel_paths: list[str]) -> list[str]:
    urls: list[str] = []
    seen: set[str] = set()
    for rel in rel_paths:
        for base in (base_dir_url, root_url):
            u = urljoin(base, rel)
            norm = normalize_url(u)
            if norm not in seen:
                seen.add(norm)
                urls.append(u)
    return urls


def _parse_feed_urls(xml_text: str, base_url: str) -> list[str]:
    urls: list[str] = []
    soup = BeautifulSoup(xml_text, "xml")
    # RSS 2.0 / 1.0 <item><link>
    for item in soup.find_all("item"):
        link_tag = item.find("link")
        cand = ""
        if link_tag:
            cand = (link_tag.get_text() or link_tag.get("href") or "").strip()
        if not cand:
            guid = item.find("guid")
            if guid and str(guid.get("isPermaLink", "true")).lower() != "false":
                txt = guid.get_text().strip()
                if txt.startswith(("http://", "https://")):
                    cand = txt
        if cand:
            urls.append(urljoin(base_url, cand))
    # Atom <entry><link>
    for entry in soup.find_all("entry"):
        chosen = ""
        for link_tag in entry.find_all("link"):
            rel = link_tag.get("rel")
            if isinstance(rel, list):
                rel_val = rel[0] if rel else "alternate"
            else:
                rel_val = str(rel or "alternate")
            if rel_val.lower() in ("", "alternate"):
                href = (link_tag.get("href") or link_tag.get_text() or "").strip()
                if href:
                    chosen = href
                    break
        if chosen:
            urls.append(urljoin(base_url, chosen))
    return urls


def _parse_sitemap(xml_text: str, base_url: str) -> tuple[list[str], list[str]]:
    """Return (page_urls, nested_sitemap_urls) from a sitemap XML document."""
    soup = BeautifulSoup(xml_text, "xml")
    nested_sitemaps: list[str] = []
    page_urls: list[str] = []

    for sm in soup.find_all("sitemap"):
        loc = sm.find("loc")
        if loc and loc.get_text().strip():
            nested_sitemaps.append(urljoin(base_url, loc.get_text().strip()))

    for url_tag in soup.find_all("url"):
        loc = url_tag.find("loc")
        if loc and loc.get_text().strip():
            page_urls.append(urljoin(base_url, loc.get_text().strip()))

    return page_urls, nested_sitemaps


def _extract_archive_and_pagination_links(
    html_text: str,
    page_url: str,
    target_domain: str,
    blog_subpath: str,
    blocklist: set[str],
) -> tuple[list[str], list[str]]:
    """Extract (article_links, pagination_or_subarchive_links) from an HTML page."""
    soup = BeautifulSoup(html_text, "lxml")
    article_links: list[str] = []
    page_links: list[str] = []
    seen_art: set[str] = set()
    seen_pg: set[str] = set()

    def _add_article(raw_href: str) -> None:
        if not raw_href or raw_href.startswith(("#", "mailto:", "javascript:", "tel:")):
            return
        abs_url = urljoin(page_url, raw_href)
        if _is_excluded_article_url(abs_url, target_domain, blog_subpath, blocklist):
            return
        norm = normalize_url(abs_url)
        if norm not in seen_art:
            seen_art.add(norm)
            article_links.append(norm)

    def _add_page(raw_href: str) -> None:
        if not raw_href or raw_href.startswith(("#", "mailto:", "javascript:", "tel:")):
            return
        abs_url = urljoin(page_url, raw_href)
        parsed_pg = urlsplit(abs_url)
        clean_abs_url = urlunsplit((parsed_pg.scheme, parsed_pg.netloc, parsed_pg.path, parsed_pg.query, ""))
        if not _same_site(clean_abs_url, target_domain):
            return
        norm = normalize_url(clean_abs_url)
        if norm not in seen_pg:
            seen_pg.add(norm)
            page_links.append(clean_abs_url)

    # 1. Explicit pagination selectors
    for sel in (
        "a[rel='next']",
        ".pagination a[href]",
        ".page-number[href]",
        "a.page-numbers[href]",
        "a.next[href]",
        "a.extend.next[href]",
    ):
        for a in soup.select(sel):
            _add_page(str(a.get("href") or "").strip())

    for a in soup.find_all("a", href=True):
        href = str(a.get("href") or "").strip()
        txt = _clean_text(a.get_text(" ", strip=True))
        if re.search(r"^(?:下一页|下页|Next|»|›)$", txt, re.IGNORECASE):
            _add_page(href)
            continue
        abs_url = urljoin(page_url, href)
        if _same_site(abs_url, target_domain):
            raw_path = re.sub(r"/{2,}", "/", urlsplit(abs_url).path or "/")
            rel_path = raw_path
            if blog_subpath and raw_path.startswith(blog_subpath):
                tail = raw_path[len(blog_subpath):]
                rel_path = tail if tail.startswith("/") else "/" + tail
            if _PAGINATION_PATH_RE.match(rel_path) or _PAGINATION_PATH_RE.match(raw_path):
                _add_page(href)

    # 2. Framework-aware article selectors
    for sel in _ARCHIVE_ARTICLE_SELECTORS:
        for a in soup.select(sel):
            _add_article(str(a.get("href") or "").strip())

    # 3. Date / post-path heuristics inside main/archive containers (excluding nav/header/footer)
    content_soup = BeautifulSoup(html_text, "lxml")
    for chrome in content_soup.select("nav, header, footer, .sidebar, .widget"):
        chrome.decompose()
    for a in content_soup.find_all("a", href=True):
        href = str(a.get("href") or "").strip()
        abs_url = urljoin(page_url, href)
        if _POST_PATH_HEURISTIC_RE.search(urlsplit(abs_url).path or ""):
            _add_article(href)

    return article_links, page_links


def _is_listing_page_html(html_text: str) -> bool:
    """Return True if HTML is a Hugo/Hexo section, taxonomy listing, or 404/redirect stub page."""
    soup = BeautifulSoup(html_text, "lxml")
    title_txt = _clean_text(soup.title.string) if soup.title and soup.title.string else ""
    if re.match(r"^Redirecting\s+to:\s*", title_txt, re.IGNORECASE):
        return True
    if soup.find("meta", attrs={"http-equiv": re.compile(r"^refresh$", re.IGNORECASE)}):
        return True
    has_strict_single_body = bool(
        soup.select_one(
            "article.post-single, .post-single, .post-content, .post-body, "
            ".article-entry, [itemprop='articleBody'], #article-container"
        )
    )
    if has_strict_single_body:
        return False

    body = soup.body
    body_classes = {str(c).lower() for c in (body.get("class") or [])} if body else set()
    if "list" in body_classes:
        return True

    has_standalone_entry_content = any(
        node.find_parent(class_=["post-entry", "archive-item", "post-card", "post-item", "archive-article"]) is None
        for node in soup.select(".entry-content")
    )
    if has_standalone_entry_content:
        return False

    listing_cards = soup.select(
        "article.post-entry, .post-entry, .archive-item, .post-card, .post-list .post-item, article.archive-article"
    )
    return len(listing_cards) >= 2


def _rel_path_for_url(url: str, blog_subpath: str) -> str:
    raw_path = re.sub(r"/{2,}", "/", urlsplit(url).path or "/")
    if blog_subpath and raw_path.startswith(blog_subpath):
        tail = raw_path[len(blog_subpath):]
        return tail if tail.startswith("/") else "/" + tail
    return raw_path


def _is_ambiguous_single_segment(url: str, blog_subpath: str) -> bool:
    parsed = urlsplit(url)
    if parsed.query:
        return False
    rel_path = _rel_path_for_url(url, blog_subpath).strip("/")
    if not rel_path or "/" in rel_path:
        return False
    if rel_path.lower().endswith((".html", ".htm", ".shtml", ".php", ".md")):
        return False
    if _POST_PATH_HEURISTIC_RE.search(parsed.path or ""):
        return False
    return True


def discover_blog_articles(
    blog_url: str,
    *,
    client: httpx.Client | None = None,
    max_pages: int = 100,
    delay: float = 0.5,
    respect_reprint: bool = False,
) -> DiscoveryResult:
    """Discover all article URLs for an independent blog via feeds, sitemaps, and archive crawl."""
    domain = extract_domain(blog_url)
    base_dir_url, root_url, blog_subpath = _ensure_dir_base(blog_url)
    blocklist = load_blocklist()
    blogs = load_blogs()
    profile = find_blog_profile(blog_url, blogs)

    result = DiscoveryResult(blog_url=blog_url, domain=domain)
    seen_articles: set[str] = set()
    raw_url_by_norm: dict[str, str] = {}
    preferred_netloc = urlsplit(blog_url).netloc.lower()

    def _same_site_key(norm_url: str) -> str:
        p = urlsplit(norm_url)
        host = (p.hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        port = f":{p.port}" if p.port else ""
        return urlunsplit((p.scheme, f"{host}{port}", p.path, p.query, ""))

    def _add_articles(candidates: list[str]) -> None:
        for cand in candidates:
            if _is_excluded_article_url(cand, domain, blog_subpath, blocklist):
                continue
            norm = normalize_url(cand)
            key = _same_site_key(norm)
            if key not in seen_articles:
                seen_articles.add(key)
                # Canonicalize www vs apex to match blog_url host
                p = urlsplit(norm)
                if preferred_netloc and p.netloc != preferred_netloc:
                    norm = urlunsplit((p.scheme, preferred_netloc, p.path, p.query, ""))
                raw_url_by_norm[norm] = cand
                result.article_urls.append(norm)

    if profile and profile.get("allow_archive") is False:
        result.reprint_prohibited = True
        result.reprint_reason = str(profile.get("skip_reason") or "config/blogs.yml allow_archive: false")
        return result

    owns_client = client is None
    http = client or httpx.Client(follow_redirects=True, timeout=20.0)
    last_request_ts: dict[str, float] = {}
    cached_html: dict[str, tuple[str, str]] = {}

    try:
        # Stage a: Homepage / entry check + robots.txt
        discovered_feed_links: list[str] = []
        robots_sitemaps: list[str] = []

        try:
            resp = _rate_limited_get(http, blog_url, delay=delay, last_request_ts=last_request_ts)
            final_home_url = str(resp.url)
            home_html = resp.text
            cached_html[normalize_url(blog_url)] = (home_html, final_home_url)
            cached_html[normalize_url(final_home_url)] = (home_html, final_home_url)

            if respect_reprint:
                prohibited, reason = detect_reprint_prohibition(home_html)
                if prohibited:
                    result.reprint_prohibited = True
                    result.reprint_reason = reason
                    return result

            home_soup = BeautifulSoup(home_html, "lxml")
            for link_tag in home_soup.find_all("link", href=True):
                rel_vals = [str(r).lower() for r in (link_tag.get("rel") or [])]
                typ = str(link_tag.get("type") or "").lower()
                if "alternate" in rel_vals and any(k in typ for k in ("rss", "atom", "xml")):
                    href = str(link_tag.get("href") or "").strip()
                    if href:
                        discovered_feed_links.append(urljoin(final_home_url, href))
        except Exception as exc:
            result.unreachable.append((blog_url, str(exc)))

        robots_url = urljoin(root_url, "robots.txt")
        try:
            r_resp = _rate_limited_get(http, robots_url, delay=delay, last_request_ts=last_request_ts, max_retries=0)
            for line in r_resp.text.splitlines():
                m = re.match(r"^\s*Sitemap:\s*(\S+)", line, re.IGNORECASE)
                if m:
                    robots_sitemaps.append(urljoin(root_url, m.group(1).strip()))
        except Exception:
            pass

        # Stage b: RSS / Atom feeds
        explicit_feeds: list[str] = []
        if profile and profile.get("rss"):
            explicit_feeds.append(str(profile["rss"]).strip())
        explicit_feeds.extend(discovered_feed_links)
        speculative_feeds = _probe_candidates(
            base_dir_url,
            root_url,
            ["index.xml", "rss.xml", "atom.xml", "feed.xml", "feed/"],
        )

        feed_candidates: list[tuple[str, bool]] = []
        seen_feeds: set[str] = set()
        for f_url in explicit_feeds:
            nf = normalize_url(f_url)
            if nf not in seen_feeds:
                seen_feeds.add(nf)
                feed_candidates.append((f_url, True))
        for f_url in speculative_feeds:
            nf = normalize_url(f_url)
            if nf not in seen_feeds:
                seen_feeds.add(nf)
                feed_candidates.append((f_url, False))

        for f_url, is_explicit in feed_candidates:
            result.feeds_checked.append(f_url)
            try:
                resp = _rate_limited_get(http, f_url, delay=delay, last_request_ts=last_request_ts, max_retries=1 if is_explicit else 0)
                if "<rss" not in resp.text[:1024].lower() and "<feed" not in resp.text[:1024].lower() and "<rdf" not in resp.text[:1024].lower():
                    # Might be HTML 200 fallback; parse only if item/entry exists
                    if "<item" not in resp.text and "<entry" not in resp.text:
                        continue
                _add_articles(_parse_feed_urls(resp.text, str(resp.url)))
            except httpx.HTTPStatusError as exc:
                if is_explicit or exc.response.status_code != 404:
                    result.unreachable.append((f_url, str(exc)))
            except Exception as exc:
                result.unreachable.append((f_url, str(exc)))

        # Stage c: Sitemaps (supports nested sitemapindex up to depth 2)
        explicit_sitemaps: list[str] = []
        if profile and profile.get("sitemap"):
            explicit_sitemaps.append(str(profile["sitemap"]).strip())
        explicit_sitemaps.extend(robots_sitemaps)
        speculative_sitemaps = _probe_candidates(
            base_dir_url,
            root_url,
            ["sitemap.xml", "sitemap_index.xml", "post-sitemap.xml"],
        )

        sm_queue: deque[tuple[str, int, bool]] = deque()
        seen_sitemaps: set[str] = set()
        for sm_url in explicit_sitemaps:
            ns = normalize_url(sm_url)
            if ns not in seen_sitemaps:
                seen_sitemaps.add(ns)
                sm_queue.append((sm_url, 0, True))
        for sm_url in speculative_sitemaps:
            ns = normalize_url(sm_url)
            if ns not in seen_sitemaps:
                seen_sitemaps.add(ns)
                sm_queue.append((sm_url, 0, False))

        while sm_queue:
            sm_url, depth, is_explicit = sm_queue.popleft()
            result.sitemaps_checked.append(sm_url)
            try:
                resp = _rate_limited_get(http, sm_url, delay=delay, last_request_ts=last_request_ts, max_retries=1 if is_explicit else 0)
                if "<urlset" not in resp.text[:2048].lower() and "<sitemapindex" not in resp.text[:2048].lower():
                    continue
                page_urls, nested = _parse_sitemap(resp.text, str(resp.url))
                _add_articles(page_urls)
                if depth < 2:
                    for n_url in nested:
                        ns = normalize_url(n_url)
                        if ns not in seen_sitemaps:
                            seen_sitemaps.add(ns)
                            sm_queue.append((n_url, depth + 1, True))
            except httpx.HTTPStatusError as exc:
                if is_explicit or exc.response.status_code != 404:
                    result.unreachable.append((sm_url, str(exc)))
            except Exception as exc:
                result.unreachable.append((sm_url, str(exc)))

        # Stage d: HTML Archive & Pagination crawl
        archive_queue: deque[tuple[str, bool]] = deque()
        seen_archive_pages: set[str] = set()

        def _enqueue_archive(url: str, is_explicit: bool) -> None:
            norm = normalize_url(url)
            if norm not in seen_archive_pages and _same_site(url, domain):
                seen_archive_pages.add(norm)
                archive_queue.append((url, is_explicit))

        if profile and profile.get("archives_url"):
            _enqueue_archive(str(profile["archives_url"]).strip(), True)
        _enqueue_archive(blog_url, True)
        for cand in _probe_candidates(base_dir_url, root_url, ["archives/", "posts/", "post/", "blog/"]):
            _enqueue_archive(cand, False)

        pages_crawled = 0
        while archive_queue and pages_crawled < max_pages:
            arch_url, is_explicit = archive_queue.popleft()
            norm_arch = normalize_url(arch_url)
            result.archive_pages_checked.append(arch_url)
            pages_crawled += 1

            try:
                if norm_arch in cached_html:
                    html_text, final_arch_url = cached_html[norm_arch]
                else:
                    resp = _rate_limited_get(
                        http,
                        arch_url,
                        delay=delay,
                        last_request_ts=last_request_ts,
                        max_retries=1 if is_explicit else 0,
                    )
                    html_text, final_arch_url = resp.text, str(resp.url)
                    cached_html[norm_arch] = (html_text, final_arch_url)

                art_links, pg_links = _extract_archive_and_pagination_links(
                    html_text, final_arch_url, domain, blog_subpath, blocklist
                )
                _add_articles(art_links)
                for p_link in pg_links:
                    _enqueue_archive(p_link, True)
            except httpx.HTTPStatusError as exc:
                # Homepage failure was already recorded in Stage a if blog_url == arch_url
                if norm_arch != normalize_url(blog_url) and (is_explicit or exc.response.status_code != 404):
                    result.unreachable.append((arch_url, str(exc)))
            except Exception as exc:
                if norm_arch != normalize_url(blog_url):
                    result.unreachable.append((arch_url, str(exc)))

        # Stage e: Exclude section/list pages masquerading as single-segment URLs in sitemaps
        if result.article_urls:
            all_rel_paths = [_rel_path_for_url(u, blog_subpath).rstrip("/") for u in result.article_urls]
            section_prefixes: set[str] = set()
            for u in result.article_urls:
                if _is_ambiguous_single_segment(u, blog_subpath):
                    rp = _rel_path_for_url(u, blog_subpath).rstrip("/")
                    if rp and any(other.startswith(rp + "/") for other in all_rel_paths):
                        section_prefixes.add(u)
            if section_prefixes:
                result.article_urls = [u for u in result.article_urls if u not in section_prefixes]

            ambiguous = [u for u in result.article_urls if _is_ambiguous_single_segment(u, blog_subpath)]
            has_post_prefixed = any(
                _POST_PATH_HEURISTIC_RE.search(urlsplit(u).path or "") for u in result.article_urls
            )
            if ambiguous and ((has_post_prefixed and len(ambiguous) <= 25) or len(ambiguous) <= 10):
                listing_urls: set[str] = set()
                for amb_url in ambiguous:
                    fetch_target = raw_url_by_norm.get(amb_url, amb_url)
                    norm_amb = normalize_url(fetch_target)
                    try:
                        if norm_amb in cached_html:
                            amb_html, _ = cached_html[norm_amb]
                        else:
                            amb_resp = _rate_limited_get(
                                http,
                                fetch_target,
                                delay=delay,
                                last_request_ts=last_request_ts,
                                max_retries=0,
                            )
                            amb_html = amb_resp.text
                        if _is_listing_page_html(amb_html):
                            listing_urls.add(amb_url)
                    except Exception:
                        continue
                if listing_urls:
                    result.article_urls = [u for u in result.article_urls if u not in listing_urls]

    finally:
        if owns_client:
            http.close()

    return result


def _normalize_blog_candidate_url(raw_url: str) -> str:
    parsed = urlsplit(raw_url.strip())
    scheme = (parsed.scheme or "https").lower()
    netloc = parsed.netloc.lower()
    path = re.sub(r"/{2,}", "/", parsed.path or "/")
    if not path.endswith("/"):
        # Preserve trailing slash for root or directory-like blog URLs
        if "." not in Path(path).name:
            path = path + "/"
    return urlunsplit((scheme, netloc, path, "", ""))


def discover_friend_links(
    blog_url: str,
    *,
    client: httpx.Client | None = None,
    blocklist: set[str] | None = None,
    delay: float = 0.5,
) -> list[FriendLinkCandidate]:
    """Discover external personal blog candidates from friend-link / blogroll pages."""
    loaded_blocklist = blocklist if blocklist is not None else load_blocklist()
    source_domain = extract_domain(blog_url)
    base_dir_url, root_url, _ = _ensure_dir_base(blog_url)

    owns_client = client is None
    http = client or httpx.Client(follow_redirects=True, timeout=20.0)
    last_request_ts: dict[str, float] = {}

    results: list[FriendLinkCandidate] = []
    seen_domains: set[str] = set()

    def _consider_link(raw_href: str, anchor_text: str, found_on: str) -> None:
        if not raw_href or not raw_href.startswith(("http://", "https://")):
            return
        cand_url = _normalize_blog_candidate_url(raw_href)
        cand_domain = extract_domain(cand_url)
        if not cand_domain or cand_domain == source_domain:
            return
        blocked, _ = is_blocked_domain(cand_url, loaded_blocklist)
        if blocked or _is_non_blog_domain(cand_url):
            return
        if cand_domain in seen_domains:
            return
        seen_domains.add(cand_domain)
        results.append(
            FriendLinkCandidate(
                url=cand_url,
                domain=cand_domain,
                anchor_text=_clean_text(anchor_text)[:80] or cand_domain,
                found_on=found_on,
            )
        )

    try:
        probe_urls = _probe_candidates(
            base_dir_url,
            root_url,
            ["friends/", "links/", "friend/", "link/", "友链/", "blogroll/"],
        )
        discovered_friend_pages: list[str] = []

        # Inspect homepage for nav/sidebar links to friend-link pages & dedicated friend-link sections
        try:
            home_resp = _rate_limited_get(http, blog_url, delay=delay, last_request_ts=last_request_ts)
            home_final = str(home_resp.url)
            home_soup = BeautifulSoup(home_resp.text, "lxml")

            for a in home_soup.find_all("a", href=True):
                href = str(a.get("href") or "").strip()
                txt = _clean_text(a.get_text(" ", strip=True))
                if re.search(r"友链|友情链接|friends?|links?|邻舍|博友|blogroll", f"{href} {txt}", re.IGNORECASE):
                    abs_url = urljoin(home_final, href)
                    if _same_site(abs_url, source_domain):
                        discovered_friend_pages.append(abs_url)

            # Check explicit friend-link containers on homepage (excluding generic chrome)
            for container in home_soup.select(
                "[class*='friend'], [id*='friend'], [class*='blogroll'], [id*='blogroll'], [class*='flink'], [id*='flink']"
            ):
                if container.name in ("nav", "header", "footer"):
                    continue
                for a in container.find_all("a", href=True):
                    _consider_link(urljoin(home_final, str(a.get("href") or "")), a.get_text(" ", strip=True), home_final)
        except Exception:
            pass

        all_friend_pages: list[str] = []
        seen_pages: set[str] = set()
        for p in [*discovered_friend_pages, *probe_urls]:
            np = normalize_url(p)
            if np not in seen_pages:
                seen_pages.add(np)
                all_friend_pages.append(p)

        for f_page in all_friend_pages:
            try:
                resp = _rate_limited_get(http, f_page, delay=delay, last_request_ts=last_request_ts, max_retries=0)
                final_page = str(resp.url)
                soup = BeautifulSoup(resp.text, "lxml")

                # Prefer main/article/friend containers and strip site chrome
                main_soup = BeautifulSoup(resp.text, "lxml")
                for chrome in main_soup.select("header, nav, footer, .toc, #toc, .post-copyright"):
                    chrome.decompose()

                containers = main_soup.select(
                    "[class*='friend'], [id*='friend'], [class*='flink'], [id*='flink'], "
                    "[class*='blogroll'], [class*='links'], article, main, .post-content, .markdown-body"
                )
                target_nodes = containers if containers else ([main_soup.body] if main_soup.body else [main_soup])
                for node in target_nodes:
                    for a in node.find_all("a", href=True):
                        href = str(a.get("href") or "").strip()
                        if not href or href.startswith(("#", "mailto:", "javascript:")):
                            continue
                        abs_href = urljoin(final_page, href)
                        _consider_link(abs_href, a.get_text(" ", strip=True), final_page)
            except Exception:
                continue
    finally:
        if owns_client:
            http.close()

    return results


def _detect_framework(html_text: str) -> str:
    low = html_text.lower()
    if "fixit" in low or "hugo-fixit" in low:
        return "hugo-fixit"
    if "loveit" in low:
        return "hugo-loveit"
    if "papermod" in low:
        return "hugo-papermod"
    if "hugo-theme-stack" in low:
        return "hugo-stack"
    if 'name="generator" content="hugo' in low or "hugo " in low and "gohugo" in low:
        return "hugo"
    if "hexo-theme-fluid" in low or "fluid" in low and "hexo" in low:
        return "hexo-fluid"
    if "butterfly" in low and "hexo" in low:
        return "hexo-butterfly"
    if "cactus" in low and "hexo" in low:
        return "hexo-cactus"
    if "theme-next" in low or ("next" in low and "hexo" in low):
        return "hexo-next"
    if "hexo" in low:
        return "hexo"
    if "typecho" in low:
        return "typecho"
    if "wp-content" in low or "wordpress" in low:
        return "wordpress"
    if "halo" in low and ("halo.run" in low or "halo-comment" in low):
        return "halo"
    if "vitepress" in low or "vp-doc" in low:
        return "vitepress"
    if "jekyll" in low:
        return "jekyll"
    return "custom"


def evaluate_blog_candidate(
    blog_url: str,
    *,
    client: httpx.Client | None = None,
    blocklist: set[str] | None = None,
    blogs: list[dict[str, Any]] | None = None,
    delay: float = 0.5,
    respect_reprint: bool = False,
) -> BlogEvaluation:
    """Evaluate reachability, compliance, and Chinese cybersecurity focus of a candidate blog."""
    loaded_blocklist = blocklist if blocklist is not None else load_blocklist()
    loaded_blogs = blogs if blogs is not None else load_blogs()
    domain = extract_domain(blog_url)

    def _reject(reason: str, *, reachable: bool = True) -> BlogEvaluation:
        return BlogEvaluation(
            blog_url=blog_url,
            domain=domain,
            reachable=reachable,
            allowed=False,
            reject_reason=reason,
            is_chinese_sec_blog=False,
            framework="",
            author="",
            blog_name="",
            rss="",
            sitemap="",
            archives_url="",
            sample_post_count=0,
        )

    blocked, matched_rule = is_blocked_domain(blog_url, loaded_blocklist)
    if blocked:
        return _reject(f"命中黑名单规则 ({matched_rule})")

    portal, portal_rule = _is_portal_domain(blog_url)
    if portal:
        return _reject(f"非独立个人博客（多人门户/笔记平台: {portal_rule}）")

    if _is_non_blog_domain(blog_url):
        return _reject(f"非独立个人博客域名/平台或官方文档 ({domain})")

    profile = find_blog_profile(blog_url, loaded_blogs)
    if profile and profile.get("allow_archive") is False:
        return _reject(str(profile.get("skip_reason") or "config/blogs.yml 标记为 allow_archive: false"))

    owns_client = client is None
    http = client or httpx.Client(follow_redirects=True, timeout=20.0)
    last_request_ts: dict[str, float] = {}

    try:
        try:
            home_resp = _rate_limited_get(http, blog_url, delay=delay, last_request_ts=last_request_ts)
        except Exception as exc:
            return _reject(f"无法访问首页: {exc}", reachable=False)

        final_url = str(home_resp.url)
        final_domain = extract_domain(final_url) or domain

        blocked_final, rule_final = is_blocked_domain(final_url, loaded_blocklist)
        if blocked_final:
            return _reject(f"重定向后命中黑名单规则 ({rule_final})")

        portal_final, p_rule_final = _is_portal_domain(final_url)
        if portal_final:
            return _reject(f"重定向后命中门户平台 ({p_rule_final})")

        if _is_non_blog_domain(final_url):
            return _reject(f"重定向后命中非独立博客平台/官方文档 ({final_domain})")

        profile_final = find_blog_profile(final_url, loaded_blogs)
        if profile_final and profile_final.get("allow_archive") is False:
            return _reject(str(profile_final.get("skip_reason") or "config/blogs.yml 标记为 allow_archive: false"))

        home_html = home_resp.text
        if respect_reprint:
            prohibited, reason = detect_reprint_prohibition(home_html)
            if prohibited:
                return _reject(f"首页包含禁止转载声明: {reason}")

        base_dir_url, root_url, blog_subpath = _ensure_dir_base(final_url)

        # Probe /about/ for site-wide copyright / non-reprint statement when respect_reprint is enabled
        if respect_reprint:
            for about_url in _probe_candidates(base_dir_url, root_url, ["about/"]):
                try:
                    about_resp = _rate_limited_get(http, about_url, delay=delay, last_request_ts=last_request_ts, max_retries=0)
                    about_prohibited, about_reason = detect_reprint_prohibition(about_resp.text)
                    if about_prohibited:
                        return _reject(f"关于页 ({about_url}) 包含禁止转载声明: {about_reason}")
                except Exception:
                    continue

        home_soup = BeautifulSoup(home_html, "lxml")
        framework = _detect_framework(home_html)

        site_meta = _get_meta(home_soup, "og:site_name", "application-name")
        title_txt = _clean_text(home_soup.title.string) if home_soup.title and home_soup.title.string else ""
        blog_name = _clean_text(site_meta[0]) if site_meta else title_txt or final_domain

        author_meta = _get_meta(home_soup, "author", "article:author")
        author = _clean_text(author_meta[0]) if author_meta else ""
        if not author or author.lower() in {"me", "admin", "author", "root", "user"}:
            author = final_domain.split(".")[0] if final_domain else "unknown"

        rss_url = ""
        for link_tag in home_soup.find_all("link", href=True):
            rel_vals = [str(r).lower() for r in (link_tag.get("rel") or [])]
            typ = str(link_tag.get("type") or "").lower()
            if "alternate" in rel_vals and any(k in typ for k in ("rss", "atom", "xml")):
                rss_url = urljoin(final_url, str(link_tag.get("href") or "").strip())
                break

        sitemap_url = ""
        for sm_cand in _probe_candidates(base_dir_url, root_url, ["sitemap.xml"]):
            try:
                sm_resp = _rate_limited_get(http, sm_cand, delay=delay, last_request_ts=last_request_ts, max_retries=0)
                if "<urlset" in sm_resp.text[:2048].lower() or "<sitemapindex" in sm_resp.text[:2048].lower():
                    sitemap_url = str(sm_resp.url)
                    break
            except Exception:
                continue

        archives_url = ""
        for arch_cand in _probe_candidates(base_dir_url, root_url, ["archives/"]):
            try:
                arch_resp = _rate_limited_get(http, arch_cand, delay=delay, last_request_ts=last_request_ts, max_retries=0)
                if arch_resp.status_code == 200:
                    archives_url = str(arch_resp.url)
                    break
            except Exception:
                continue

        # Gather candidate post links from homepage + RSS + archives
        sample_links, _ = _extract_archive_and_pagination_links(
            home_html, final_url, final_domain, blog_subpath, loaded_blocklist
        )
        if not sample_links and rss_url:
            try:
                rss_resp = _rate_limited_get(http, rss_url, delay=delay, last_request_ts=last_request_ts, max_retries=0)
                for u in _parse_feed_urls(rss_resp.text, str(rss_resp.url)):
                    if not _is_excluded_article_url(u, final_domain, blog_subpath, loaded_blocklist):
                        sample_links.append(normalize_url(u))
            except Exception:
                pass

        html_tag = home_soup.find("html")
        html_lang = str(html_tag.get("lang") or "").strip().lower() if html_tag else ""
        for noise in home_soup.select("script, style, noscript, svg"):
            noise.decompose()

        combined_texts = [home_soup.get_text(" ", strip=True)]
        for post_url in sample_links[:3]:
            try:
                p_resp = _rate_limited_get(http, post_url, delay=delay, last_request_ts=last_request_ts, max_retries=0)
                if respect_reprint:
                    p_prohibited, p_reason = detect_reprint_prohibition(p_resp.text)
                    if p_prohibited:
                        return _reject(f"文章页 ({post_url}) 包含禁止转载声明: {p_reason}")
                p_soup = BeautifulSoup(p_resp.text, "lxml")
                for noise in p_soup.select("script, style, noscript, svg"):
                    noise.decompose()
                combined_texts.append(p_soup.get_text(" ", strip=True))
            except Exception:
                continue

        corpus = " ".join(combined_texts)
        cjk_count = len(re.findall(r"[\u4e00-\u9fff]", corpus))
        non_ws_len = len(re.sub(r"\s+", "", corpus))
        ascii_word_count = len(re.findall(r"[A-Za-z]{2,}", corpus))
        simp_count = sum(1 for ch in corpus if ch in _SIMPLIFIED_MARKERS)
        trad_count = sum(1 for ch in corpus if ch in _TRADITIONAL_MARKERS)

        is_trad_lang = html_lang.startswith(("zh-tw", "zh-hk", "zh-hant"))
        has_simplified_chinese = (
            cjk_count >= 45
            and (non_ws_len > 0 and (cjk_count / non_ws_len) >= 0.05)
            and cjk_count >= ascii_word_count * 0.20
            and simp_count >= 2
            and simp_count > trad_count
            and not (is_trad_lang and simp_count <= trad_count * 2)
        )

        corpus_low = corpus.lower()
        distinct_sec_hits = 0
        total_sec_hits = 0
        for kw in _HIGH_SPEC_CJK_SEC_KEYWORDS:
            cnt = corpus_low.count(kw)
            if cnt > 0:
                distinct_sec_hits += 1
                total_sec_hits += min(cnt, 5)

        ascii_sec_matches = [m.group(1).lower() for m in _HIGH_SPEC_ASCII_SEC_RE.finditer(corpus)]
        if ascii_sec_matches:
            distinct_ascii = set(ascii_sec_matches)
            distinct_sec_hits += len(distinct_ascii)
            for term in distinct_ascii:
                total_sec_hits += min(ascii_sec_matches.count(term), 5)

        min_distinct = 5 if _THEME_OR_DOC_TITLE_RE.search(blog_name) else 3
        is_chinese_sec = (
            has_simplified_chinese
            and distinct_sec_hits >= min_distinct
            and total_sec_hits >= 4
        )

        return BlogEvaluation(
            blog_url=final_url,
            domain=final_domain,
            reachable=True,
            allowed=True,
            reject_reason="",
            is_chinese_sec_blog=is_chinese_sec,
            framework=framework,
            author=author,
            blog_name=blog_name,
            rss=rss_url,
            sitemap=sitemap_url,
            archives_url=archives_url,
            sample_post_count=len(sample_links),
        )
    finally:
        if owns_client:
            http.close()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="独立安全博客文章发现、友链爬取与候选站合规评估工具")
    parser.add_argument("blog_url", help="目标博客首页或归档入口 URL")
    parser.add_argument("--friends", action="store_true", help="提取目标博客友链页中的独立博客候选")
    parser.add_argument("--evaluate", action="store_true", help="评估候选博客的可达性、合规性与中文安全属性")
    parser.add_argument("--max-pages", type=int, default=100, help="HTML 归档分页最大抓取页数（默认 100）")
    parser.add_argument("--delay", type=float, default=0.5, help="同域名请求最小间隔秒数（默认 0.5）")
    parser.add_argument("--respect-reprint", action="store_true", help="启用禁止转载/noarchive 声明跳过检查")
    parser.add_argument("--out-urls", type=Path, help="将发现的 URL 逐行写入指定文本文件")
    parser.add_argument("--out-report", type=Path, help="将完整 JSON 结果写入指定文件")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if args.evaluate:
        ev = evaluate_blog_candidate(
            args.blog_url, delay=args.delay, respect_reprint=args.respect_reprint
        )
        payload = asdict(ev)
        if args.out_report:
            args.out_report.parent.mkdir(parents=True, exist_ok=True)
            args.out_report.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"[EVAL] {ev.domain} | reachable={ev.reachable} | allowed={ev.allowed} | "
            f"zh_sec={ev.is_chinese_sec_blog} | framework={ev.framework} | posts={ev.sample_post_count}"
        )
        if ev.reject_reason:
            print(f"       reject_reason: {ev.reject_reason}")
        return 0 if ev.reachable else 1

    if args.friends:
        candidates = discover_friend_links(args.blog_url, delay=args.delay)
        if args.out_urls:
            args.out_urls.parent.mkdir(parents=True, exist_ok=True)
            args.out_urls.write_text("\n".join(c.url for c in candidates) + ("\n" if candidates else ""), encoding="utf-8")
        if args.out_report:
            args.out_report.parent.mkdir(parents=True, exist_ok=True)
            args.out_report.write_text(
                json.dumps([asdict(c) for c in candidates], ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        print(f"[OK] 从 {args.blog_url} 发现 {len(candidates)} 个友链候选站点")
        for c in candidates:
            print(f"  - {c.url} ({c.anchor_text})")
        return 0

    res = discover_blog_articles(
        args.blog_url,
        max_pages=args.max_pages,
        delay=args.delay,
        respect_reprint=args.respect_reprint,
    )
    if args.out_urls:
        args.out_urls.parent.mkdir(parents=True, exist_ok=True)
        args.out_urls.write_text("\n".join(res.article_urls) + ("\n" if res.article_urls else ""), encoding="utf-8")
    if args.out_report:
        args.out_report.parent.mkdir(parents=True, exist_ok=True)
        args.out_report.write_text(json.dumps(asdict(res), ensure_ascii=False, indent=2), encoding="utf-8")

    print(
        f"[OK] {res.domain}: 发现 {len(res.article_urls)} 篇文章 "
        f"(feeds={len(res.feeds_checked)}, sitemaps={len(res.sitemaps_checked)}, "
        f"archive_pages={len(res.archive_pages_checked)}, unreachable={len(res.unreachable)})"
    )
    if res.reprint_prohibited:
        print(f"[SKIP] 检测到禁止转载声明: {res.reprint_reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
