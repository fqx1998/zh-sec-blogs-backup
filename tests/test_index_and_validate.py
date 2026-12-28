"""Unit tests for multi-dimensional index generation, validation, and Issue form parsing."""

from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.build_index import build_all_indexes
from scripts.common import REPO_ROOT, dump_frontmatter
from scripts.issue_collect import parse_issue_form
from scripts.validate import validate_repo


class TestIndexValidateAndIssue(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="sec-blogs-idx-"))
        shutil.copytree(REPO_ROOT / "config", self.tmp_dir / "config")
        (self.tmp_dir / "articles").mkdir()
        (self.tmp_dir / "indexes").mkdir()
        shutil.copy(REPO_ROOT / "README.md", self.tmp_dir / "README.md")

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def _create_article(self, cat: str, folder: str, meta: dict, body: str, create_img: bool = True) -> Path:
        article_dir = self.tmp_dir / "articles" / cat / folder
        article_dir.mkdir(parents=True, exist_ok=True)
        if create_img:
            img_dir = article_dir / "images"
            img_dir.mkdir(exist_ok=True)
            (img_dir / "01.webp").write_bytes(b"RIFF1234WEBP")
        index_path = article_dir / "index.md"
        index_path.write_text(dump_frontmatter(meta, body), encoding="utf-8")
        return index_path

    def test_build_indexes_idempotent_and_validate_passes(self) -> None:
        self._create_article(
            "05-code-audit",
            "2026-05-13_Infernity_RuoYi",
            {
                "title": "RuoYi 代码审计",
                "author": "Infernity",
                "blog_name": "Infernity's Blog",
                "blog_url": "https://infernity.top/",
                "source_url": "https://infernity.top/2026/05/13/RuoYi4-8-2",
                "published_at": "2026-05-13",
                "archived_at": "2026-12-28",
                "category": "05-code-audit",
                "tags": ["Java", "代码审计"],
            },
            "正文测试\n\n![demo](./images/01.webp)\n",
        )

        errors, warnings = validate_repo(self.tmp_dir)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

        changed_first = build_all_indexes(self.tmp_dir)
        self.assertGreater(len(changed_first), 0)

        # Second run must be fully idempotent
        changed_second = build_all_indexes(self.tmp_dir, check_only=True)
        self.assertEqual(changed_second, [])

        readme = (self.tmp_dir / "README.md").read_text(encoding="utf-8")
        self.assertIn("已归档文章**：1 篇", readme)
        self.assertIn("RuoYi 代码审计", readme)

        by_author = (self.tmp_dir / "indexes" / "by-author.md").read_text(encoding="utf-8")
        self.assertIn("Infernity", by_author)
        by_tag = (self.tmp_dir / "indexes" / "by-tag.md").read_text(encoding="utf-8")
        self.assertIn("#代码审计", by_tag)
        by_year = (self.tmp_dir / "indexes" / "by-year.md").read_text(encoding="utf-8")
        self.assertIn("## 2026", by_year)

    def test_validate_catches_missing_image_and_category_mismatch(self) -> None:
        self._create_article(
            "01-web-security",
            "2026-01-01_test_broken",
            {
                "title": "坏图测试",
                "author": "Tester",
                "source_url": "https://example.org/broken",
                "published_at": "2026-01-01",
                "archived_at": "2026-12-28",
                "category": "05-code-audit",
                "tags": [],
            },
            "![missing](./images/not-exist.webp)\n",
            create_img=False,
        )
        errors, _ = validate_repo(self.tmp_dir)
        self.assertEqual(len(errors), 2)

    def test_issue_form_parsing(self) -> None:
        issue_body = """### 原文链接 (URL)

https://lamentxu.top/posts/2026-05-29-secpipw-pypi/

### 所属安全领域分类

06-cloud-container — 云原生与基础设施

### 技术标签（选填）

Python，供应链安全

### 博主昵称（选填）

_No response_

### 博客名称（选填）

_No response_

### 高级抓取选项（选填）

- [x] 如该原文链接已存在，强制重新抓取并覆盖 (--force)
- [ ] 禁用 WebP 压缩，保留原始图片格式 (--no-compress)
"""
        parsed = parse_issue_form(issue_body)
        self.assertEqual(parsed["url"], "https://lamentxu.top/posts/2026-05-29-secpipw-pypi/")
        self.assertEqual(parsed["category"], "06-cloud-container")
        self.assertEqual(parsed["tags"], ["Python", "供应链安全"])
        self.assertIsNone(parsed["author"])
        self.assertTrue(parsed["force"])
        self.assertTrue(parsed["compress_webp"])


if __name__ == "__main__":
    unittest.main()
