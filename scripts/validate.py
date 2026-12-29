"""Validate archived articles' Frontmatter, compliance, Windows path safety, hygiene, and images."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.common import (
    WINDOWS_RESERVED_NAMES,
    check_credential_hygiene,
    find_blog_profile,
    get_repo_size_bytes,
    is_blocked_domain,
    iter_articles,
    load_blocklist,
    load_blogs,
    load_categories,
    normalize_url,
    scan_push_protection_secrets,
)

REQUIRED_FIELDS = ("title", "author", "source_url", "published_at", "archived_at", "category")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOCAL_IMG_RE = re.compile(r"!\[[^\]]*\]\((\./images/[^)\s]+)")
WINDOWS_INVALID_CHARS_RE = re.compile(r'[<>:"/\\|?*]')
REPO_WARN_BYTES = 3_600_000_000
REPO_ERROR_BYTES = 4_000_000_000
FILE_ERROR_BYTES = 50_000_000


def _check_windows_path_safety(path: Path, repo_root: Path, errors: list[str]) -> None:
    rel_obj = path.relative_to(repo_root)
    rel_posix = rel_obj.as_posix()
    if len(rel_posix) > 180:
        errors.append(f"{rel_posix}: 相对路径长度 ({len(rel_posix)}) 超过 180 字符限制")
    for part in rel_obj.parts:
        if WINDOWS_INVALID_CHARS_RE.search(part):
            errors.append(f"{rel_posix}: 路径组件包含 Windows 非法字符 ({part!r})")
        stem = part.split(".", 1)[0].lower()
        if stem in WINDOWS_RESERVED_NAMES:
            errors.append(f"{rel_posix}: 路径组件命中 Windows 保留名称 ({part!r})")
        if part.endswith((".", " ")):
            errors.append(f"{rel_posix}: 路径组件以点号或空格结尾 ({part!r})")


def _check_file_size_limits(repo_root: Path, errors: list[str]) -> None:
    """Enforce strictly < 50,000,000 bytes on every file in articles/, indexes/, config/, scripts/, README.md."""
    targets: list[Path] = []
    for sub in ("articles", "indexes", "config", "scripts"):
        d = repo_root / sub
        if d.is_dir():
            for p in sorted(d.rglob("*")):
                if p.is_file() and not p.is_symlink():
                    targets.append(p)
    readme = repo_root / "README.md"
    if readme.is_file() and not readme.is_symlink():
        targets.append(readme)

    for path in targets:
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if size >= FILE_ERROR_BYTES:
            rel = path.relative_to(repo_root).as_posix()
            errors.append(
                f"{rel}: 单文件体积 ({size:,} bytes) 达到或超过 {FILE_ERROR_BYTES:,} bytes (50 MB) 上限"
            )


def _check_blogs_yml_indentation(repo_root: Path, errors: list[str]) -> None:
    """Verify config/blogs.yml uses strict 2-space sequence indentation under blogs:."""
    blogs_yml = repo_root / "config" / "blogs.yml"
    if not blogs_yml.is_file():
        return
    rel = blogs_yml.relative_to(repo_root).as_posix()
    try:
        raw_text = blogs_yml.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(f"{rel}: 无法读取 ({exc})")
        return

    try:
        parsed = yaml.safe_load(raw_text)
    except yaml.YAMLError as exc:
        errors.append(f"{rel}: YAML 解析失败 ({exc})")
        return

    if not isinstance(parsed, dict) or not isinstance(parsed.get("blogs"), list):
        errors.append(f"{rel}: 必须包含顶层 'blogs' 列表")
        return

    in_blogs = False
    expect_nested_seq = False
    block_scalar_indent: int | None = None

    for lineno, line in enumerate(raw_text.splitlines(), start=1):
        if not line.strip():
            continue
        if "\t" in line[: len(line) - len(line.lstrip())]:
            errors.append(f"{rel}:{lineno}: 缩进不允许包含 Tab 制表符")
            continue

        indent = len(line) - len(line.lstrip(" "))
        stripped = line.lstrip(" ")
        if stripped.startswith("#"):
            continue

        if block_scalar_indent is not None:
            if indent > block_scalar_indent:
                continue
            block_scalar_indent = None

        if indent == 0:
            if re.match(r"^blogs:\s*(?:\[\])?\s*(?:#.*)?$", stripped):
                in_blogs = True
                expect_nested_seq = False
                continue
            if not (stripped == "-" or stripped.startswith("- ")):
                in_blogs = False
                expect_nested_seq = False
                continue

        if not in_blogs:
            continue

        if stripped == "-" or stripped.startswith("- "):
            if indent == 2:
                expect_nested_seq = False
            elif indent == 6 and expect_nested_seq:
                pass
            else:
                errors.append(
                    f"{rel}:{lineno}: YAML 序列缩进不符合 2 空格规范（期望顶层 2 空格 '  - ' 或嵌套 6 空格 '      - '，实际 {indent} 空格）"
                )
            continue

        if indent == 4:
            if re.match(r"^[A-Za-z0-9_.-]+:\s*(?:\||>)[+-]?\s*(?:#.*)?$", stripped):
                expect_nested_seq = False
                block_scalar_indent = indent
            elif re.match(r"^[A-Za-z0-9_.-]+:\s*(?:#.*)?$", stripped):
                expect_nested_seq = True
            else:
                expect_nested_seq = False


def _scan_scoped_text_secrets(repo_root: Path, errors: list[str]) -> None:
    """Scan articles/*.md, indexes/*.md, config/*.yml, and README.md for Push Protection secrets."""
    scan_targets: list[Path] = []
    articles_dir = repo_root / "articles"
    if articles_dir.is_dir():
        scan_targets.extend(sorted(articles_dir.rglob("*.md")))
    indexes_dir = repo_root / "indexes"
    if indexes_dir.is_dir():
        scan_targets.extend(sorted(indexes_dir.rglob("*.md")))
    config_dir = repo_root / "config"
    if config_dir.is_dir():
        scan_targets.extend(sorted(config_dir.rglob("*.yml")))
    readme = repo_root / "README.md"
    if readme.is_file():
        scan_targets.append(readme)

    for path in scan_targets:
        if not path.is_file() or path.is_symlink():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        findings = scan_push_protection_secrets(text)
        if findings:
            rel = path.relative_to(repo_root).as_posix()
            preview = ", ".join(findings[:3])
            suffix = f" 等 {len(findings)} 处" if len(findings) > 3 else ""
            errors.append(f"{rel}: 检测到未脱敏敏感凭据/Push Protection 密钥 ({preview}{suffix})")


def validate_repo(repo_root: Path = REPO_ROOT, check_size: bool = False) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) across all archived articles."""
    errors: list[str] = []
    warnings: list[str] = []

    config_dir = repo_root / "config"
    categories = load_categories(config_dir)
    valid_cat_ids = {str(c["id"]) for c in categories}
    blocklist = load_blocklist(config_dir)
    blogs = load_blogs(config_dir)
    records = iter_articles(repo_root / "articles")

    seen_urls: dict[str, Path] = {}

    for rec in records:
        rel = rec.index_path.relative_to(repo_root).as_posix()
        meta = rec.meta

        # Check 8: Windows path safety on index.md and images/*
        _check_windows_path_safety(rec.index_path, repo_root, errors)
        images_dir = rec.article_dir / "images"
        if images_dir.exists():
            for img_entry in sorted(images_dir.iterdir()):
                if img_entry.is_file():
                    _check_windows_path_safety(img_entry, repo_root, errors)

        if not meta:
            errors.append(f"{rel}: 缺少有效的 YAML Frontmatter")
            continue

        # 1. Required fields
        for field in REQUIRED_FIELDS:
            val = meta.get(field)
            if val is None or not str(val).strip():
                errors.append(f"{rel}: 缺少必填字段 '{field}'")

        # 2. Date format checks
        for date_field in ("published_at", "archived_at"):
            val = str(meta.get(date_field) or "").strip()
            if val and not DATE_RE.match(val):
                errors.append(f"{rel}: 字段 '{date_field}' 日期格式无效 ({val!r})，应为 YYYY-MM-DD")

        # 3. Category consistency
        cat = str(meta.get("category") or "").strip()
        if cat and cat not in valid_cat_ids:
            errors.append(f"{rel}: 未知分类 '{cat}'")
        if cat and cat != rec.category_dir:
            errors.append(f"{rel}: Frontmatter 分类 '{cat}' 与所在物理目录 '{rec.category_dir}' 不一致")

        # 4. Tags type check & optional category_locked bool check
        tags = meta.get("tags")
        if tags is not None and not isinstance(tags, list):
            errors.append(f"{rel}: 字段 'tags' 必须为列表")
        if "category_locked" in meta and not isinstance(meta["category_locked"], bool):
            errors.append(f"{rel}: 字段 'category_locked' 必须为布尔值 (true/false)")

        # 5. Deduplication on source_url + 7. Compliance checks
        src = str(meta.get("source_url") or "").strip()
        if src:
            norm = normalize_url(src)
            if norm in seen_urls:
                prev = seen_urls[norm].relative_to(repo_root).as_posix()
                errors.append(f"{rel}: 重复的 source_url ({norm})，已存在于 {prev}")
            else:
                seen_urls[norm] = rec.index_path

            blocked, rule = is_blocked_domain(src, blocklist)
            if blocked:
                errors.append(f"{rel}: 来源域名命中黑名单规则 ({rule})，违反收录合规要求")

            blog_profile = find_blog_profile(src, blogs)
            if blog_profile and blog_profile.get("allow_archive") is False:
                errors.append(
                    f"{rel}: 所属博客 ({blog_profile.get('domain')}) 在 config/blogs.yml 中标记为 allow_archive: false"
                )

        # 6. Local image integrity checks
        referenced_files: set[Path] = set()
        for match in LOCAL_IMG_RE.finditer(rec.body):
            img_rel = unquote(match.group(1))
            img_path = (rec.article_dir / img_rel).resolve()
            referenced_files.add(img_path)
            if not img_path.exists():
                errors.append(f"{rel}: 引用的本地图片不存在 ({img_rel})")
            elif img_path.stat().st_size == 0:
                errors.append(f"{rel}: 引用的本地图片为空文件 ({img_rel})")

        if images_dir.exists():
            for existing_img in images_dir.iterdir():
                if existing_img.is_file() and existing_img.resolve() not in referenced_files:
                    warnings.append(
                        f"{rel}: 发现未被正文引用的孤立图片 ({existing_img.relative_to(rec.article_dir).as_posix()})"
                    )

    # Check 9: Credential hygiene, scoped secret scan, blogs.yml 2-space indent, < 50 MB file cap, & optional repo size gate
    errors.extend(check_credential_hygiene(repo_root))
    _check_file_size_limits(repo_root, errors)
    _check_blogs_yml_indentation(repo_root, errors)
    _scan_scoped_text_secrets(repo_root, errors)

    if check_size:
        size_info = get_repo_size_bytes(repo_root)
        git_bytes = size_info.get("git_bytes", 0)
        measured_bytes = git_bytes if git_bytes > 0 else size_info.get("working_tree_bytes", size_info["total_bytes"])
        if measured_bytes >= REPO_ERROR_BYTES:
            errors.append(
                f"仓库 .git 实际大小 ({measured_bytes:,} bytes) 已达到或超过 {REPO_ERROR_BYTES:,} bytes (4 GB) 上限"
            )
        elif measured_bytes >= REPO_WARN_BYTES:
            warnings.append(
                f"仓库 .git 实际大小 ({measured_bytes:,} bytes) 已超过 {REPO_WARN_BYTES:,} bytes (3.6 GB) 预警线"
            )

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="校验归档文章元数据、合规性、路径安全与本地图片完整性")
    parser.add_argument("--strict", action="store_true", help="将警告也视为错误")
    parser.add_argument("--check-size", action="store_true", help="检查仓库总大小是否接近 1 GB 上限")
    args = parser.parse_args(argv)

    errors, warnings = validate_repo(REPO_ROOT, check_size=args.check_size)
    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[ERROR] {e}", file=sys.stderr)

    if errors or (args.strict and warnings):
        print(f"[FAIL] 校验未通过：{len(errors)} 个错误，{len(warnings)} 个警告。", file=sys.stderr)
        return 1

    count = len(iter_articles(REPO_ROOT / "articles"))
    print(f"[OK] 校验通过：共检查 {count} 篇归档文章，0 个错误，{len(warnings)} 个警告。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
