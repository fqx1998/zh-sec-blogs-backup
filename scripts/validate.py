"""Validate archived articles' Frontmatter, category consistency, deduplication, and local images."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.common import (
    iter_articles,
    load_categories,
    normalize_url,
)

REQUIRED_FIELDS = ("title", "author", "source_url", "published_at", "archived_at", "category")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOCAL_IMG_RE = re.compile(r"!\[[^\]]*\]\((\./images/[^)\s]+)")


def validate_repo(repo_root: Path = REPO_ROOT) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) across all archived articles."""
    errors: list[str] = []
    warnings: list[str] = []

    categories = load_categories(repo_root / "config")
    valid_cat_ids = {str(c["id"]) for c in categories}
    records = iter_articles(repo_root / "articles")

    seen_urls: dict[str, Path] = {}

    for rec in records:
        rel = rec.index_path.relative_to(repo_root).as_posix()
        meta = rec.meta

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

        # 4. Tags type check
        tags = meta.get("tags")
        if tags is not None and not isinstance(tags, list):
            errors.append(f"{rel}: 字段 'tags' 必须为列表")

        # 5. Deduplication on source_url
        src = str(meta.get("source_url") or "").strip()
        if src:
            norm = normalize_url(src)
            if norm in seen_urls:
                prev = seen_urls[norm].relative_to(repo_root).as_posix()
                errors.append(f"{rel}: 重复的 source_url ({norm})，已存在于 {prev}")
            else:
                seen_urls[norm] = rec.index_path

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

        images_dir = rec.article_dir / "images"
        if images_dir.exists():
            for existing_img in images_dir.iterdir():
                if existing_img.is_file() and existing_img.resolve() not in referenced_files:
                    warnings.append(
                        f"{rel}: 发现未被正文引用的孤立图片 ({existing_img.relative_to(rec.article_dir).as_posix()})"
                    )

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="校验归档文章元数据、去重与本地图片完整性")
    parser.add_argument("--strict", action="store_true", help="将警告也视为错误")
    args = parser.parse_args(argv)

    errors, warnings = validate_repo(REPO_ROOT)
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
