"""Parse a GitHub Issue Form body and archive the submitted personal blog article."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.build_index import build_all_indexes
from scripts.collect import CollectError, collect_one
from scripts.common import load_author_boilerplate_map
from scripts.validate import validate_repo


def parse_issue_form(body: str) -> dict[str, Any]:
    """Parse GitHub Issue Form markdown (`### Label\\n\\nValue`) into structured fields."""
    sections: dict[str, str] = {}
    current_heading = ""
    buf: list[str] = []

    for line in body.replace("\r\n", "\n").splitlines():
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            if current_heading:
                sections[current_heading] = "\n".join(buf).strip()
            current_heading = m.group(1).strip()
            buf = []
        else:
            buf.append(line)
    if current_heading:
        sections[current_heading] = "\n".join(buf).strip()

    def _clean_val(val: str) -> str:
        v = val.strip()
        return "" if v in ("_No response_", "无", "-") else v

    url_raw = ""
    category_raw = ""
    tags_raw = ""
    author_raw = ""
    blog_name_raw = ""
    options_raw = ""

    for heading, value in sections.items():
        val = _clean_val(value)
        if "原文链接" in heading or "URL" in heading.upper():
            url_raw = val
        elif "安全领域" in heading or "分类" in heading:
            category_raw = val
        elif "标签" in heading:
            tags_raw = val
        elif "博主" in heading or "作者" in heading:
            author_raw = val
        elif "博客名称" in heading:
            blog_name_raw = val
        elif "抓取选项" in heading or "选项" in heading:
            options_raw = val

    # Fallback: extract first http(s) URL from raw body if form headings were edited
    url = ""
    url_match = re.search(r"https?://[^\s<>)\"']+", url_raw or body)
    if url_match:
        url = url_match.group(0).rstrip(".,;)")

    category: str | None = None
    if category_raw and not category_raw.lower().startswith("auto"):
        cat_match = re.match(r"^([0-9]{2}-[a-z0-9-]+)", category_raw)
        if cat_match:
            category = cat_match.group(1)

    tags = [t.strip() for t in tags_raw.replace("，", ",").split(",") if t.strip()]
    force = bool(re.search(r"-\s*\[[xX]\]\s*.*--force", options_raw))
    no_compress = bool(re.search(r"-\s*\[[xX]\]\s*.*--no-compress", options_raw))

    return {
        "url": url,
        "category": category,
        "tags": tags,
        "author": author_raw or None,
        "blog_name": blog_name_raw or None,
        "force": force,
        "compress_webp": not no_compress,
    }


def _write_result(result_path: Path, payload: dict[str, Any]) -> None:
    result_path.parent.mkdir(parents=True, exist_ok=True)
    result_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> int:
    issue_body = os.environ.get("ISSUE_BODY", "")
    result_file = Path(os.environ.get("COLLECT_RESULT_FILE", "tmp/issue_collect_result.json"))

    parsed = parse_issue_form(issue_body)
    if not parsed["url"]:
        msg = "未能在 Issue 内容中解析到有效的 `http(s)://` 原文链接，请检查提交格式。"
        _write_result(result_file, {"ok": False, "error": msg})
        print(f"[ERROR] {msg}", file=sys.stderr)
        return 1

    try:
        author_boilerplate_cache = (
            load_author_boilerplate_map(REPO_ROOT / "articles")
            if parsed["category"] is None
            else {}
        )
        res = collect_one(
            parsed["url"],
            category=parsed["category"],
            tags=parsed["tags"],
            author_override=parsed["author"],
            blog_name_override=parsed["blog_name"],
            compress_webp=parsed["compress_webp"],
            force=parsed["force"],
            repo_root=REPO_ROOT,
            author_boilerplate_cache=author_boilerplate_cache,
        )
        errors, warnings = validate_repo(REPO_ROOT)
        if errors:
            raise CollectError("文章校验失败：\n" + "\n".join(f"- {e}" for e in errors))

        build_all_indexes(REPO_ROOT)

        payload = {
            "ok": True,
            "title": res["title"],
            "author": res["author"],
            "blog_name": res["blog_name"],
            "category": res["category"],
            "source_url": res["source_url"],
            "rel_path": res["rel_path"],
            "images_total": res["images_total"],
            "images_downloaded": res["images_downloaded"],
            "images_failed": res["images_failed"],
            "saved_bytes": res["saved_bytes"],
            "warnings": warnings,
        }
        _write_result(result_file, payload)
        print(f"[OK] Issue 自动归档成功: {res['rel_path']}")
        return 0
    except Exception as exc:
        _write_result(result_file, {"ok": False, "url": parsed["url"], "error": str(exc)})
        print(f"[ERROR] Issue 自动归档失败: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
