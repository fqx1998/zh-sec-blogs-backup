"""Shared utilities for zh-sec-blogs-backup scripts."""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, quote, unquote, urlencode, urlsplit, urlunsplit

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = REPO_ROOT / "config"
ARTICLES_DIR = REPO_ROOT / "articles"
INDEXES_DIR = REPO_ROOT / "indexes"

TRACKING_QUERY_PREFIXES = ("utm_", "spm", "fbclid", "gclid", "mc_", "_ga")
TRACKING_QUERY_EXACT = {"ref", "source", "from", "share", "nsukey", "isappinstalled"}
WINDOWS_RESERVED_NAMES = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}


@dataclass(frozen=True)
class ArticleRecord:
    """Loaded representation of an archived article bundle."""

    article_dir: Path
    index_path: Path
    category_dir: str
    meta: dict[str, Any]
    body: str


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    return data if isinstance(data, dict) else {}


def load_categories(config_dir: Path = CONFIG_DIR) -> list[dict[str, Any]]:
    data = load_yaml(config_dir / "categories.yml")
    return list(data.get("categories", []))


def load_blogs(config_dir: Path = CONFIG_DIR) -> list[dict[str, Any]]:
    data = load_yaml(config_dir / "blogs.yml")
    return list(data.get("blogs", []))


def load_blocklist(config_dir: Path = CONFIG_DIR) -> set[str]:
    data = load_yaml(config_dir / "blocklist.yml")
    domains = data.get("blocked_domains", [])
    return {str(d).strip().lower().lstrip(".") for d in domains if str(d).strip()}


def extract_domain(url: str) -> str:
    parsed = urlsplit(url.strip())
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def is_blocked_domain(url: str, blocked_domains: set[str] | None = None) -> tuple[bool, str]:
    """Return (is_blocked, matched_rule) if URL belongs to a major forum/aggregator."""
    blocked = blocked_domains if blocked_domains is not None else load_blocklist()
    parsed = urlsplit(url.strip())
    host = (parsed.hostname or "").lower()
    host_no_www = host[4:] if host.startswith("www.") else host
    for rule in blocked:
        rule_no_www = rule[4:] if rule.startswith("www.") else rule
        if (
            host == rule
            or host_no_www == rule_no_www
            or host.endswith("." + rule)
            or host_no_www.endswith("." + rule_no_www)
        ):
            return True, rule
    return False, ""


def find_blog_profile(url: str, blogs: list[dict[str, Any]] | None = None) -> dict[str, Any] | None:
    """Look up known independent personal blog metadata by domain."""
    profiles = blogs if blogs is not None else load_blogs()
    host = extract_domain(url)
    for item in profiles:
        domain = str(item.get("domain", "")).strip().lower()
        if domain.startswith("www."):
            domain = domain[4:]
        if domain and (host == domain or host.endswith("." + domain)):
            return item
    return None


def normalize_url(url: str) -> str:
    """Canonicalize article URL for reliable deduplication."""
    raw = url.strip()
    parsed = urlsplit(raw)
    scheme = (parsed.scheme or "https").lower()
    netloc = parsed.netloc.lower()
    if netloc.endswith(":80") and scheme == "http":
        netloc = netloc[:-3]
    elif netloc.endswith(":443") and scheme == "https":
        netloc = netloc[:-4]

    # Normalize percent-encoding and duplicate slashes in path
    path = re.sub(r"/{2,}", "/", parsed.path or "/")
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    path = quote(unquote(path), safe="/:@!$&'()*+,;=-._~")

    # Filter out tracking query parameters while keeping meaningful ones (e.g. ?p=123)
    filtered_q = []
    for k, v in parse_qsl(parsed.query, keep_blank_values=False):
        kl = k.lower()
        if kl in TRACKING_QUERY_EXACT or kl.startswith(TRACKING_QUERY_PREFIXES):
            continue
        filtered_q.append((k, v))
    filtered_q.sort()
    query = urlencode(filtered_q)

    return urlunsplit((scheme, netloc, path, query, ""))


def sanitize_slug(text: str, max_len: int = 48, fallback: str = "article") -> str:
    """Generate a readable, cross-platform safe directory/file slug."""
    cleaned = unquote(text or "").strip()
    # Remove emojis / non-printable / Windows-invalid characters
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f\r\n\t]+', " ", cleaned)
    # Keep CJK, word chars, digits, hyphens; turn other punctuation into hyphens
    cleaned = re.sub(r"[^\u4e00-\u9fffA-Za-z0-9_-]+", "-", cleaned)
    cleaned = re.sub(r"-{2,}", "-", cleaned).strip("-_ .")
    if not cleaned:
        cleaned = fallback
    if len(cleaned) > max_len:
        cleaned = cleaned[:max_len].rstrip("-_ .")
    if cleaned.lower() in WINDOWS_RESERVED_NAMES:
        cleaned = f"{cleaned}-post"
    return cleaned or fallback


def sha256_text(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse_frontmatter(markdown_text: str) -> tuple[dict[str, Any], str]:
    """Split a Markdown document into (frontmatter_dict, body_text)."""
    normalized = markdown_text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return {}, normalized
    end_match = re.search(r"\n---\s*(?:\n|$)", normalized[4:])
    if not end_match:
        return {}, normalized
    fm_raw = normalized[4 : 4 + end_match.start()]
    body_start = 4 + end_match.end()
    body = normalized[body_start:].lstrip("\n")
    loaded = yaml.safe_load(fm_raw)
    meta = loaded if isinstance(loaded, dict) else {}
    return meta, body


class _IndentDumper(yaml.SafeDumper):
    """YAML dumper that indents sequence items under mappings by 2 spaces."""

    def increase_indent(self, flow: bool = False, indentless: bool = False) -> Any:
        return super().increase_indent(flow, False)


def dump_yaml_indented(data: Any) -> str:
    """Serialize data to YAML with 2-space sequence indentation under mappings."""
    return yaml.dump(
        data,
        Dumper=_IndentDumper,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
        width=120,
    )


def dump_frontmatter(meta: dict[str, Any], body: str) -> str:
    """Serialize frontmatter dict and Markdown body into canonical UTF-8 text."""
    fm = yaml.safe_dump(
        meta,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
        width=120,
    ).strip()
    clean_body = body.replace("\r\n", "\n").strip()
    return f"---\n{fm}\n---\n\n{clean_body}\n"


def encode_md_path(path: Path, relative_to: Path) -> str:
    """Convert a filesystem path into a GitHub-safe URL-encoded relative Markdown link."""
    rel = path.relative_to(relative_to).as_posix()
    return quote(rel, safe="/-_.~")


@dataclass(frozen=True)
class ClassificationResult:
    """Structured diagnostic result of deterministic article classification."""

    category: str
    confidence: float
    margin: float
    scores: dict[str, float]
    matched_features: dict[str, list[str]]
    security_score: float
    non_security_score: float
    arbitration_reason: str
    needs_review: bool
    review_reasons: list[str]


_GENERIC_BOILERPLATE_TAGS: set[str] = {
    "博客",
    "blog",
    "技术博客",
    "个人博客",
    "学习笔记",
    "安全",
    "网络安全",
    "信息安全",
    "其他",
    "日常",
    "research",
    "skills",
    "delete blog",
    "hexo",
    "hexo-blog",
}

_AI_HYPHEN_BOUNDARY_TERMS: set[str] = {
    "ai",
    "llm",
    "agent",
    "rag",
    "mcp",
    "gpt",
    "prompt",
}

_AI_EXPLICIT_CONTEXT_TERMS: tuple[str, ...] = (
    "llm",
    "大模型",
    "ai安全",
    "大模型安全",
    "llm安全",
    "prompt注入",
    "prompt injection",
    "system prompt",
    "prompt越狱",
    "prompt泄漏",
    "prompt leaking",
    "langchain",
    "智能体",
    "openai",
    "chatgpt",
    "gpt",
    "claude",
    "deepseek",
    "ollama",
    "jailbreak",
    "模型越狱",
    "agent安全",
    "mcp安全",
    "rag安全",
    "提示词注入",
    "ai红队",
    "llm红队",
    "garak",
    "pyrit",
)

_AI_SECURITY_CONTEXT_TERMS: tuple[str, ...] = (
    "ai安全",
    "大模型安全",
    "llm安全",
    "prompt注入",
    "prompt injection",
    "提示词注入",
    "间接注入",
    "指令注入",
    "上下文污染",
    "越狱",
    "jailbreak",
    "投毒",
    "对抗",
    "adversarial",
    "模型窃取",
    "prompt泄漏",
    "leaking",
    "ai红队",
    "llm红队",
    "智能渗透",
    "ai渗透",
    "guardrail",
    "护栏",
    "成员推理",
    "garak",
    "pyrit",
    "联邦遗忘",
    "近似遗忘",
    "ai代码审计",
    "ai辅助漏洞",
    "dsh2shell",
)

_CLOUD_SECURITY_CONTEXT_TERMS: tuple[str, ...] = (
    "容器逃逸",
    "docker逃逸",
    "k8s逃逸",
    "kubernetes安全",
    "k8s安全",
    "云安全",
    "云原生安全",
    "iam提权",
    "ak/sk",
    "imds",
    "169.254.169.254",
    "kubelet未授权",
    "apiserver未授权",
    "rbac提权",
    "供应链投毒",
    "供应链攻击",
    "依赖混淆",
    "pypi投毒",
    "npm投毒",
    "恶意包",
    "虚拟化逃逸",
    "qemu逃逸",
    "vmware逃逸",
    "ci/cd安全",
    "cicd安全",
    "github actions安全",
    "terraform安全",
    "云靶场",
    "云渗透",
    "云上攻防",
    "s3桶",
    "oss接管",
    "devsecops",
)

_CLOUD_GENERIC_INFRA_TERMS: tuple[str, ...] = (
    "docker",
    "kubernetes",
    "k8s",
    "容器",
    "iam",
    "metadata",
    "serverless",
    "helm",
    "containerd",
    "runc",
    "harbor",
    "terraform",
    "供应链",
    "oss",
    "aws",
    "cloud",
)

_CLOUD_BLOG_INFRA_EXCLUSIONS: tuple[str, ...] = (
    "图床",
    "picgo",
    "picgo-core",
    "pigco-core",
    "批量换url",
    "hexo",
    "hugo",
    "typecho",
    "博客搭建",
    "静态博客",
    "个人博客",
    "edgeone",
    "esa",
    "cdn配置",
    "域名备案",
    "electron入门",
    "k8s安装",
    "k8s基础",
)

_SECURITY_CONTEXT_TERMS: tuple[str, ...] = (
    "re:cve-\\d{4}-\\d+",
    "0day",
    "1day",
    "nday",
    "漏洞",
    "渗透",
    "反序列化",
    "代码审计",
    "源码审计",
    "逃逸",
    "提权",
    "免杀",
    "内网",
    "红队",
    "蓝队",
    "溯源",
    "取证",
    "逆向",
    "恶意",
    "木马",
    "爆破",
    "劫持",
    "ctf",
    "writeup",
    "pwn",
    "xss",
    "sqli",
    "sql注入",
    "ssrf",
    "xxe",
    "ssti",
    "rce",
    "waf",
    "内存马",
    "shellcode",
    "yara",
    "sigma",
    "frida",
    "xposed",
    "prompt注入",
    "prompt injection",
    "jailbreak",
    "越狱",
    "投毒",
    "webshell",
    "payload",
    "poc",
    "exp",
    "exploit",
    "cobalt strike",
    "kerberos",
    "ntlm",
    "mimikatz",
    "密码学",
    "可证明安全",
    "密钥交换",
    "diffie-hellman",
    "公钥加密",
    "公钥密码",
    "零知识证明",
    "格密码",
    "椭圆曲线",
    "国密",
    "dnssec",
    "hsts",
    "winapi",
    "dllmain",
    "固件",
    "wpa2",
    "usrp",
    "5g-nr",
    "4g-lte",
    "aircrack-ng",
    "fuzz",
    "fuzzing",
    "攻击",
    "绕过",
    "后门",
    "未授权",
    "注入",
    "溢出",
    "恶意软件",
    "恶意代码",
    "恶意样本",
    "安全分析",
    "安全研究",
    "getshell",
    "沙箱逃逸",
    "沙盒逃逸",
    "水坑攻击",
    "原型链污染",
    "prototype pollution",
    "prototype chain pollution",
    "pyjail",
    "disable_functions",
    "suid提权",
    "权限提升",
    "com劫持",
    "cve",
)

_NON_SECURITY_CONTEXT_TERMS: tuple[str, ...] = (
    "hexo",
    "hugo",
    "typecho",
    "wordpress",
    "图床",
    "picgo",
    "picgo-core",
    "pigco-core",
    "oss",
    "cos",
    "洛谷",
    "leetcode",
    "codeforces",
    "atcoder",
    "线段树",
    "树状数组",
    "矩阵快速幂",
    "曼哈顿距离",
    "题解",
    "electron入门",
    "vue",
    "react",
    "年终总结",
    "年度总结",
    "半年总结",
    "re:20\\d{2}\\s*(?:to|-|~|至)\\s*20\\d{2}",
    "游记",
    "面经",
    "智能家居",
    "博客搭建",
    "静态博客",
    "学生认证",
    "rsshub",
    "读书笔记",
    "书评",
    "日常",
    "生活随笔",
)

_CTF_STRONG_SIGNALS: tuple[str, ...] = (
    "ctf",
    "writeup",
    "re:(?:ctf|web|pwn|re|misc|crypto|初赛|复赛|决赛|部分|全解|题解).*?\\bwp\\b",
    "re:\\bwp$",
    "ctfshow",
    "ctfhub",
    "buuctf",
    "nssctf",
    "moectf",
    "isctf",
    "polarctf",
    "polarisctf",
    "newstarctf",
    "xctf",
    "qwb",
    "suctf",
    "n1ctf",
    "vnctf",
    "xyctf",
    "ylctf",
    "lilctf",
    "sctf",
    "actf",
    "l3hctf",
    "lilacctf",
    "tpctf",
    "tgctf",
    "swampctf",
    "wolvctf",
    "tcp1pctf",
    "shctf",
    "rctf",
    "dasctf",
    "0ctf",
    "d3ctf",
    "geekctf",
    "litctf",
    "b01lers",
    "0xgame",
    "imaginaryctf",
    "smileyctf",
    "nkctf",
    "pearlctf",
    "sictf",
    "uoftctf",
    "x3ctf",
    "bytectf",
    "强网杯",
    "网鼎杯",
    "蓝桥杯",
    "长城杯",
    "鹏城杯",
    "红明谷",
    "羊城杯",
    "祥云杯",
    "巅峰极客",
    "西湖论剑",
    "启航杯",
    "蓝帽杯",
    "国城杯",
    "春秋云镜",
    "春秋杯",
    "熵密杯",
    "京麒",
    "源鲁杯",
    "陇剑杯",
    "铁人三项",
    "数证杯",
    "美亚杯",
    "中科实数杯",
    "獬豸杯",
    "数字中国",
    "黄河流域",
    "盘古石",
    "安洵杯",
    "鹤城杯",
    "三个白帽",
    "sangebaimao",
    "玄机",
    "玄机靶场",
    "攻防世界",
    "pwnhub",
    "pwnable",
    "vulfocus",
    "好靶场",
    "hackergame",
    "cryptopals",
    "ethernaut",
    "flare-on",
    "flareon",
    "hgame",
    "hkcert",
    "geekchallenge",
    "ciscn",
    "defcon",
    "hackthebox",
    "htb",
    "oscp",
    "vulnhub",
    "tryhackme",
    "hmv",
    "hackmyvm",
    "cyberstrikelab",
    "mazesec",
    "portswigger",
    "datacon",
    "spc电子取证",
    "spc选拔赛",
    "parloo杯",
    "ret2shell",
    "靶机复盘",
    "靶机渗透",
    "打靶记录",
    "ctf复现",
    "解题报告",
    "re:^Machine\\s*-\\s*\\S+",
    "re:buu[-_ ]?(?:ctf|crypto|web|pwn|re|misc)",
    "re:[A-Za-z0-9^_-]*ctf[A-Za-z0-9_-]*",
)

_CTF_EXCLUSION_SIGNALS: tuple[str, ...] = (
    "non-ctf",
    "洛谷",
    "leetcode",
    "codeforces",
    "atcoder",
    "牛客",
    "线段树",
    "树状数组",
    "矩阵快速幂",
    "曼哈顿距离",
    "切比雪夫距离",
    "最短路",
    "强连通分量",
    "tarjan",
    "动态规划",
    "中国剩余定理",
    "哈夫曼树",
    "可证明安全",
    "基于diffie-hellman",
    "博客搭建",
    "usrp",
    "5g-nr",
    "4g-lte",
    "wpa2握手包",
)

_SPECIFIC_VULN_SIGNALS: tuple[str, ...] = (
    "re:cve-\\d{4}-\\d+",
    "0day",
    "1day",
    "nday",
    "fuzz",
    "fuzzing",
    "afl",
    "afl++",
    "libfuzzer",
    "syzkaller",
    "浏览器漏洞",
    "v8漏洞",
    "v8利用",
    "jit漏洞",
    "补丁对比",
    "patch diff",
    "漏洞挖掘",
    "漏洞复现",
)

_DEFAULT_MIN_SCORE = 2.5
_DEFAULT_MIN_MARGIN = 1.0


@lru_cache(maxsize=4096)
def _compile_single_term(kw_raw: str, hyphen_aware: bool = False) -> tuple[bool, str, re.Pattern[str]] | None:
    """Return (is_regex, literal_lower, compiled_pattern) for fast substring-prefiltered matching."""
    kw = kw_raw.strip()
    if not kw:
        return None
    left_b = r"(?<![A-Za-z0-9_-])" if hyphen_aware else r"(?<![A-Za-z0-9])"
    right_b = r"(?![A-Za-z0-9_-])" if hyphen_aware else r"(?![A-Za-z0-9])"

    if kw.startswith("re:"):
        expr = kw[3:].strip()
        if not expr:
            return None
        return (True, "", re.compile(rf"{left_b}(?:{expr}){right_b}", re.IGNORECASE))

    kw_low = kw.lower()
    escaped = re.escape(kw_low)
    first_ascii_word = kw_low[0].isascii() and kw_low[0].isalnum()
    last_ascii_word = kw_low[-1].isascii() and kw_low[-1].isalnum()
    prefix = left_b if first_ascii_word else ""
    suffix = right_b if last_ascii_word else ""
    return (False, kw_low, re.compile(rf"{prefix}{escaped}{suffix}", re.IGNORECASE))


def _match_terms(
    text: str,
    terms: list[str] | tuple[str, ...],
    *,
    force_hyphen_aware: bool = False,
    text_lower: str | None = None,
) -> list[str]:
    if not text or not terms:
        return []
    low = text_lower if text_lower is not None else text.lower()
    matched: list[str] = []
    for raw_term in terms:
        term = str(raw_term).strip()
        if not term:
            continue
        hyphen_aware = force_hyphen_aware or (term.lower() in _AI_HYPHEN_BOUNDARY_TERMS)
        compiled = _compile_single_term(term, hyphen_aware=hyphen_aware)
        if compiled is None:
            continue
        is_regex, lit_low, pat = compiled
        if not is_regex and lit_low not in low:
            continue
        if pat.search(text):
            matched.append(term)
    return matched


def _extract_body_zones(body: str) -> tuple[str, str]:
    """Strip attribution header and fenced code blocks, returning (headings_text, leading_prose)."""
    if not body:
        return "", ""
    normalized = body.replace("\r\n", "\n").lstrip("\n")

    # Strip standard attribution blockquote (`> **原文标题**：...` up to first `---` separator)
    if normalized.startswith(">"):
        sep_match = re.search(r"\n---\s*(?:\n|$)", normalized[:1800])
        if sep_match:
            header_slice = normalized[: sep_match.start()]
            if any(marker in header_slice for marker in ("原文标题", "原文链接", "版权声明")):
                normalized = normalized[sep_match.end() :].lstrip("\n")

    # Strip fenced code blocks (```...``` or ~~~...~~~) line-by-line so comments inside code never become headings
    prose_lines: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in normalized.splitlines():
        stripped = line.lstrip()
        fence_match = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                continue
            elif marker[0] == fence_char and len(marker) >= fence_len and stripped[len(marker) :].strip() == "":
                in_fence = False
                fence_char = ""
                fence_len = 0
                continue
        if not in_fence:
            prose_lines.append(line)

    headings: list[str] = []
    body_text_lines: list[str] = []
    for line in prose_lines:
        hm = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*$", line)
        if hm:
            headings.append(hm.group(1).strip())
        else:
            # Strip local image markdown noise
            cleaned = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", line)
            body_text_lines.append(cleaned)

    headings_text = " \n ".join(headings)
    leading_prose = "\n".join(body_text_lines).strip()[:2000]
    return headings_text, leading_prose


def compute_author_boilerplate_tags(
    records: list[ArticleRecord],
    *,
    min_articles: int = 3,
    threshold: float = 0.60,
) -> dict[str, set[str]]:
    """Identify per-author boilerplate tags appearing in >= threshold of an author's articles."""
    author_articles: dict[str, list[set[str]]] = defaultdict(list)
    for rec in records:
        author = str(rec.meta.get("author") or "").strip()
        if not author:
            continue
        raw_tags = rec.meta.get("tags") or []
        if not isinstance(raw_tags, list):
            raw_tags = []
        norm_tags = {
            str(t).strip().lstrip("#").lower()
            for t in raw_tags
            if str(t).strip().lstrip("#")
        }
        author_articles[author].append(norm_tags)

    result: dict[str, set[str]] = {}
    for author, tag_sets in author_articles.items():
        total = len(tag_sets)
        if total < min_articles:
            continue
        counts: Counter[str] = Counter()
        for ts in tag_sets:
            counts.update(ts)
        boilerplate = {tag for tag, cnt in counts.items() if (cnt / total) >= threshold}
        if boilerplate:
            result[author] = boilerplate
    return result


def load_author_boilerplate_map(
    articles_dir: Path = ARTICLES_DIR,
    *,
    min_articles: int = 3,
    threshold: float = 0.60,
) -> dict[str, set[str]]:
    """Lightweight Frontmatter-only scan to compute per-author boilerplate tag sets."""
    if not articles_dir.exists():
        return {}
    author_articles: dict[str, list[set[str]]] = defaultdict(list)
    for index_path in articles_dir.glob("*/*/index.md"):
        try:
            fm_lines: list[str] = []
            with index_path.open("r", encoding="utf-8") as fh:
                first_line = fh.readline()
                if first_line.rstrip("\r\n") != "---":
                    continue
                for line in fh:
                    if line.rstrip("\r\n").strip() == "---":
                        break
                    fm_lines.append(line)
                    if len(fm_lines) > 200:
                        break
            meta = yaml.safe_load("".join(fm_lines))
        except (OSError, yaml.YAMLError):
            continue
        if not isinstance(meta, dict):
            continue
        author = str(meta.get("author") or "").strip()
        if not author:
            continue
        raw_tags = meta.get("tags") or []
        if not isinstance(raw_tags, list):
            raw_tags = []
        norm_tags = {
            str(t).strip().lstrip("#").lower()
            for t in raw_tags
            if str(t).strip().lstrip("#")
        }
        author_articles[author].append(norm_tags)

    result: dict[str, set[str]] = {}
    for author, tag_sets in author_articles.items():
        total = len(tag_sets)
        if total < min_articles:
            continue
        counts: Counter[str] = Counter()
        for ts in tag_sets:
            counts.update(ts)
        boilerplate = {tag for tag, cnt in counts.items() if (cnt / total) >= threshold}
        if boilerplate:
            result[author] = boilerplate
    return result


def classify_article(
    title: str,
    tags: list[str],
    summary: str,
    body: str = "",
    categories: list[dict[str, Any]] | None = None,
    *,
    author: str = "",
    boilerplate_tags: set[str] | None = None,
) -> ClassificationResult:
    """Classify an article using boundary-safe multi-zone scoring, gates, and arbitration."""
    cats = categories if categories is not None else load_categories()
    title_str = (title or "").strip()
    summary_str = (summary or "").strip()
    headings_str, leading_body_str = _extract_body_zones(body or "")

    # Filter generic & author boilerplate tags without mutating caller's tags list
    ignored_tags = set(_GENERIC_BOILERPLATE_TAGS)
    author_clean = (author or "").strip().lower()
    if author_clean:
        ignored_tags.add(author_clean)
    if boilerplate_tags:
        ignored_tags.update(t.strip().lstrip("#").lower() for t in boilerplate_tags if t.strip())

    clean_tags: list[str] = []
    for t in (tags or []):
        cleaned = str(t).strip().lstrip("#")
        if cleaned and cleaned.lower() not in ignored_tags:
            clean_tags.append(cleaned)
    tags_str = " , ".join(clean_tags)

    zones: list[tuple[str, str, str, float, float]] = [
        ("title", title_str, title_str.lower(), 4.0, 6.0),
        ("tags", tags_str, tags_str.lower(), 2.5, 3.5),
        ("headings", headings_str, headings_str.lower(), 2.0, 3.0),
        ("summary", summary_str, summary_str.lower(), 1.5, 2.0),
        ("body", leading_body_str, leading_body_str.lower(), 1.0, 1.5),
    ]

    scores: dict[str, float] = {}
    matched_features: dict[str, list[str]] = {}

    for cat in cats:
        cat_id = str(cat.get("id") or "").strip()
        if not cat_id or cat_id == "99-uncategorized":
            continue
        strong_kws = [str(k) for k in (cat.get("strong_keywords") or []) if str(k).strip()]
        normal_kws = [str(k) for k in (cat.get("keywords") or []) if str(k).strip()]
        neg_kws = [str(k) for k in (cat.get("negative_keywords") or []) if str(k).strip()]

        is_ai_cat = cat_id == "09-ai-llm-security"
        total_score = 0.0
        features: list[str] = []

        for zone_name, zone_text, zone_low, norm_w, strong_w in zones:
            if not zone_text:
                continue
            strong_hits = _match_terms(zone_text, strong_kws, force_hyphen_aware=is_ai_cat, text_lower=zone_low)
            normal_hits = _match_terms(zone_text, normal_kws, force_hyphen_aware=is_ai_cat, text_lower=zone_low)
            strong_set = set(strong_hits)
            normal_only = [h for h in normal_hits if h not in strong_set]

            if strong_hits:
                total_score += len(strong_hits) * strong_w
                features.extend(f"{zone_name}:{h}*" for h in strong_hits)
            if normal_only:
                total_score += len(normal_only) * norm_w
                features.extend(f"{zone_name}:{h}" for h in normal_only)

        # Negative penalties (only from title, tags, headings, summary)
        for zone_name, zone_text, zone_low, _, _ in zones[:4]:
            penalty_w = {"title": 4.5, "tags": 3.5, "headings": 2.5, "summary": 1.5}[zone_name]
            if not zone_text or not neg_kws:
                continue
            neg_hits = _match_terms(zone_text, neg_kws, text_lower=zone_low)
            if neg_hits:
                total_score -= len(neg_hits) * penalty_w
                features.extend(f"-{zone_name}:{h}" for h in neg_hits)

        scores[cat_id] = max(0.0, round(total_score, 4))
        matched_features[cat_id] = features

    # Compute overall security vs non-security context scores
    all_high_zones = "\n".join(filter(None, [title_str, tags_str, headings_str, summary_str]))
    all_text = "\n".join(filter(None, [all_high_zones, leading_body_str]))

    sec_score = 0.0
    for zone_text, w in ((title_str, 3.0), (tags_str, 2.5), (headings_str, 1.5), (summary_str, 1.0), (leading_body_str, 0.8)):
        sec_score += len(_match_terms(zone_text, _SECURITY_CONTEXT_TERMS)) * w

    non_sec_score = 0.0
    for zone_text, w in ((title_str, 3.5), (tags_str, 2.5), (headings_str, 2.0), (summary_str, 1.5), (leading_body_str, 0.8)):
        non_sec_score += len(_match_terms(zone_text, _NON_SECURITY_CONTEXT_TERMS)) * w

    review_reasons: list[str] = []
    arbitration_reasons: list[str] = []

    # Hard Gate for 06-cloud-container
    if "06-cloud-container" in scores and scores["06-cloud-container"] > 0:
        has_cloud_sec = bool(_match_terms(all_text, _CLOUD_SECURITY_CONTEXT_TERMS))
        if not has_cloud_sec:
            # Allow generic infra terms ONLY if paired with security context in high zones
            has_generic = bool(_match_terms(all_high_zones, _CLOUD_GENERIC_INFRA_TERMS))
            if has_generic and sec_score >= 3.0 and not _match_terms(all_high_zones, _CLOUD_BLOG_INFRA_EXCLUSIONS):
                has_cloud_sec = True
        has_blog_exclusion = bool(_match_terms(title_str + "\n" + tags_str + "\n" + headings_str, _CLOUD_BLOG_INFRA_EXCLUSIONS))
        title_has_strong_cloud_sec = bool(_match_terms(title_str, _CLOUD_SECURITY_CONTEXT_TERMS))
        if not has_cloud_sec or (has_blog_exclusion and not title_has_strong_cloud_sec):
            scores["06-cloud-container"] = 0.0
            arbitration_reasons.append("gate:06_cloud_rejected_non_security")

    # Hard Gate for 09-ai-llm-security
    if "09-ai-llm-security" in scores and scores["09-ai-llm-security"] > 0:
        has_explicit_ai = bool(_match_terms(all_text, _AI_EXPLICIT_CONTEXT_TERMS, force_hyphen_aware=True))
        has_ai_sec = bool(_match_terms(all_text, _AI_SECURITY_CONTEXT_TERMS))
        # Also allow bare `prompt` ONLY when co-occurring with explicit AI/LLM terms + AI security context
        if not has_explicit_ai or not (has_ai_sec and sec_score >= 2.0):
            scores["09-ai-llm-security"] = 0.0
            arbitration_reasons.append("gate:09_ai_rejected_missing_ai_security_context")

    # Cross-Domain Arbitration Rules
    # Rule A: CTF Priority -> 10-ctf-writeups (excluding algo/OJ, non-CTF labs, standalone crypto theory, annual summaries)
    if "10-ctf-writeups" in scores:
        ctf_high_zone = "\n".join(filter(None, [title_str, tags_str]))
        ctf_hits_high = _match_terms(ctf_high_zone, _CTF_STRONG_SIGNALS)
        ctf_hits_headings = _match_terms(headings_str, _CTF_STRONG_SIGNALS)
        ctf_exclusions = _match_terms(all_high_zones, _CTF_EXCLUSION_SIGNALS)
        is_essay_summary_title = bool(_match_terms(title_str, ("年终总结", "年度总结", "半年总结", "月度总结", "大一总结", "大二总结", "游记")))
        if ctf_exclusions:
            scores["10-ctf-writeups"] = 0.0
            arbitration_reasons.append("ruleA:ctf_excluded_non_ctf_or_oj")
        elif ctf_hits_high and not is_essay_summary_title:
            best_non_ctf = max((v for cid, v in scores.items() if cid != "10-ctf-writeups"), default=0.0)
            scores["10-ctf-writeups"] = max(scores["10-ctf-writeups"] + 4.0, best_non_ctf + 2.5, 10.0)
            arbitration_reasons.append("ruleA:ctf_priority")
        elif ctf_hits_headings and not is_essay_summary_title:
            scores["10-ctf-writeups"] = max(scores["10-ctf-writeups"] + 4.0, 8.0)
            arbitration_reasons.append("ruleA:ctf_headings_boost")

    # Rule B: Specific CVE/Nday/Fuzzing vs Code Audit vs General Web
    has_specific_vuln = bool(_match_terms(all_high_zones, _SPECIFIC_VULN_SIGNALS))
    if "04-vuln-research" in scores:
        if has_specific_vuln and scores["04-vuln-research"] >= 4.0 and scores.get("10-ctf-writeups", 0.0) < 8.0:
            non_ctf_best = max(
                (v for cid, v in scores.items() if cid not in ("04-vuln-research", "10-ctf-writeups")),
                default=0.0,
            )
            if scores["04-vuln-research"] <= non_ctf_best + 1.5 and scores["04-vuln-research"] >= non_ctf_best - 4.0:
                scores["04-vuln-research"] = max(scores["04-vuln-research"], non_ctf_best + 2.0)
                arbitration_reasons.append("ruleB:specific_cve_nday_vuln_research")
        elif not has_specific_vuln:
            # Generic `漏洞分析` / `漏洞成因` must NOT outweigh explicit Web (01) or Binary (03) tech stacks
            web_or_bin = max(scores.get("01-web-security", 0.0), scores.get("03-binary-reverse", 0.0))
            if web_or_bin >= 2.5 and scores["04-vuln-research"] <= web_or_bin + 4.0:
                scores["04-vuln-research"] = min(scores["04-vuln-research"], max(0.0, web_or_bin - 1.5))
                arbitration_reasons.append("ruleB:generic_vuln_deferred_to_tech_stack")

    if "05-code-audit" in scores and scores["05-code-audit"] >= 4.0:
        audit_high = _match_terms(title_str + "\n" + tags_str, ("代码审计", "源码审计", "codeql", "污点分析", "ruoyi", "若依", "cms审计", "oa审计"))
        if audit_high and scores.get("01-web-security", 0.0) > 0:
            scores["05-code-audit"] = max(scores["05-code-audit"], scores["01-web-security"] + 1.5)
            arbitration_reasons.append("ruleB:code_audit_over_web")

    # Rule C: Red Team vs Blue Team vs Network/OS Internals
    if "07-blueteam-defense" in scores and "02-redteam-intranet" in scores:
        if scores["07-blueteam-defense"] > 0 and scores["02-redteam-intranet"] > 0:
            blue_high = _match_terms(all_high_zones, ("蓝队", "应急响应", "威胁狩猎", "threat hunting", "威胁情报", "溯源", "取证", "yara", "sigma", "hids", "siem", "检测与分析", "检测规则"))
            red_high = _match_terms(all_high_zones, ("红队", "后渗透", "metasploit", "cobalt strike", "免杀", "bypass", "doubleagent", "横向移动", "域渗透", "权限维持"))
            if blue_high and not red_high:
                scores["07-blueteam-defense"] += 3.0
                arbitration_reasons.append("ruleC:blue_over_red")
            elif red_high and not blue_high:
                scores["02-redteam-intranet"] += 3.0
                arbitration_reasons.append("ruleC:red_over_blue")

    if "13-network-system" in scores and scores["13-network-system"] > 0 and "02-redteam-intranet" in scores:
        net_sys_high = _match_terms(title_str + "\n" + tags_str, ("dllmain", "winapi", "windows编程", "dnssec", "dns", "tls", "hsts", "dane", "bgp", "dn42", "tinc", "iptables", "pe格式", "elf格式"))
        red_explicit = _match_terms(title_str + "\n" + tags_str, ("免杀", "bypass av", "bypass edr", "cobalt strike", "c2", "内网渗透", "域渗透", "doubleagent", "后渗透", "metasploit", "横向移动"))
        if net_sys_high and not red_explicit:
            scores["13-network-system"] = max(scores["13-network-system"], scores["02-redteam-intranet"] + 2.5)
            arbitration_reasons.append("ruleC:network_system_over_redteam")

    # Rule D: Crypto vs Hardware/RF vs Mobile
    if "12-cryptography" in scores and scores["12-cryptography"] >= 4.0 and scores.get("10-ctf-writeups", 0.0) == 0:
        arbitration_reasons.append("ruleD:crypto_theory")
    if "14-hardware-iot-ics" in scores and scores["14-hardware-iot-ics"] >= 4.0:
        hw_high = _match_terms(title_str + "\n" + tags_str, ("usrp", "sdr", "5g", "4g", "lte", "wpa2", "wpa3", "路由器", "固件", "工控", "车联网", "zigbee", "蓝牙"))
        mob_high = _match_terms(title_str + "\n" + tags_str, ("android", "ios", "apk", "frida", "xposed", "小程序"))
        if hw_high and not mob_high and scores.get("08-mobile-security", 0.0) > 0:
            scores["14-hardware-iot-ics"] = max(scores["14-hardware-iot-ics"], scores["08-mobile-security"] + 2.0)
            arbitration_reasons.append("ruleD:hardware_over_mobile")

    # Rule E: Non-Security Routing -> 80-dev-ops vs 81-essays-life
    dev_score = scores.get("80-dev-ops", 0.0)
    essay_score = scores.get("81-essays-life", 0.0)
    max_general = max(dev_score, essay_score)
    sec_cat_ids = [cid for cid in scores if cid not in ("80-dev-ops", "81-essays-life")]
    best_sec_cat_score = max((scores[cid] for cid in sec_cat_ids), default=0.0)
    strong_non_sec_title = bool(
        _match_terms(
            title_str,
            (
                "博客搭建",
                "图床",
                "picgo",
                "hexo",
                "hugo",
                "洛谷",
                "leetcode",
                "codeforces",
                "atcoder",
                "年终总结",
                "年度总结",
                "半年总结",
                "月度总结",
                "游记",
                "面经",
                "读书笔记",
                "智能家居",
                "换源",
                "k8s安装",
                "k8s基础",
            ),
        )
    )

    if max_general > 0 and (
        (sec_score < 2.0 and best_sec_cat_score < 8.0)
        or (non_sec_score >= sec_score * 1.2 and best_sec_cat_score <= max_general + 2.0)
        or (
            essay_score >= 6.0
            and _match_terms(title_str, ("年终总结", "年度总结", "半年总结", "游记", "面经", "读书笔记"))
        )
    ):
        # Non-security dominates; ensure general category leads
        if dev_score >= essay_score and dev_score >= _DEFAULT_MIN_SCORE:
            scores["80-dev-ops"] = max(dev_score, best_sec_cat_score + 2.0)
            arbitration_reasons.append("ruleE:non_security_dev_ops")
        elif essay_score > dev_score and essay_score >= _DEFAULT_MIN_SCORE:
            scores["81-essays-life"] = max(essay_score, best_sec_cat_score + 2.0)
            arbitration_reasons.append("ruleE:non_security_essays_life")
    elif sec_score >= 3.0 and non_sec_score < sec_score and not strong_non_sec_title and best_sec_cat_score >= 2.5:
        # Security context clearly dominates; prevent generic dev/essay leakage
        if "80-dev-ops" in scores and scores["80-dev-ops"] > 0:
            scores["80-dev-ops"] = round(scores["80-dev-ops"] * 0.25, 4)
        if "81-essays-life" in scores and scores["81-essays-life"] > 0:
            scores["81-essays-life"] = round(scores["81-essays-life"] * 0.25, 4)
        arbitration_reasons.append("ruleE:security_suppressed_general")

    # Rule F: Rank top candidates and apply confidence / margin thresholds
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    top1_id, top1_score = ranked[0] if ranked else ("99-uncategorized", 0.0)
    top2_id, top2_score = ranked[1] if len(ranked) > 1 else ("99-uncategorized", 0.0)
    margin = round(top1_score - top2_score, 4)

    chosen = top1_id
    needs_review = False

    if top1_score < _DEFAULT_MIN_SCORE:
        chosen = "99-uncategorized"
        needs_review = True
        review_reasons.append(f"low_confidence:{top1_score:.2f}<{_DEFAULT_MIN_SCORE}")
    elif margin < _DEFAULT_MIN_MARGIN and not arbitration_reasons:
        chosen = "99-uncategorized"
        needs_review = True
        review_reasons.append(f"low_margin:{margin:.2f}<{_DEFAULT_MIN_MARGIN}({top1_id}/{top2_id})")
    else:
        if top1_score < 5.0:
            needs_review = True
            review_reasons.append(f"borderline_confidence:{top1_score:.2f}")
        if margin < 2.0:
            needs_review = True
            review_reasons.append(f"borderline_margin:{margin:.2f}({top1_id}/{top2_id})")

    return ClassificationResult(
        category=chosen,
        confidence=top1_score,
        margin=margin,
        scores=scores,
        matched_features={k: v for k, v in matched_features.items() if v},
        security_score=round(sec_score, 4),
        non_security_score=round(non_sec_score, 4),
        arbitration_reason=";".join(arbitration_reasons),
        needs_review=needs_review,
        review_reasons=review_reasons,
    )


def guess_category(
    title: str,
    tags: list[str],
    summary: str,
    categories: list[dict[str, Any]] | None = None,
    *,
    body: str = "",
    author: str = "",
    boilerplate_tags: set[str] | None = None,
) -> str:
    """Heuristically match an article to a category based on multi-feature scoring & arbitration."""
    result = classify_article(
        title=title,
        tags=tags,
        summary=summary,
        body=body,
        categories=categories,
        author=author,
        boilerplate_tags=boilerplate_tags,
    )
    return result.category


def iter_articles(articles_dir: Path = ARTICLES_DIR) -> list[ArticleRecord]:
    """Scan all archived Page Bundles under articles/<category>/<slug>/index.md."""
    records: list[ArticleRecord] = []
    if not articles_dir.exists():
        return records
    for index_path in sorted(articles_dir.glob("*/*/index.md")):
        article_dir = index_path.parent
        category_dir = article_dir.parent.name
        try:
            text = index_path.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"[WARN] 跳过无法读取的文章文件 {index_path}: {exc}", file=sys.stderr)
            continue
        meta, body = parse_frontmatter(text)
        records.append(
            ArticleRecord(
                article_dir=article_dir,
                index_path=index_path,
                category_dir=category_dir,
                meta=meta,
                body=body,
            )
        )
    return records


_IGNORED_SIZE_DIRS = {
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    "tmp",
    "temp",
    "saved_pages",
    "htmlcov",
    ".vscode",
    ".idea",
}

_IGNORED_SIZE_FILES = {
    "urls.txt",
    ".coverage",
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
}


def _is_ignored_scratch_file(name: str) -> bool:
    low = name.lower()
    if name in _IGNORED_SIZE_FILES or low in {".ds_store", "thumbs.db", "desktop.ini", "urls.txt", ".coverage"}:
        return True
    if low == ".env" or low.startswith(".env."):
        return True
    if low.endswith((".token", ".tmp", ".pyc", ".pyo")):
        return True
    return False


def _dir_size_bytes(directory: Path) -> int:
    total = 0
    if not directory.exists():
        return 0
    for root, _, files in os.walk(directory, followlinks=False):
        for fname in files:
            fpath = Path(root) / fname
            try:
                if not fpath.is_symlink():
                    total += fpath.stat().st_size
            except OSError:
                continue
    return total


def _get_uncommitted_articles_bytes(repo_root: Path) -> int:
    git_dir = repo_root / ".git"
    if not git_dir.exists():
        return 0
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_root), "status", "--porcelain", "-z", "-uall", "--", "articles"],
            capture_output=True,
            timeout=15,
            check=False,
        )
        if proc.returncode != 0:
            return 0
        raw = proc.stdout.decode("utf-8", errors="replace")
    except Exception:
        return 0

    total = 0
    tokens = raw.split("\0")
    i = 0
    seen: set[str] = set()
    while i < len(tokens):
        entry = tokens[i]
        i += 1
        if len(entry) < 4:
            continue
        status = entry[:2]
        rel_path = entry[3:]
        # Renamed/copied entries have an extra NUL-separated source path
        if status[0] in ("R", "C") or status[1] in ("R", "C"):
            if i < len(tokens):
                i += 1
        if "D" in status:
            continue
        if rel_path in seen:
            continue
        seen.add(rel_path)
        target = repo_root / rel_path
        try:
            if target.is_file() and not target.is_symlink():
                total += target.stat().st_size
            elif target.is_dir() and not target.is_symlink():
                total += _dir_size_bytes(target)
        except OSError:
            continue
    return total


def get_repo_size_bytes(repo_root: Path = REPO_ROOT) -> dict[str, int]:
    """Measure repository size in decimal bytes, excluding .venv and gitignored scratch."""
    git_bytes = _dir_size_bytes(repo_root / ".git")
    working_tree_bytes = 0

    if repo_root.exists():
        for root, dirs, files in os.walk(repo_root, followlinks=False):
            dirs[:] = [
                d for d in dirs
                if d != ".git" and d not in _IGNORED_SIZE_DIRS and not Path(root, d).is_symlink()
            ]
            for fname in files:
                if _is_ignored_scratch_file(fname):
                    continue
                fpath = Path(root) / fname
                try:
                    if not fpath.is_symlink():
                        working_tree_bytes += fpath.stat().st_size
                except OSError:
                    continue

    uncommitted_articles_bytes = _get_uncommitted_articles_bytes(repo_root)
    total_bytes = git_bytes + working_tree_bytes
    projected_post_commit_bytes = total_bytes + uncommitted_articles_bytes
    projected_git_bytes = (
        git_bytes + uncommitted_articles_bytes
        if (repo_root / ".git").exists()
        else working_tree_bytes
    )
    return {
        "git_bytes": git_bytes,
        "working_tree_bytes": working_tree_bytes,
        "uncommitted_articles_bytes": uncommitted_articles_bytes,
        "total_bytes": total_bytes,
        "projected_post_commit_bytes": projected_post_commit_bytes,
        "projected_git_bytes": projected_git_bytes,
    }


_ASCII_BOUNDARY_L = r"(?<![A-Za-z0-9_])"
_ASCII_BOUNDARY_R = r"(?![A-Za-z0-9_])"

_PUSH_PROTECTION_REDACTION_RULES: list[tuple[re.Pattern[str], str]] = [
    (re.compile(rf"{_ASCII_BOUNDARY_L}AKID[A-Za-z0-9_-]{{24,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_TENCENT_SECRET_ID]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}LTAI[A-Za-z0-9]{{12,24}}{_ASCII_BOUNDARY_R}"), "[REDACTED_ALIBABA_ACCESS_KEY]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}(?:AKIA|ASIA)(?!IOSFODNN7EXAMPLE)[0-9A-Z]{{16}}{_ASCII_BOUNDARY_R}"), "[REDACTED_AWS_ACCESS_KEY]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}(?:gh[pousr]_[A-Za-z0-9]{{36}}|github_pat_[A-Za-z0-9_]{{22,255}}){_ASCII_BOUNDARY_R}"), "[REDACTED_GITHUB_TOKEN]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}AIza[0-9A-Za-z\-_]{{35}}{_ASCII_BOUNDARY_R}"), "[REDACTED_GOOGLE_API_KEY]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}xox[baprs]-[0-9A-Za-z\-]{{10,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_SLACK_TOKEN]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}sk-(?:proj-|svcacct-)[A-Za-z0-9_-]{{20,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_OPENAI_API_KEY]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}sk-ant-[A-Za-z0-9_-]{{20,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_ANTHROPIC_API_KEY]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}(?:sk|rk)_live_[0-9a-zA-Z]{{24,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_STRIPE_KEY]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}pypi-[A-Za-z0-9_-]{{50,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_PYPI_TOKEN]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}hf_[A-Za-z0-9]{{30,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_HF_TOKEN]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}npm_[A-Za-z0-9]{{36}}{_ASCII_BOUNDARY_R}"), "[REDACTED_NPM_TOKEN]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}glpat-[0-9a-zA-Z\-_]{{20,}}{_ASCII_BOUNDARY_R}"), "[REDACTED_GITLAB_TOKEN]"),
    (re.compile(rf"{_ASCII_BOUNDARY_L}SG\.[A-Za-z0-9_-]{{22}}\.[A-Za-z0-9_-]{{43}}{_ASCII_BOUNDARY_R}"), "[REDACTED_SENDGRID_KEY]"),
    (
        re.compile(r"https://oapi\.dingtalk\.com/robot/send\?access_token=[0-9a-f]{64}"),
        "https://oapi.dingtalk.com/robot/send?access_token=[REDACTED_DINGTALK_TOKEN]",
    ),
    (
        re.compile(r"https://open\.feishu\.cn/open-apis/bot/v2/hook/[0-9a-f-]{36}"),
        "https://open.feishu.cn/open-apis/bot/v2/hook/[REDACTED_FEISHU_WEBHOOK]",
    ),
    (
        re.compile(r"https://qyapi\.weixin\.qq\.com/cgi-bin/webhook/send\?key=[0-9a-f-]{36}"),
        "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=[REDACTED_WECOM_WEBHOOK]",
    ),
]


def redact_push_protection_secrets(text: str) -> str:
    """Mask high-confidence cloud/API secret tokens so public pushes pass GitHub Push Protection."""
    out = text
    for pattern, replacement in _PUSH_PROTECTION_REDACTION_RULES:
        out = pattern.sub(replacement, out)
    return out


_CREDENTIAL_URL_RE = re.compile(r"https?://[^/\s:@]+:[^/\s@]+@|https?://[^/\s@]*(?:token|auth|pat)[^/\s@]*@", re.IGNORECASE)
_TOKEN_SECRET_RE = re.compile(
    rf"{_ASCII_BOUNDARY_L}(?:ghp_[A-Za-z0-9_]{{10,}}|github_pat_[A-Za-z0-9_]{{10,}}|gho_[A-Za-z0-9_]{{10,}}|ghu_[A-Za-z0-9_]{{10,}}|ghs_[A-Za-z0-9_]{{10,}}){_ASCII_BOUNDARY_R}"
)


def _rule_name_from_replacement(replacement: str) -> str:
    m = re.search(r"\[REDACTED_([A-Z0-9_]+)\]", replacement)
    return m.group(1) if m else "PUSH_PROTECTION_SECRET"


def _mask_secret_snippet(secret: str) -> str:
    if len(secret) > 16:
        return f"{secret[:8]}...{secret[-4:]}"
    if len(secret) > 8:
        return f"{secret[:6]}..."
    return "***"


def scan_push_protection_secrets(text: str) -> list[str]:
    """Scan text for Push Protection secrets and GitHub tokens, ignoring [REDACTED_*] placeholders."""
    if not text:
        return []
    findings: list[str] = []
    matched_spans: list[tuple[int, int]] = []

    for pattern, replacement in _PUSH_PROTECTION_REDACTION_RULES:
        rule_name = _rule_name_from_replacement(replacement)
        for match in pattern.finditer(text):
            val = match.group(0)
            if "[REDACTED_" in val:
                continue
            matched_spans.append((match.start(), match.end()))
            findings.append(f"{rule_name}: {_mask_secret_snippet(val)}")

    for match in _TOKEN_SECRET_RE.finditer(text):
        val = match.group(0)
        if "[REDACTED_" in val:
            continue
        start, end = match.start(), match.end()
        if any(s <= start and end <= e for s, e in matched_spans):
            continue
        findings.append(f"GITHUB_TOKEN: {_mask_secret_snippet(val)}")

    return findings


def check_credential_hygiene(repo_root: Path = REPO_ROOT) -> list[str]:
    """Verify .git/config and git-tracked files contain no embedded credentials or secret files."""
    git_dir = repo_root / ".git"
    if not git_dir.exists():
        return []

    issues: list[str] = []
    git_config = git_dir / "config"
    if git_config.is_file():
        cfg_text = git_config.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(cfg_text.splitlines(), start=1):
            stripped = line.strip()
            if _CREDENTIAL_URL_RE.search(stripped):
                issues.append(f".git/config:{line_no}: 发现内嵌凭据或 Token 的远程 URL")
            elif _TOKEN_SECRET_RE.search(stripped):
                issues.append(f".git/config:{line_no}: 发现疑似 GitHub Token")

    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_root), "ls-files", "-z"],
            capture_output=True,
            timeout=15,
            check=False,
        )
        if proc.returncode == 0:
            tracked = proc.stdout.decode("utf-8", errors="replace").split("\0")
            for rel_path in tracked:
                if not rel_path:
                    continue
                name = Path(rel_path).name.lower()
                if (
                    name == ".env"
                    or (name.startswith(".env.") and not name.endswith((".example", ".sample", ".template")))
                    or name.endswith(".token")
                    or name in {"credentials.json", "secrets.json", "id_rsa", "id_ed25519"}
                ):
                    issues.append(f"{rel_path}: 敏感凭据/环境文件不应被 Git 跟踪")
    except Exception:
        pass

    return issues
