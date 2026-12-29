"""Generate README.md auto-sections and multi-dimensional Markdown indexes."""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.common import (
    ArticleRecord,
    encode_md_path,
    iter_articles,
    load_categories,
)


def _escape_md_cell(text: str) -> str:
    return (text or "").replace("|", r"\|").replace("\n", " ").strip()


def _replace_marker_block(content: str, marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"(<!--\s*{re.escape(marker)}:START\s*-->).*?(<!--\s*{re.escape(marker)}:END\s*-->)",
        re.S,
    )
    new_block = f"\\1\n{replacement.strip()}\n\\2"
    updated, count = pattern.subn(new_block, content, count=1)
    if count == 0:
        raise ValueError(f"Marker block <!-- {marker}:START/END --> not found in README.md")
    return updated


def _sort_key_newest(rec: ArticleRecord) -> tuple[str, str, str]:
    pub = str(rec.meta.get("published_at") or "0000-00-00")
    arch = str(rec.meta.get("archived_at") or "0000-00-00")
    title = str(rec.meta.get("title") or "")
    return (pub, arch, title)


def _render_stats(records: list[ArticleRecord], update_date: str) -> str:
    authors = {str(r.meta.get("author") or "").strip() for r in records if r.meta.get("author")}
    tags = {
        str(t).strip().lstrip("#").lower()
        for r in records
        for t in (r.meta.get("tags") or [])
        if str(t).strip().lstrip("#")
    }
    return (
        f"- **已归档文章**：{len(records)} 篇\n"
        f"- **已收录独立博主**：{len(authors)} 位\n"
        f"- **覆盖技术标签**：{len(tags)} 个\n"
        f"- **索引更新时间**：{update_date}"
    )


def _category_group(cat: dict[str, Any]) -> str:
    group = str(cat.get("group") or "").strip().lower()
    if group in {"security", "general", "fallback"}:
        return group
    cat_id = str(cat.get("id") or "")
    if cat_id.startswith(("80-", "81-")):
        return "general"
    if cat_id == "99-uncategorized":
        return "fallback"
    return "security"


def _render_categories_table(
    categories: list[dict[str, Any]],
    by_cat: dict[str, list[ArticleRecord]],
) -> str:
    sec_cats = [c for c in categories if _category_group(c) == "security"]
    other_cats = [c for c in categories if _category_group(c) in ("general", "fallback")]

    sections: list[str] = []
    if sec_cats:
        sec_lines = [
            "### 网络安全技术 (01–14)",
            "",
            "| 分类目录 | 安全领域 | 收录篇数 | 覆盖范围 |",
            "| :--- | :--- | :---: | :--- |",
        ]
        for cat in sec_cats:
            cat_id = str(cat["id"])
            name = _escape_md_cell(str(cat.get("name", cat_id)))
            desc = _escape_md_cell(str(cat.get("description", "")))
            count = len(by_cat.get(cat_id, []))
            sec_lines.append(f"| [`{cat_id}`](articles/{cat_id}/) | {name} | {count} | {desc} |")
        sections.append("\n".join(sec_lines))

    if other_cats:
        other_lines = [
            "### 通用开发、随笔与兜底 (80–81, 99)",
            "",
            "| 分类目录 | 分类名称 | 收录篇数 | 覆盖范围 |",
            "| :--- | :--- | :---: | :--- |",
        ]
        for cat in other_cats:
            cat_id = str(cat["id"])
            name = _escape_md_cell(str(cat.get("name", cat_id)))
            desc = _escape_md_cell(str(cat.get("description", "")))
            count = len(by_cat.get(cat_id, []))
            other_lines.append(f"| [`{cat_id}`](articles/{cat_id}/) | {name} | {count} | {desc} |")
        sections.append("\n".join(other_lines))

    return "\n\n".join(sections)


def _render_recent_table(records: list[ArticleRecord], repo_root: Path, limit: int = 20) -> str:
    if not records:
        return "_暂无收录文章，欢迎通过命令行或提交 GitHub Issue 收录第一篇个人安全博客文章。_"
    ordered = sorted(
        records,
        key=lambda r: (
            str(r.meta.get("archived_at") or "0000-00-00"),
            str(r.meta.get("published_at") or "0000-00-00"),
            str(r.meta.get("title") or ""),
        ),
        reverse=True,
    )[:limit]
    lines = [
        "| 发布日期 | 文章标题 | 博主 | 分类 | 原文 |",
        "| :---: | :--- | :--- | :--- | :---: |",
    ]
    for rec in ordered:
        pub = _escape_md_cell(str(rec.meta.get("published_at") or "-"))
        title = _escape_md_cell(str(rec.meta.get("title") or rec.article_dir.name))
        author = _escape_md_cell(str(rec.meta.get("author") or "-"))
        cat = _escape_md_cell(str(rec.meta.get("category") or rec.category_dir))
        rel_link = encode_md_path(rec.index_path, repo_root)
        src = str(rec.meta.get("source_url") or "")
        src_cell = f"[原链]({src})" if src else "-"
        lines.append(f"| {pub} | [{title}]({rel_link}) | {author} | `{cat}` | {src_cell} |")
    return "\n".join(lines)


def _render_by_category(
    categories: list[dict[str, Any]],
    by_cat: dict[str, list[ArticleRecord]],
    repo_root: Path,
) -> str:
    lines = [
        "# 按安全领域索引",
        "",
        "> 本文件由 `scripts/build_index.py` 自动生成，请勿手动编辑。",
        "",
        "## 快速跳转",
        "",
    ]
    for cat in categories:
        cat_id = str(cat["id"])
        name = str(cat.get("name", cat_id))
        cnt = len(by_cat.get(cat_id, []))
        lines.append(f"- [`{cat_id}` — {name}](#{cat_id})（{cnt} 篇）")
    lines.append("")

    for cat in categories:
        cat_id = str(cat["id"])
        name = str(cat.get("name", cat_id))
        desc = str(cat.get("description", ""))
        items = sorted(by_cat.get(cat_id, []), key=_sort_key_newest, reverse=True)
        lines.append(f'<a id="{cat_id}"></a>')
        lines.append(f"## {name} (`{cat_id}`)")
        lines.append("")
        if desc:
            lines.append(f"_{desc}_")
            lines.append("")
        if not items:
            lines.append("- _暂无收录_")
            lines.append("")
            continue
        for rec in items:
            pub = str(rec.meta.get("published_at") or "-")
            title = _escape_md_cell(str(rec.meta.get("title") or rec.article_dir.name))
            author = _escape_md_cell(str(rec.meta.get("author") or "-"))
            rel_link = "../" + encode_md_path(rec.index_path, repo_root)
            tags = rec.meta.get("tags") or []
            tag_str = " " + " ".join(f"`#{t}`" for t in tags[:5]) if tags else ""
            lines.append(f"- `{pub}` [{title}]({rel_link}) — **{author}**{tag_str}")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def _render_by_author(records: list[ArticleRecord], repo_root: Path) -> str:
    by_author: dict[str, list[ArticleRecord]] = defaultdict(list)
    for rec in records:
        author = str(rec.meta.get("author") or "未署名").strip()
        by_author[author].append(rec)

    lines = [
        "# 按独立安全博主索引",
        "",
        "> 本文件由 `scripts/build_index.py` 自动生成，请勿手动编辑。",
        "",
    ]
    if not by_author:
        lines.append("_暂无收录独立博主。_")
        return "\n".join(lines) + "\n"

    sorted_authors = sorted(by_author.items(), key=lambda kv: (-len(kv[1]), kv[0].lower()))
    lines.append(f"共收录 **{len(sorted_authors)}** 位独立安全博主、**{len(records)}** 篇原创技术文章。")
    lines.append("")

    for author, items in sorted_authors:
        items_sorted = sorted(items, key=_sort_key_newest, reverse=True)
        blog_name = str(items_sorted[0].meta.get("blog_name") or "").strip()
        blog_url = str(items_sorted[0].meta.get("blog_url") or "").strip()
        header = f"## {author}"
        if blog_name and blog_url:
            header += f" — [{blog_name}]({blog_url})"
        elif blog_name:
            header += f" — {blog_name}"
        lines.append(f"{header}（{len(items_sorted)} 篇）")
        lines.append("")
        for rec in items_sorted:
            pub = str(rec.meta.get("published_at") or "-")
            title = _escape_md_cell(str(rec.meta.get("title") or rec.article_dir.name))
            cat = str(rec.meta.get("category") or rec.category_dir)
            rel_link = "../" + encode_md_path(rec.index_path, repo_root)
            lines.append(f"- `{pub}` [{title}]({rel_link})（`{cat}`）")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def _render_by_tag(records: list[ArticleRecord], repo_root: Path) -> str:
    by_tag: dict[str, list[ArticleRecord]] = defaultdict(list)
    display_name: dict[str, str] = {}
    for rec in records:
        for t in rec.meta.get("tags") or []:
            cleaned = str(t).strip().lstrip("#")
            if not cleaned:
                continue
            key = cleaned.lower()
            display_name.setdefault(key, cleaned)
            by_tag[key].append(rec)

    lines = [
        "# 按技术标签索引",
        "",
        "> 本文件由 `scripts/build_index.py` 自动生成，请勿手动编辑。",
        "",
    ]
    if not by_tag:
        lines.append("_暂无技术标签。_")
        return "\n".join(lines) + "\n"

    sorted_tags = sorted(by_tag.items(), key=lambda kv: (-len(kv[1]), display_name[kv[0]].lower()))
    lines.append(f"共收录 **{len(sorted_tags)}** 个技术标签。")
    lines.append("")

    for key, items in sorted_tags:
        tag = display_name[key]
        items_sorted = sorted(items, key=_sort_key_newest, reverse=True)
        lines.append(f"## #{tag}（{len(items_sorted)} 篇）")
        lines.append("")
        for rec in items_sorted:
            pub = str(rec.meta.get("published_at") or "-")
            title = _escape_md_cell(str(rec.meta.get("title") or rec.article_dir.name))
            author = _escape_md_cell(str(rec.meta.get("author") or "-"))
            rel_link = "../" + encode_md_path(rec.index_path, repo_root)
            lines.append(f"- `{pub}` [{title}]({rel_link}) — **{author}**")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def _render_by_year(records: list[ArticleRecord], repo_root: Path) -> str:
    by_year: dict[str, list[ArticleRecord]] = defaultdict(list)
    for rec in records:
        pub = str(rec.meta.get("published_at") or "")
        year = pub[:4] if len(pub) >= 4 and pub[:4].isdigit() else "未知年份"
        by_year[year].append(rec)

    lines = [
        "# 按发表年份时间线",
        "",
        "> 本文件由 `scripts/build_index.py` 自动生成，请勿手动编辑。",
        "",
    ]
    if not by_year:
        lines.append("_暂无收录文章。_")
        return "\n".join(lines) + "\n"

    for year in sorted(by_year.keys(), reverse=True):
        items_sorted = sorted(by_year[year], key=_sort_key_newest, reverse=True)
        lines.append(f"## {year}（{len(items_sorted)} 篇）")
        lines.append("")
        for rec in items_sorted:
            pub = str(rec.meta.get("published_at") or "-")
            title = _escape_md_cell(str(rec.meta.get("title") or rec.article_dir.name))
            author = _escape_md_cell(str(rec.meta.get("author") or "-"))
            cat = str(rec.meta.get("category") or rec.category_dir)
            rel_link = "../" + encode_md_path(rec.index_path, repo_root)
            lines.append(f"- `{pub}` [{title}]({rel_link}) — **{author}**（`{cat}`）")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def build_all_indexes(repo_root: Path = REPO_ROOT, check_only: bool = False) -> list[Path]:
    """Generate README.md auto-blocks and indexes/*.md. Return list of changed file paths."""
    config_dir = repo_root / "config"
    articles_dir = repo_root / "articles"
    indexes_dir = repo_root / "indexes"
    readme_path = repo_root / "README.md"

    categories = load_categories(config_dir)
    records = iter_articles(articles_dir)

    by_cat: dict[str, list[ArticleRecord]] = defaultdict(list)
    for rec in records:
        cat_id = str(rec.meta.get("category") or rec.category_dir)
        by_cat[cat_id].append(rec)

    # Use latest archived_at if available for deterministic builds, else today
    latest_dates = [str(r.meta.get("archived_at") or "") for r in records if r.meta.get("archived_at")]
    update_date = max(latest_dates) if latest_dates else dt.date.today().isoformat()

    expected_files: dict[Path, str] = {
        indexes_dir / "by-category.md": _render_by_category(categories, by_cat, repo_root),
        indexes_dir / "by-author.md": _render_by_author(records, repo_root),
        indexes_dir / "by-tag.md": _render_by_tag(records, repo_root),
        indexes_dir / "by-year.md": _render_by_year(records, repo_root),
    }

    if readme_path.exists():
        readme_text = readme_path.read_text(encoding="utf-8")
        readme_text = _replace_marker_block(readme_text, "STATS", _render_stats(records, update_date))
        readme_text = _replace_marker_block(
            readme_text, "CATEGORIES", _render_categories_table(categories, by_cat)
        )
        readme_text = _replace_marker_block(
            readme_text, "RECENT", _render_recent_table(records, repo_root)
        )
        expected_files[readme_path] = readme_text

    changed: list[Path] = []
    for path, new_content in expected_files.items():
        old_content = path.read_text(encoding="utf-8") if path.exists() else None
        if old_content != new_content:
            changed.append(path)
            if not check_only:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(new_content, encoding="utf-8")

    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="自动生成 README.md 索引区与 indexes/*.md")
    parser.add_argument("--check", action="store_true", help="仅检查索引是否与当前文章同步，不写入文件")
    args = parser.parse_args(argv)

    changed = build_all_indexes(REPO_ROOT, check_only=args.check)
    if args.check:
        if changed:
            print("[FAIL] 以下索引文件已过期，请运行 `python scripts/build_index.py` 更新：", file=sys.stderr)
            for p in changed:
                print(f"  - {p.relative_to(REPO_ROOT).as_posix()}", file=sys.stderr)
            return 1
        print("[OK] 所有索引文件均为最新状态。")
        return 0

    print(f"[OK] 索引构建完成，共更新 {len(changed)} 个文件。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
