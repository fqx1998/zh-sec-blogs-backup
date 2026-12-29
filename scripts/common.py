"""Shared utilities for zh-sec-blogs-backup scripts."""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from dataclasses import dataclass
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


def guess_category(
    title: str,
    tags: list[str],
    summary: str,
    categories: list[dict[str, Any]] | None = None,
) -> str:
    """Heuristically match an article to a category based on configured keywords."""
    cats = categories if categories is not None else load_categories()
    haystack = " ".join([title or "", " ".join(tags or []), summary or ""]).lower()
    best_id = "99-uncategorized"
    best_score = 0
    for cat in cats:
        cat_id = str(cat.get("id", ""))
        if not cat_id or cat_id == "99-uncategorized":
            continue
        score = 0
        for kw in cat.get("keywords", []):
            kw_low = str(kw).lower().strip()
            if not kw_low:
                continue
            if kw_low in (title or "").lower():
                score += 3
            elif any(kw_low in t.lower() for t in (tags or [])):
                score += 2
            elif kw_low in haystack:
                score += 1
        if score > best_score:
            best_score = score
            best_id = cat_id
    return best_id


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
