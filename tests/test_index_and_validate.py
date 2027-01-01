"""Unit tests for multi-dimensional index generation, validation, and Issue form parsing."""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

from scripts import build_index as build_index_mod
from scripts import validate as validate_mod
from scripts.build_index import build_all_indexes
from scripts.collect import enforce_blog_opt_out
from scripts.common import (
    REPO_ROOT,
    ArticleRecord,
    check_credential_hygiene,
    dump_frontmatter,
    dump_yaml_indented,
    get_repo_size_bytes,
    iter_articles,
    redact_push_protection_secrets,
    scan_push_protection_secrets,
)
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

    def test_validate_check_7_blocklist_and_allow_archive_false(self) -> None:
        blogs_yml = self.tmp_dir / "config" / "blogs.yml"
        blogs_yml.write_text(
            blogs_yml.read_text(encoding="utf-8")
            + """
  - domain: opted-out.example.top
    author: OptOutAuthor
    blog_name: "OptOut Blog"
    blog_url: "https://opted-out.example.top/"
    allow_archive: false
    skip_reason: "禁止转载"
""",
            encoding="utf-8",
        )
        self._create_article(
            "01-web-security",
            "2026-02-01_forum_leak",
            {
                "title": "论坛文章违规测试",
                "author": "Someone",
                "source_url": "https://xz.aliyun.com/t/9999",
                "published_at": "2026-02-01",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "正文\n",
            create_img=False,
        )
        self._create_article(
            "01-web-security",
            "2026-02-02_optout_leak",
            {
                "title": "禁止收录博客违规测试",
                "author": "OptOutAuthor",
                "source_url": "https://opted-out.example.top/posts/1",
                "published_at": "2026-02-02",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "正文\n",
            create_img=False,
        )

        errors, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("xz.aliyun.com" in e for e in errors), errors)
        self.assertTrue(any("opted-out.example.top" in e for e in errors), errors)

    def test_validate_check_8_windows_path_safety(self) -> None:
        # 1. Real file path exceeding 180 chars relative to repo_root
        long_folder = "2026-03-01_author_" + ("a" * 150)
        self._create_article(
            "01-web-security",
            long_folder,
            {
                "title": "超长路径测试",
                "author": "Author",
                "source_url": "https://example.org/long-path",
                "published_at": "2026-03-01",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "正文\n",
            create_img=False,
        )
        errors_long, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("180" in e or "路径" in e for e in errors_long), errors_long)

        # 2. Reserved names (CON/NUL) and trailing dot/space via mocked ArticleRecord
        bad_names = ["CON", "NUL", "trailing-dot.", "trailing-space "]
        for idx, bad in enumerate(bad_names):
            with self.subTest(bad_name=bad):
                art_dir = self.tmp_dir / "articles" / "01-web-security" / bad
                rec = ArticleRecord(
                    article_dir=art_dir,
                    index_path=art_dir / "index.md",
                    category_dir="01-web-security",
                    meta={
                        "title": f"坏路径 {idx}",
                        "author": "Tester",
                        "source_url": f"https://example.org/bad-{idx}",
                        "published_at": "2026-03-02",
                        "archived_at": "2026-12-28",
                        "category": "01-web-security",
                        "tags": [],
                    },
                    body="正文\n",
                )
                with mock.patch("scripts.validate.iter_articles", return_value=[rec]):
                    errors, _ = validate_repo(self.tmp_dir)
                self.assertGreaterEqual(len(errors), 1, f"Expected path safety error for {bad!r}")

    def test_validate_check_9_credential_hygiene_and_check_size(self) -> None:
        self._create_article(
            "01-web-security",
            "2026-04-01_clean_post",
            {
                "title": "正常文章",
                "author": "CleanAuthor",
                "source_url": "https://clean.example.top/posts/1",
                "published_at": "2026-04-01",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "正文\n\n![img](./images/01.webp)\n",
        )

        # Clean no-op when .git/ is absent
        self.assertEqual(check_credential_hygiene(self.tmp_dir), [])

        # Initialize real git repo with clean remote
        subprocess.run(["git", "init"], cwd=self.tmp_dir, check=True, capture_output=True)
        subprocess.run(
            ["git", "remote", "add", "origin", "https://github.com/org/repo.git"],
            cwd=self.tmp_dir,
            check=True,
            capture_output=True,
        )
        self.assertEqual(check_credential_hygiene(self.tmp_dir), [])

        # Normal --strict run passes without failing on size
        with mock.patch.object(validate_mod, "REPO_ROOT", self.tmp_dir):
            self.assertEqual(validate_mod.main(["--strict"]), 0)

        # Embed token in .git/config -> must be flagged
        git_config = self.tmp_dir / ".git" / "config"
        git_config.write_text(
            git_config.read_text(encoding="utf-8").replace(
                "https://github.com/org/repo.git",
                "https://user:ghp_secret1234567890@github.com/org/repo.git",
            ),
            encoding="utf-8",
        )
        issues = check_credential_hygiene(self.tmp_dir)
        self.assertGreaterEqual(len(issues), 1)
        errors, _ = validate_repo(self.tmp_dir)
        self.assertGreaterEqual(len(errors), 1)

        # Restore clean remote for --check-size CLI assertions
        git_config.write_text(
            git_config.read_text(encoding="utf-8").replace(
                "https://user:ghp_secret1234567890@github.com/org/repo.git",
                "https://github.com/org/repo.git",
            ),
            encoding="utf-8",
        )

        warn_size = {
            "git_bytes": 3_700_000_000,
            "working_tree_bytes": 3_700_000_000,
            "uncommitted_articles_bytes": 0,
            "total_bytes": 7_400_000_000,
            "projected_post_commit_bytes": 7_400_000_000,
            "projected_git_bytes": 3_700_000_000,
        }
        err_size = {
            "git_bytes": 4_050_000_000,
            "working_tree_bytes": 4_050_000_000,
            "uncommitted_articles_bytes": 0,
            "total_bytes": 8_100_000_000,
            "projected_post_commit_bytes": 8_100_000_000,
            "projected_git_bytes": 4_050_000_000,
        }

        with (
            mock.patch.object(validate_mod, "REPO_ROOT", self.tmp_dir),
            mock.patch.object(validate_mod, "get_repo_size_bytes", return_value=err_size),
        ):
            # Default / --strict without --check-size must NOT fail on repo size
            self.assertEqual(validate_mod.main(["--strict"]), 0)
            # With --check-size at >= 4.0 GB .git -> fail
            self.assertNotEqual(validate_mod.main(["--check-size"]), 0)

        with (
            mock.patch.object(validate_mod, "REPO_ROOT", self.tmp_dir),
            mock.patch.object(validate_mod, "get_repo_size_bytes", return_value=warn_size),
        ):
            # Warning at >= 3.6 GB .git: 0 without --strict, non-zero with --strict
            self.assertEqual(validate_mod.main(["--check-size"]), 0)
            self.assertNotEqual(validate_mod.main(["--check-size", "--strict"]), 0)

    def test_get_repo_size_bytes_exclusions_and_projected_post_commit(self) -> None:
        subprocess.run(["git", "init"], cwd=self.tmp_dir, check=True, capture_output=True)
        # Included article file (10_000 bytes, uncommitted under articles/)
        art_file = self.tmp_dir / "articles" / "01-web-security" / "demo" / "index.md"
        art_file.parent.mkdir(parents=True, exist_ok=True)
        art_file.write_bytes(b"a" * 10_000)
        baseline_working = get_repo_size_bytes(self.tmp_dir)["working_tree_bytes"]

        # Excluded scratch/env/venv files (500_000 bytes each)
        for rel in (
            ".venv/lib/big.bin",
            "__pycache__/mod.pyc",
            "tmp/scratch.bin",
            "temp/scratch.bin",
            ".env",
            "urls.txt",
        ):
            p = self.tmp_dir / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"x" * 500_000)

        sizes = get_repo_size_bytes(self.tmp_dir)
        for key in (
            "git_bytes",
            "working_tree_bytes",
            "uncommitted_articles_bytes",
            "total_bytes",
            "projected_post_commit_bytes",
        ):
            self.assertIn(key, sizes)

        self.assertGreater(sizes["git_bytes"], 0)
        self.assertGreater(sizes["working_tree_bytes"], 0)
        self.assertEqual(sizes["working_tree_bytes"], baseline_working)
        self.assertEqual(sizes["uncommitted_articles_bytes"], 10_000)
        self.assertEqual(sizes["total_bytes"], sizes["git_bytes"] + sizes["working_tree_bytes"])
        self.assertEqual(
            sizes["projected_post_commit_bytes"],
            sizes["total_bytes"] + sizes["uncommitted_articles_bytes"],
        )

    def test_iter_articles_skips_unreadable_index_md(self) -> None:
        self._create_article(
            "01-web-security",
            "2026-05-01_Alice_valid-post",
            {
                "title": "可读文章",
                "author": "Alice",
                "source_url": "https://alice.example.top/valid",
                "published_at": "2026-05-01",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "正文\n",
            create_img=False,
        )
        blocked_path = self._create_article(
            "01-web-security",
            "2026-05-02_Alice_av-blocked-post",
            {
                "title": "不可读文章",
                "author": "Alice",
                "source_url": "https://alice.example.top/blocked",
                "published_at": "2026-05-02",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "正文\n",
            create_img=False,
        )

        orig_read_text = Path.read_text

        def _flaky_read_text(path_self: Path, *args, **kwargs) -> str:
            if path_self == blocked_path:
                raise OSError(13, "Operation did not complete successfully because the file contains a virus")
            return orig_read_text(path_self, *args, **kwargs)

        with mock.patch.object(Path, "read_text", autospec=True, side_effect=_flaky_read_text):
            records = iter_articles(self.tmp_dir / "articles")

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].meta.get("source_url"), "https://alice.example.top/valid")

    def test_readme_tag_count_matches_by_tag_with_case_and_hash_variants(self) -> None:
        self._create_article(
            "01-web-security",
            "2026-05-10_Alice_tag-case-1",
            {
                "title": "标签大小写测试 1",
                "author": "Alice",
                "source_url": "https://alice.example.top/tag-1",
                "published_at": "2026-05-10",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": ["Web", "Java"],
            },
            "正文 1\n",
            create_img=False,
        )
        self._create_article(
            "01-web-security",
            "2026-05-11_Bob_tag-case-2",
            {
                "title": "标签大小写测试 2",
                "author": "Bob",
                "source_url": "https://bob.example.top/tag-2",
                "published_at": "2026-05-11",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": ["#web", "JAVA"],
            },
            "正文 2\n",
            create_img=False,
        )

        build_all_indexes(self.tmp_dir)
        readme = (self.tmp_dir / "README.md").read_text(encoding="utf-8")
        by_tag = (self.tmp_dir / "indexes" / "by-tag.md").read_text(encoding="utf-8")

        m_readme = re.search(r"覆盖技术标签\*\*：(\d+)\s*个", readme)
        m_by_tag = re.search(r"共收录\s*\*\*(\d+)\*\*\s*个技术标签", by_tag)
        self.assertIsNotNone(m_readme, readme)
        self.assertIsNotNone(m_by_tag, by_tag)
        self.assertEqual(int(m_readme.group(1)), 2)
        self.assertEqual(int(m_by_tag.group(1)), 2)
        self.assertEqual(m_readme.group(1), m_by_tag.group(1))

    def test_validate_catches_oversized_file_50mb_limit(self) -> None:
        self.assertEqual(validate_mod.FILE_ERROR_BYTES, 50_000_000)
        idx_path = self._create_article(
            "01-web-security",
            "2026-07-01_Alice_large-img",
            {
                "title": "大文件体积拦截测试",
                "author": "Alice",
                "source_url": "https://alice.example.top/large-img",
                "published_at": "2026-07-01",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "正文\n\n![big](./images/01.webp)\n",
        )
        big_img = idx_path.parent / "images" / "01.webp"
        big_img.write_bytes(b"RIFF" + (b"\x00" * 2048))

        with mock.patch.object(validate_mod, "FILE_ERROR_BYTES", 1024):
            errors, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("50 MB" in e or "单文件体积" in e for e in errors), errors)

    def test_validate_blogs_yml_indentation_and_dump_yaml_indented_roundtrip(self) -> None:
        blogs_yml = self.tmp_dir / "config" / "blogs.yml"
        # 1. Valid 2-space blogs: + 6-space nested focus: + # comments passes
        blogs_yml.write_text(
            "# 注释行\n"
            "# 第二行注释\n\n"
            "blogs:\n"
            "  - domain: valid.example.top\n"
            "    author: ValidAuthor\n"
            "    blog_name: Valid Blog\n"
            "    blog_url: https://valid.example.top/\n"
            "    focus:\n"
            "      - Web安全\n"
            "      - 代码审计\n"
            "    allow_archive: true\n",
            encoding="utf-8",
        )
        errors_ok, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors_ok, [])

    def test_validate_category_locked_boolean_and_legacy_category_rejection(self) -> None:
        # Valid category_locked values: absent, true, false
        for idx, extra in enumerate(
            ({}, {"category_locked": True}, {"category_locked": False})
        ):
            slug = f"2026-08-0{idx+1}_Alice_lock-ok-{idx}"
            meta = {
                "title": f"Lock OK {idx}",
                "author": "Alice",
                "source_url": f"https://alice.example.top/lock-ok-{idx}",
                "published_at": f"2026-08-0{idx+1}",
                "archived_at": "2026-12-28",
                "category": "08-mobile-security",
                "tags": [],
                **extra,
            }
            self._create_article("08-mobile-security", slug, meta, "正文\n", create_img=False)

        errors_valid, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors_valid, [], errors_valid)

        # Invalid category_locked values: null, string "true", int 1, list []
        for idx, bad_val in enumerate((None, "true", 1, [])):
            slug = f"2026-08-1{idx+1}_Alice_lock-bad-{idx}"
            with self.subTest(bad_val=bad_val):
                bad_path = self._create_article(
                    "08-mobile-security",
                    slug,
                    {
                        "title": f"Lock Bad {idx}",
                        "author": "Alice",
                        "source_url": f"https://alice.example.top/lock-bad-{idx}",
                        "published_at": f"2026-08-1{idx+1}",
                        "archived_at": "2026-12-28",
                        "category": "08-mobile-security",
                        "category_locked": bad_val,
                        "tags": [],
                    },
                    "正文\n",
                    create_img=False,
                )
                errors_bad, _ = validate_repo(self.tmp_dir)
                self.assertTrue(
                    any("category_locked" in e for e in errors_bad),
                    f"Expected category_locked error for {bad_val!r}, got {errors_bad}",
                )
                shutil.rmtree(bad_path.parent)

        # Legacy 08-mobile-iot must be rejected once 17-category taxonomy is active
        self._create_article(
            "08-mobile-iot",
            "2026-08-20_Alice_legacy-iot",
            {
                "title": "旧分类残留测试",
                "author": "Alice",
                "source_url": "https://alice.example.top/legacy-iot",
                "published_at": "2026-08-20",
                "archived_at": "2026-12-28",
                "category": "08-mobile-iot",
                "tags": [],
            },
            "正文\n",
            create_img=False,
        )
        errors_legacy, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("08-mobile-iot" in e for e in errors_legacy), errors_legacy)

    def test_build_index_two_table_readme_and_check_cli(self) -> None:
        self._create_article(
            "08-mobile-security",
            "2026-09-01_Alice_frida",
            {
                "title": "Frida 脱壳实战",
                "author": "Alice",
                "source_url": "https://alice.example.top/frida",
                "published_at": "2026-09-01",
                "archived_at": "2026-12-28",
                "category": "08-mobile-security",
                "tags": ["Frida"],
            },
            "正文\n",
            create_img=False,
        )
        self._create_article(
            "80-dev-ops",
            "2026-09-02_Bob_hexo",
            {
                "title": "Hexo 博客搭建",
                "author": "Bob",
                "source_url": "https://bob.example.top/hexo",
                "published_at": "2026-09-02",
                "archived_at": "2026-12-28",
                "category": "80-dev-ops",
                "tags": ["Hexo"],
            },
            "正文\n",
            create_img=False,
        )

        # Before building, --check returns non-zero
        with mock.patch.object(build_index_mod, "REPO_ROOT", self.tmp_dir):
            self.assertNotEqual(build_index_mod.main(["--check"]), 0)
            self.assertEqual(build_index_mod.main([]), 0)
            self.assertEqual(build_index_mod.main(["--check"]), 0)

        readme = (self.tmp_dir / "README.md").read_text(encoding="utf-8")
        cat_match = re.search(
            r"<!--\s*CATEGORIES:START\s*-->(.*?)<!--\s*CATEGORIES:END\s*-->",
            readme,
            re.S,
        )
        self.assertIsNotNone(cat_match)
        cat_block = cat_match.group(1)

        # Must split into two tables: Security Technology (01-14) and General/Fallback (80-81, 99)
        header_separators = re.findall(r"^\|\s*:---", cat_block, re.MULTILINE)
        self.assertEqual(len(header_separators), 2, f"Expected 2 tables in CATEGORIES block:\n{cat_block}")
        self.assertNotIn("08-mobile-iot", cat_block)
        for cat_id in (
            "01-web-security",
            "08-mobile-security",
            "12-cryptography",
            "13-network-system",
            "14-hardware-iot-ics",
            "80-dev-ops",
            "81-essays-life",
            "99-uncategorized",
        ):
            self.assertIn(cat_id, cat_block)

        # Security table (01..14) appears before general/fallback table (80..99)
        pos_14 = cat_block.index("14-hardware-iot-ics")
        pos_80 = cat_block.index("80-dev-ops")
        pos_99 = cat_block.index("99-uncategorized")
        self.assertLess(pos_14, pos_80)
        self.assertLess(pos_80, pos_99)

        # 2. Malformed 0-space sequence indentation fails
        blogs_yml.write_text(
            "blogs:\n"
            "- domain: bad-indent.example.top\n"
            "  author: BadAuthor\n"
            "  allow_archive: true\n",
            encoding="utf-8",
        )
        errors_bad, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("blogs.yml" in e and "缩进" in e for e in errors_bad), errors_bad)

        # 3. Append entry via dump_yaml_indented() + update via enforce_blog_opt_out() passes
        blogs_yml.write_text(
            "# 顶部说明\n\n"
            "blogs:\n"
            "  - domain: existing.example.top\n"
            "    author: Existing\n"
            "    blog_name: Existing Blog\n"
            "    blog_url: https://existing.example.top/\n"
            "    focus:\n"
            "      - 渗透测试\n"
            "    allow_archive: true\n",
            encoding="utf-8",
        )
        loaded = yaml.safe_load(blogs_yml.read_text(encoding="utf-8"))
        loaded["blogs"].append(
            {
                "domain": "new-appended.example.top",
                "author": "NewAuthor",
                "blog_name": "New Blog",
                "blog_url": "https://new-appended.example.top/",
                "focus": ["漏洞分析", "逆向工程"],
                "allow_archive": True,
            }
        )
        blogs_yml.write_text("# 顶部说明\n\n" + dump_yaml_indented(loaded), encoding="utf-8")
        errors_append, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors_append, [])

        enforce_blog_opt_out("new-appended.example.top", "博主请求不收录", repo_root=self.tmp_dir)
        errors_optout, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors_optout, [])
        reloaded_text = blogs_yml.read_text(encoding="utf-8")
        self.assertIn("  - domain: new-appended.example.top", reloaded_text)
        self.assertIn("      - 漏洞分析", reloaded_text)

    def test_validate_scoped_secret_scan_detects_articles_and_config_ignores_scripts_and_tests(self) -> None:
        fake_ghp = "ghp_" + "Z9y8X7w6V5u4T3s2R1q0P9o8N7m6L5k4J3i2"
        fake_aws = "AKIA" + "IOSFODNN7TEST123"

        # 1. Clean article with [REDACTED_*] placeholder + scripts/ and tests/ containing tokens -> NO errors
        self._create_article(
            "01-web-security",
            "2026-07-02_Alice_redacted-ok",
            {
                "title": "已脱敏文章",
                "author": "Alice",
                "source_url": "https://alice.example.top/redacted-ok",
                "published_at": "2026-07-02",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            "示例占位符：[REDACTED_GITHUB_TOKEN]\n",
            create_img=False,
        )
        (self.tmp_dir / "scripts").mkdir(exist_ok=True)
        (self.tmp_dir / "scripts" / "rules.py").write_text(f'SAMPLE = "{fake_ghp}"\n', encoding="utf-8")
        (self.tmp_dir / "tests").mkdir(exist_ok=True)
        (self.tmp_dir / "tests" / "test_fixture.py").write_text(f'FIXTURE = "{fake_aws}"\n', encoding="utf-8")

        errors_clean, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors_clean, [])

        # 2. Plaintext secret in articles/*.md -> MUST fail
        leaked_md = self._create_article(
            "01-web-security",
            "2026-07-03_Alice_leaked-md",
            {
                "title": "未脱敏文章",
                "author": "Alice",
                "source_url": "https://alice.example.top/leaked-md",
                "published_at": "2026-07-03",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            f"泄露 token: {fake_ghp}\n",
            create_img=False,
        )
        errors_md, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("leaked-md" in e and ("密钥" in e or "凭据" in e) for e in errors_md), errors_md)

        # Remove leaked_md and check config/*.yml
        shutil.rmtree(leaked_md.parent)
        extra_cfg = self.tmp_dir / "config" / "extra.yml"
        extra_cfg.write_text(f"api_key: {fake_aws}\n", encoding="utf-8")
        errors_cfg, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("config/extra.yml" in e and ("密钥" in e or "凭据" in e) for e in errors_cfg), errors_cfg)

    def test_validate_catches_cjk_adjacent_secrets_in_articles(self) -> None:
        cjk_ltai = "直接搜索就能看见" + "LTAI" + "5tAbCdEfGhIjKlMnOpQr"
        cjk_ghp = "密钥" + "ghp_" + "1234567890abcdefghijklmnop"

        self.assertTrue(scan_push_protection_secrets(cjk_ltai))
        self.assertTrue(scan_push_protection_secrets(cjk_ghp))

        for slug, snippet in (
            ("2026-07-04_Alice_cjk-ltai", cjk_ltai),
            ("2026-07-05_Alice_cjk-ghp", cjk_ghp),
        ):
            with self.subTest(slug=slug):
                md_path = self._create_article(
                    "01-web-security",
                    slug,
                    {
                        "title": f"中文紧邻凭据 {slug}",
                        "author": "Alice",
                        "source_url": f"https://alice.example.top/{slug}",
                        "published_at": "2026-07-04",
                        "archived_at": "2026-12-28",
                        "category": "01-web-security",
                        "tags": [],
                    },
                    f"测试正文：{snippet}\n",
                    create_img=False,
                )
                errors, _ = validate_repo(self.tmp_dir)
                self.assertTrue(any(slug in e and ("密钥" in e or "凭据" in e) for e in errors), errors)
                shutil.rmtree(md_path.parent)

        # Redacted LTAI passes scan_push_protection_secrets() and validate_repo()
        redacted_body = redact_push_protection_secrets(f"测试正文：{cjk_ltai}\n")
        self.assertEqual(scan_push_protection_secrets(redacted_body), [])
        self._create_article(
            "01-web-security",
            "2026-07-06_Alice_cjk-ltai-redacted",
            {
                "title": "中文紧邻凭据已脱敏",
                "author": "Alice",
                "source_url": "https://alice.example.top/cjk-ltai-redacted",
                "published_at": "2026-07-06",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": [],
            },
            redacted_body,
            create_img=False,
        )
        errors_ok, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors_ok, [])

    def test_validate_category_locked_boolean_and_legacy_category_rejection(self) -> None:
        # Valid category_locked values: absent, true, false
        for idx, extra in enumerate(
            ({}, {"category_locked": True}, {"category_locked": False})
        ):
            slug = f"2026-08-0{idx+1}_Alice_lock-ok-{idx}"
            meta = {
                "title": f"Lock OK {idx}",
                "author": "Alice",
                "source_url": f"https://alice.example.top/lock-ok-{idx}",
                "published_at": f"2026-08-0{idx+1}",
                "archived_at": "2026-12-28",
                "category": "08-mobile-security",
                "tags": [],
                **extra,
            }
            self._create_article("08-mobile-security", slug, meta, "正文\n", create_img=False)

        errors_valid, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors_valid, [], errors_valid)

        # Invalid category_locked values: null, string "true", int 1, list []
        for idx, bad_val in enumerate((None, "true", 1, [])):
            slug = f"2026-08-1{idx+1}_Alice_lock-bad-{idx}"
            with self.subTest(bad_val=bad_val):
                bad_path = self._create_article(
                    "08-mobile-security",
                    slug,
                    {
                        "title": f"Lock Bad {idx}",
                        "author": "Alice",
                        "source_url": f"https://alice.example.top/lock-bad-{idx}",
                        "published_at": f"2026-08-1{idx+1}",
                        "archived_at": "2026-12-28",
                        "category": "08-mobile-security",
                        "category_locked": bad_val,
                        "tags": [],
                    },
                    "正文\n",
                    create_img=False,
                )
                errors_bad, _ = validate_repo(self.tmp_dir)
                self.assertTrue(
                    any("category_locked" in e for e in errors_bad),
                    f"Expected category_locked error for {bad_val!r}, got {errors_bad}",
                )
                shutil.rmtree(bad_path.parent)

        # Legacy 08-mobile-iot must be rejected once 17-category taxonomy is active
        self._create_article(
            "08-mobile-iot",
            "2026-08-20_Alice_legacy-iot",
            {
                "title": "旧分类残留测试",
                "author": "Alice",
                "source_url": "https://alice.example.top/legacy-iot",
                "published_at": "2026-08-20",
                "archived_at": "2026-12-28",
                "category": "08-mobile-iot",
                "tags": [],
            },
            "正文\n",
            create_img=False,
        )
        errors_legacy, _ = validate_repo(self.tmp_dir)
        self.assertTrue(any("08-mobile-iot" in e for e in errors_legacy), errors_legacy)

    def test_build_index_two_table_readme_and_check_cli(self) -> None:
        self._create_article(
            "08-mobile-security",
            "2026-09-01_Alice_frida",
            {
                "title": "Frida 脱壳实战",
                "author": "Alice",
                "source_url": "https://alice.example.top/frida",
                "published_at": "2026-09-01",
                "archived_at": "2026-12-28",
                "category": "08-mobile-security",
                "tags": ["Frida"],
            },
            "正文\n",
            create_img=False,
        )
        self._create_article(
            "80-dev-ops",
            "2026-09-02_Bob_hexo",
            {
                "title": "Hexo 博客搭建",
                "author": "Bob",
                "source_url": "https://bob.example.top/hexo",
                "published_at": "2026-09-02",
                "archived_at": "2026-12-28",
                "category": "80-dev-ops",
                "tags": ["Hexo"],
            },
            "正文\n",
            create_img=False,
        )

        # Before building, --check returns non-zero
        with mock.patch.object(build_index_mod, "REPO_ROOT", self.tmp_dir):
            self.assertNotEqual(build_index_mod.main(["--check"]), 0)
            self.assertEqual(build_index_mod.main([]), 0)
            self.assertEqual(build_index_mod.main(["--check"]), 0)

        readme = (self.tmp_dir / "README.md").read_text(encoding="utf-8")
        cat_match = re.search(
            r"<!--\s*CATEGORIES:START\s*-->(.*?)<!--\s*CATEGORIES:END\s*-->",
            readme,
            re.S,
        )
        self.assertIsNotNone(cat_match)
        cat_block = cat_match.group(1)

        # Must split into two tables: Security Technology (01-14) and General/Fallback (80-81, 99)
        header_separators = re.findall(r"^\|\s*:---", cat_block, re.MULTILINE)
        self.assertEqual(len(header_separators), 2, f"Expected 2 tables in CATEGORIES block:\n{cat_block}")
        self.assertNotIn("08-mobile-iot", cat_block)
        for cat_id in (
            "01-web-security",
            "08-mobile-security",
            "12-cryptography",
            "13-network-system",
            "14-hardware-iot-ics",
            "80-dev-ops",
            "81-essays-life",
            "99-uncategorized",
        ):
            self.assertIn(cat_id, cat_block)

        # Security table (01..14) appears before general/fallback table (80..99)
        pos_14 = cat_block.index("14-hardware-iot-ics")
        pos_80 = cat_block.index("80-dev-ops")
        pos_99 = cat_block.index("99-uncategorized")
        self.assertLess(pos_14, pos_80)
        self.assertLess(pos_80, pos_99)


if __name__ == "__main__":
    unittest.main()
