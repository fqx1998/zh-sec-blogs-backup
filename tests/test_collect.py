"""Offline end-to-end tests for collection, WebP compression, blocklist, and deduplication."""

from __future__ import annotations

import io
import json
import random
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import httpx
from PIL import Image

from scripts import collect as collect_mod
from scripts import image_handler as image_handler_mod
from scripts.collect import (
    BlockedDomainError,
    CollectError,
    DuplicateArticleError,
    MAX_INDEX_MD_BYTES,
    NonReprintError,
    RepoBudgetError,
    _detect_stub_or_functional_page,
    collect_one,
    enforce_blog_opt_out,
)
from scripts.common import (
    REPO_ROOT,
    dump_frontmatter,
    parse_frontmatter,
    redact_push_protection_secrets,
    scan_push_protection_secrets,
)
from scripts.image_handler import (
    MAX_IMAGE_WIDTH,
    MAX_SAVED_IMAGE_BYTES,
    WEBP_QUALITY,
    _save_image_bytes,
    recompress_articles_images,
    rewrite_markdown_images,
)
from scripts.validate import validate_repo


def _make_png_bytes(width: int = 800, height: int = 400) -> bytes:
    img = Image.new("RGB", (width, height), color=(24, 110, 185))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


SAMPLE_POST_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>测试独立博客漏洞分析</title>
  <meta name="author" content="AliceSec">
  <meta property="og:site_name" content="Alice's Sec Notes">
  <meta property="article:published_time" content="2026-06-01T10:00:00+08:00">
  <meta property="article:tag" content="Java安全">
</head>
<body>
  <div class="post-content">
    <h2>漏洞成因分析</h2>
    <p>本文详细分析该独立组件反序列化链的触发流程与利用条件，并附上完整本地复现截图与修复建议，确保内容完整可读。</p>
    <p><img src="/assets/poc.png" alt="poc screenshot"></p>
  </div>
</body>
</html>
"""


class TestCollect(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="sec-blogs-test-"))
        shutil.copytree(REPO_ROOT / "config", self.tmp_dir / "config")
        (self.tmp_dir / "articles").mkdir()
        (self.tmp_dir / "indexes").mkdir()
        shutil.copy(REPO_ROOT / "README.md", self.tmp_dir / "README.md")

        png_data = _make_png_bytes(2200, 1100)

        def _handler(request: httpx.Request) -> httpx.Response:
            if request.url.path.endswith(".png"):
                return httpx.Response(200, content=png_data, headers={"content-type": "image/png"})
            return httpx.Response(200, text=SAMPLE_POST_HTML, headers={"content-type": "text/html; charset=utf-8"})

        self.mock_client = httpx.Client(transport=httpx.MockTransport(_handler))

    def tearDown(self) -> None:
        self.mock_client.close()
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def test_blocklist_rejects_major_forums(self) -> None:
        with self.assertRaises(CollectError) as ctx:
            collect_one(
                "https://xz.aliyun.com/t/12345",
                repo_root=self.tmp_dir,
                http_client=self.mock_client,
            )
        self.assertIn("xz.aliyun.com", str(ctx.exception))

    def test_collect_downloads_webp_and_deduplicates(self) -> None:
        url = "https://alice-sec.example.org/2026/06/01/java-chain/?utm_source=rss"
        res = collect_one(
            url,
            category="01-web-security",
            tags=["反序列化"],
            compress_webp=True,
            repo_root=self.tmp_dir,
            http_client=self.mock_client,
        )

        self.assertEqual(res["category"], "01-web-security")
        self.assertEqual(res["images_downloaded"], 1)
        index_path = Path(res["index_path"])
        self.assertTrue(index_path.exists())
        content = index_path.read_text(encoding="utf-8")
        self.assertIn("./images/01.webp", content)
        self.assertIn("版权声明", content)
        self.assertNotIn("utm_source", content)

        # Verify image was downscaled to <= 1080 width and saved as WEBP
        webp_path = index_path.parent / "images" / "01.webp"
        self.assertTrue(webp_path.exists())
        with Image.open(webp_path) as im:
            self.assertEqual(im.format, "WEBP")
            self.assertLessEqual(im.width, 1080)

        # Second collection of equivalent URL (without utm_source) must be rejected as duplicate
        with self.assertRaises(CollectError) as dup_ctx:
            collect_one(
                "https://alice-sec.example.org/2026/06/01/java-chain",
                category="01-web-security",
                repo_root=self.tmp_dir,
                http_client=self.mock_client,
            )
        self.assertIn("已存在", str(dup_ctx.exception))

    def test_local_html_import(self) -> None:
        html_file = self.tmp_dir / "saved.html"
        html_file.write_text(SAMPLE_POST_HTML, encoding="utf-8")
        res = collect_one(
            "https://alice-sec.example.org/posts/local-demo/",
            local_html_path=html_file,
            repo_root=self.tmp_dir,
            http_client=self.mock_client,
        )
        # Auto-category should match 01-web-security via Java安全/反序列化
        self.assertEqual(res["category"], "01-web-security")
        self.assertTrue(Path(res["index_path"]).exists())

    def test_exception_hierarchy(self) -> None:
        for exc_cls in (DuplicateArticleError, NonReprintError, BlockedDomainError, RepoBudgetError):
            self.assertTrue(issubclass(exc_cls, CollectError))

    def test_non_reprint_error_on_prohibited_html(self) -> None:
        prohibited_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>禁止转载测试文章</title>
  <meta name="author" content="StrictAuthor">
  <meta property="article:published_time" content="2026-06-05T10:00:00+08:00">
</head>
<body>
  <article class="post-content">
    <p>这是一篇包含足够长正文的测试文章，用于验证在开启抓取时能准确识别版权禁止转载声明并中止归档。</p>
    <div class="post-copyright">版权声明：本文未经授权，严禁转载。</div>
  </article>
</body>
</html>
"""
        def _handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, text=prohibited_html, headers={"content-type": "text/html; charset=utf-8"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            # Explicit respect_reprint=True rejects prohibited HTML
            with self.assertRaises(NonReprintError):
                collect_one(
                    "https://strict.example.org/posts/no-reprint/",
                    allow_blocked=True,
                    respect_reprint=True,
                    repo_root=self.tmp_dir,
                    http_client=client,
                )
            self.assertEqual(list((self.tmp_dir / "articles").glob("*/*/index.md")), [])

            # Default respect_reprint=False archives the article
            res = collect_one(
                "https://strict.example.org/posts/no-reprint/",
                allow_blocked=True,
                repo_root=self.tmp_dir,
                http_client=client,
            )
            self.assertTrue(Path(res["index_path"]).exists())

    def test_redirect_rechecks_blocklist_and_non_reprint(self) -> None:
        blogs_yml = self.tmp_dir / "config" / "blogs.yml"
        blogs_yml.write_text(
            blogs_yml.read_text(encoding="utf-8")
            + """
  - domain: optout.example.org
    author: OptOut
    blog_name: "OptOut Blog"
    blog_url: "https://optout.example.org/"
    allow_archive: false
    skip_reason: "全站声明禁止转载"
""",
            encoding="utf-8",
        )
        prohibited_html = SAMPLE_POST_HTML.replace(
            "</body>", '<div class="post-copyright">本文禁止转载</div></body>'
        )

        def _handler(request: httpx.Request) -> httpx.Response:
            url = str(request.url)
            if url == "https://short.example.org/to-forum":
                return httpx.Response(302, headers={"Location": "https://xz.aliyun.com/t/77777"})
            if url == "https://short.example.org/to-optout":
                return httpx.Response(302, headers={"Location": "https://optout.example.org/posts/1"})
            if url == "https://short.example.org/to-ban-html":
                return httpx.Response(302, headers={"Location": "https://other.example.org/posts/2"})
            if url == "https://other.example.org/posts/2":
                return httpx.Response(200, text=prohibited_html, headers={"content-type": "text/html"})
            return httpx.Response(200, text=SAMPLE_POST_HTML, headers={"content-type": "text/html"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            with self.assertRaises(BlockedDomainError):
                collect_one(
                    "https://short.example.org/to-forum",
                    repo_root=self.tmp_dir,
                    http_client=client,
                )
            with self.assertRaises(NonReprintError):
                collect_one(
                    "https://short.example.org/to-optout",
                    repo_root=self.tmp_dir,
                    http_client=client,
                )
            with self.assertRaises(NonReprintError):
                collect_one(
                    "https://short.example.org/to-ban-html",
                    respect_reprint=True,
                    repo_root=self.tmp_dir,
                    http_client=client,
                )

    def test_duplicate_error_and_batch_skip_existing_with_report(self) -> None:
        # Pre-archive one article so batch run sees a duplicate
        existing_url = "https://alice-sec.example.org/2026/06/01/existing-post"
        collect_one(
            existing_url,
            category="01-web-security",
            repo_root=self.tmp_dir,
            http_client=self.mock_client,
        )
        with self.assertRaises(DuplicateArticleError):
            collect_one(
                existing_url,
                category="01-web-security",
                repo_root=self.tmp_dir,
                http_client=self.mock_client,
            )

        png_data = _make_png_bytes(400, 200)
        new_html = SAMPLE_POST_HTML.replace("测试独立博客漏洞分析", "批量新增安全分析")
        ban_html = SAMPLE_POST_HTML.replace(
            "</body>", "<footer>未经授权，严禁转载</footer></body>"
        )

        def _batch_handler(request: httpx.Request) -> httpx.Response:
            url = str(request.url)
            if url.endswith(".png"):
                return httpx.Response(200, content=png_data, headers={"content-type": "image/png"})
            if "non-reprint" in url:
                return httpx.Response(200, text=ban_html, headers={"content-type": "text/html"})
            if "unreachable" in url:
                return httpx.Response(500, text="Internal Server Error")
            return httpx.Response(200, text=new_html, headers={"content-type": "text/html"})

        orig_client = httpx.Client

        def _make_mock_client(*args, **kwargs):
            kwargs["transport"] = httpx.MockTransport(_batch_handler)
            kwargs.setdefault("follow_redirects", True)
            return orig_client(*args, **kwargs)

        batch_ok = self.tmp_dir / "batch_ok.txt"
        batch_ok.write_text(
            "\n".join(
                [
                    existing_url,
                    "https://alice-sec.example.org/2026/06/02/new-post",
                    "https://alice-sec.example.org/2026/06/03/non-reprint",
                    "https://xz.aliyun.com/t/12345",
                ]
            ),
            encoding="utf-8",
        )
        report_ok = self.tmp_dir / "report_ok.json"

        with (
            mock.patch.object(collect_mod, "REPO_ROOT", self.tmp_dir),
            mock.patch("httpx.Client", side_effect=_make_mock_client),
        ):
            rc_ok = collect_mod.main(
                [
                    "--batch",
                    str(batch_ok),
                    "--skip-existing",
                    "--respect-reprint",
                    "--skip-index",
                    "--delay",
                    "0",
                    "--report",
                    str(report_ok),
                ]
            )

        self.assertEqual(rc_ok, 0)
        data_ok = json.loads(report_ok.read_text(encoding="utf-8"))
        self.assertEqual(len(data_ok["archived"]), 1)
        self.assertEqual(len(data_ok["skipped_existing"]), 1)
        self.assertEqual(len(data_ok["skipped_non_reprint"]), 1)
        self.assertEqual(len(data_ok["skipped_blocked"]), 1)
        self.assertEqual(data_ok["unreachable"], [])
        self.assertGreater(data_ok["repo_size_bytes"], 0)

        # Unreachable item must be accounted for and return non-zero
        batch_err = self.tmp_dir / "batch_err.txt"
        batch_err.write_text("https://alice-sec.example.org/2026/06/04/unreachable\n", encoding="utf-8")
        report_err = self.tmp_dir / "report_err.json"

        with (
            mock.patch.object(collect_mod, "REPO_ROOT", self.tmp_dir),
            mock.patch("httpx.Client", side_effect=_make_mock_client),
        ):
            rc_err = collect_mod.main(
                [
                    "--batch",
                    str(batch_err),
                    "--skip-existing",
                    "--skip-index",
                    "--delay",
                    "0",
                    "--report",
                    str(report_err),
                ]
            )
        self.assertNotEqual(rc_err, 0)
        data_err = json.loads(report_err.read_text(encoding="utf-8"))
        self.assertEqual(len(data_err["unreachable"]), 1)

    def test_repo_budget_error_stops_when_projected_bytes_exceeds_max_repo_mb(self) -> None:
        # Create > 1 MB (1_200_000 bytes) in articles/ so --max-repo-mb 1 triggers RepoBudgetError
        big_dir = self.tmp_dir / "articles" / "01-web-security" / "existing-big" / "images"
        big_dir.mkdir(parents=True, exist_ok=True)
        (big_dir / "big.webp").write_bytes(b"\x00" * 1_200_000)

        batch_file = self.tmp_dir / "budget_batch.txt"
        batch_file.write_text("https://alice-sec.example.org/2026/06/10/over-budget\n", encoding="utf-8")
        report_file = self.tmp_dir / "budget_report.json"

        orig_client = httpx.Client

        def _make_mock_client(*args, **kwargs):
            kwargs["transport"] = httpx.MockTransport(
                lambda req: httpx.Response(200, text=SAMPLE_POST_HTML, headers={"content-type": "text/html"})
            )
            kwargs.setdefault("follow_redirects", True)
            return orig_client(*args, **kwargs)

        with (
            mock.patch.object(collect_mod, "REPO_ROOT", self.tmp_dir),
            mock.patch("httpx.Client", side_effect=_make_mock_client),
        ):
            rc = collect_mod.main(
                [
                    "--batch",
                    str(batch_file),
                    "--max-repo-mb",
                    "1",
                    "--skip-index",
                    "--delay",
                    "0",
                    "--report",
                    str(report_file),
                ]
            )

        self.assertNotEqual(rc, 0)
        report = json.loads(report_file.read_text(encoding="utf-8"))
        self.assertEqual(report["archived"], [])
        self.assertEqual(len(report["skipped_budget"]), 1)

    def test_image_download_failure_preserves_original_url_and_records_failed(self) -> None:
        html_two_imgs = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>部分图片失败容错测试</title>
  <meta name="author" content="AliceSec">
  <meta property="article:published_time" content="2026-06-08T10:00:00+08:00">
</head>
<body>
  <div class="post-content">
    <p>本文包含两张图片，第一张正常下载并转为 WebP，第二张 404 失败时应保留原图链接并继续完成归档。</p>
    <p><img src="/assets/ok.png" alt="ok"></p>
    <p><img src="/assets/broken.png" alt="broken"></p>
  </div>
</body>
</html>
"""
        png_data = _make_png_bytes(400, 200)

        def _handler(request: httpx.Request) -> httpx.Response:
            if request.url.path == "/assets/ok.png":
                return httpx.Response(200, content=png_data, headers={"content-type": "image/png"})
            if request.url.path == "/assets/broken.png":
                return httpx.Response(404, text="Not Found")
            return httpx.Response(200, text=html_two_imgs, headers={"content-type": "text/html"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            res = collect_one(
                "https://alice-sec.example.org/2026/06/08/partial-img/",
                category="01-web-security",
                repo_root=self.tmp_dir,
                http_client=client,
            )

        self.assertEqual(res["images_total"], 2)
        self.assertEqual(res["images_downloaded"], 1)
        self.assertEqual(len(res["images_failed"]), 1)
        self.assertEqual(res["images_failed"][0][0], "https://alice-sec.example.org/assets/broken.png")
        content = Path(res["index_path"]).read_text(encoding="utf-8")
        self.assertIn("./images/01.webp", content)
        self.assertIn("https://alice-sec.example.org/assets/broken.png", content)

    def test_post_write_av_oserror_cleans_bundle_and_batch_continues(self) -> None:
        av_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>AV-Blocked-Exploit</title>
  <meta name="author" content="AliceSec">
  <meta property="article:published_time" content="2026-06-15T10:00:00+08:00">
</head>
<body>
  <div class="post-content">
    <p>这是一篇包含漏洞利用代码片段的独立安全分析文章，用于模拟写入后被安全软件拦截的场景。</p>
  </div>
</body>
</html>
"""
        clean_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>Clean-Next-Article</title>
  <meta name="author" content="AliceSec">
  <meta property="article:published_time" content="2026-06-16T10:00:00+08:00">
</head>
<body>
  <div class="post-content">
    <p>这是一篇正常的安全分析文章，验证前一篇触发 OSError 后批量任务仍能继续归档后续文章。</p>
  </div>
</body>
</html>
"""

        def _handler(request: httpx.Request) -> httpx.Response:
            if "av-blocked" in str(request.url):
                return httpx.Response(200, text=av_html, headers={"content-type": "text/html"})
            return httpx.Response(200, text=clean_html, headers={"content-type": "text/html"})

        orig_read_text = Path.read_text

        def _av_read_text(path_self: Path, *args, **kwargs) -> str:
            if path_self.name == "index.md" and "AV-Blocked-Exploit" in str(path_self):
                raise OSError(13, "Operation did not complete successfully because the file contains a virus")
            return orig_read_text(path_self, *args, **kwargs)

        # 1. Direct collect_one(): cleans up bundle_dir and raises CollectError
        with (
            httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client,
            mock.patch.object(Path, "read_text", autospec=True, side_effect=_av_read_text),
        ):
            with self.assertRaises(CollectError):
                collect_one(
                    "https://alice-sec.example.org/2026/06/15/av-blocked",
                    category="01-web-security",
                    repo_root=self.tmp_dir,
                    http_client=client,
                )

        self.assertEqual(list((self.tmp_dir / "articles").glob("*/*")), [])

        # 2. Batch mode: records failed URL in unreachable and continues archiving subsequent URLs
        batch_file = self.tmp_dir / "av_batch.txt"
        batch_file.write_text(
            "\n".join(
                [
                    "https://alice-sec.example.org/2026/06/15/av-blocked",
                    "https://alice-sec.example.org/2026/06/16/clean-next",
                ]
            ),
            encoding="utf-8",
        )
        report_file = self.tmp_dir / "av_report.json"

        orig_client = httpx.Client

        def _make_mock_client(*args, **kwargs):
            kwargs["transport"] = httpx.MockTransport(_handler)
            kwargs.setdefault("follow_redirects", True)
            return orig_client(*args, **kwargs)

        with (
            mock.patch.object(collect_mod, "REPO_ROOT", self.tmp_dir),
            mock.patch("httpx.Client", side_effect=_make_mock_client),
            mock.patch.object(Path, "read_text", autospec=True, side_effect=_av_read_text),
        ):
            rc = collect_mod.main(
                [
                    "--batch",
                    str(batch_file),
                    "--skip-index",
                    "--delay",
                    "0",
                    "--report",
                    str(report_file),
                ]
            )

        self.assertNotEqual(rc, 0)
        report = json.loads(report_file.read_text(encoding="utf-8"))
        self.assertEqual(len(report["unreachable"]), 1)
        self.assertIn("av-blocked", report["unreachable"][0]["url"])
        self.assertEqual(len(report["archived"]), 1)
        self.assertIn("clean-next", report["archived"][0]["url"])

        remaining_dirs = [p.name for p in (self.tmp_dir / "articles").glob("*/*")]
        self.assertEqual(len(remaining_dirs), 1)
        self.assertIn("Clean-Next-Article", remaining_dirs[0])

    def test_frontmatter_and_attribution_secret_redaction(self) -> None:
        fake_ghp = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8"
        fake_aws = "AKIA" + "IOSFODNN7TEST999"
        secret_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>泄露密钥分析 {fake_ghp}</title>
  <meta name="author" content="Author-{fake_ghp}">
  <meta property="og:site_name" content="SecNotes-{fake_aws}">
  <meta name="description" content="摘要中的密钥 {fake_aws} 与 {fake_ghp}">
  <meta property="article:tag" content="Tag-{fake_ghp}">
</head>
<body>
  <div class="post-content">
    <p>正文中的凭据测试 {fake_ghp} 以及云密钥 {fake_aws}，应当在 frontmatter、引用头与正文中全部脱敏。</p>
  </div>
</body>
</html>
"""

        def _handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, text=secret_html, headers={"content-type": "text/html; charset=utf-8"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            res = collect_one(
                "https://secret-leak.example.org/2026/06/22/secret-test/",
                category="01-web-security",
                tags=[f"UserTag-{fake_aws}"],
                repo_root=self.tmp_dir,
                http_client=client,
            )

        raw_md = Path(res["index_path"]).read_text(encoding="utf-8")
        self.assertNotIn(fake_ghp, raw_md)
        self.assertNotIn(fake_aws, raw_md)
        self.assertIn("[REDACTED_GITHUB_TOKEN]", raw_md)
        self.assertIn("[REDACTED_AWS_ACCESS_KEY]", raw_md)
        self.assertEqual(scan_push_protection_secrets(raw_md), [])

        meta, body = parse_frontmatter(raw_md)
        for field_val in (meta["title"], meta["author"], meta["blog_name"], meta["summary"]):
            self.assertNotIn(fake_ghp, str(field_val))
            self.assertNotIn(fake_aws, str(field_val))
        for tag in meta["tags"]:
            self.assertNotIn(fake_ghp, tag)
            self.assertNotIn(fake_aws, tag)
        self.assertNotIn(fake_ghp, body)
        self.assertNotIn(fake_aws, body)

    def test_enforce_blog_opt_out_preserves_2space_yaml_indentation(self) -> None:
        blogs_yml = self.tmp_dir / "config" / "blogs.yml"
        blogs_yml.write_text(
            "# Header comment\n\n"
            "blogs:\n"
            "  - domain: keep.example.top\n"
            "    author: KeepAuthor\n"
            "    blog_name: Keep Blog\n"
            "    blog_url: https://keep.example.top/\n"
            "    focus:\n"
            "      - Web安全\n"
            "    allow_archive: true\n"
            "  - domain: optout-target.example.top\n"
            "    author: TargetAuthor\n"
            "    blog_name: Target Blog\n"
            "    blog_url: https://optout-target.example.top/\n"
            "    focus:\n"
            "      - 代码审计\n"
            "    allow_archive: true\n",
            encoding="utf-8",
        )
        purged_dir = self.tmp_dir / "articles" / "01-web-security" / "2026-06-01_TargetAuthor_demo"
        purged_dir.mkdir(parents=True, exist_ok=True)
        (purged_dir / "index.md").write_text(
            dump_frontmatter(
                {
                    "title": "待清理文章",
                    "author": "TargetAuthor",
                    "source_url": "https://optout-target.example.top/posts/1",
                    "published_at": "2026-06-01",
                    "archived_at": "2026-12-28",
                    "category": "01-web-security",
                    "tags": [],
                },
                "正文\n",
            ),
            encoding="utf-8",
        )

        removed = enforce_blog_opt_out("optout-target.example.top", "作者要求移除", repo_root=self.tmp_dir)
        self.assertEqual(len(removed), 1)
        self.assertFalse(purged_dir.exists())

        updated_text = blogs_yml.read_text(encoding="utf-8")
        self.assertIn("  - domain: keep.example.top", updated_text)
        self.assertIn("  - domain: optout-target.example.top", updated_text)
        self.assertIn("      - Web安全", updated_text)
        self.assertIn("allow_archive: false", updated_text)
        self.assertNotRegex(updated_text, r"(?m)^- domain:")

        errors, _ = validate_repo(self.tmp_dir)
        self.assertEqual(errors, [])

    def test_stub_and_functional_page_rejection_and_legitimate_about_cve(self) -> None:
        reject_cases = [
            ("普通文章标题", "https://example.top/404", "足够长的正文内容" * 10),
            ("Redirecting to: /404/", "https://example.top/old", "足够长的正文内容" * 10),
            ("#", "https://example.top/randomacg", "足够长的正文内容" * 10),
            ("歌单", "https://example.top/life/music/", "足够长的正文内容" * 10),
            ("Web 分类", "https://example.top/blog/index.php/category/web", "足够长的正文内容" * 10),
            ("归档 - w1ndys 的博客", "https://example.top/archives-page", "足够长的正文内容" * 10),
        ]
        for title, url, body in reject_cases:
            with self.subTest(title=title, url=url):
                self.assertTrue(bool(_detect_stub_or_functional_page(title, url, body)))

        stub_routes = {
            "https://stub.example.top/404": "<html><head><title>404 Not Found</title></head><body><div class='post-content'><p>页面未找到，自动跳转或返回首页查看更多文章内容。</p></div></body></html>",
            "https://stub.example.top/redirect": "<html><head><title>Redirecting to: /404/</title></head><body><div class='post-content'><p>Redirecting to /404/ please wait a moment while loading.</p></div></body></html>",
            "https://stub.example.top/randomacg": "<html><head><title>#</title></head><body><div class='post-content'><p>随机二次元图片展示页，包含较长占位说明文本以测试标题拦截逻辑。</p></div></body></html>",
            "https://stub.example.top/life/music/": "<html><head><title>我的歌单</title></head><body><div class='post-content'><p>个人日常歌单分享页面，记录平常听的一些纯音乐与摇滚曲目。</p></div></body></html>",
            "https://stub.example.top/blog/index.php/category/web": "<html><head><title>Web 分类</title></head><body><div class='post-content'><p>Typecho 分类列表页，展示该分类下的历史文章摘要与链接。</p></div></body></html>",
            "https://stub.example.top/w1ndys-archive": "<html><head><title>归档 - w1ndys 的博客</title></head><body><div class='post-content'><p>历史文章归档时间轴页面，列出所有年份与月份下的文章标题。</p></div></body></html>",
            "https://stub.example.top/posts/about-cve-2026-1234/": (
                "<!DOCTYPE html><html lang='zh-CN'><head><title>关于 CVE-2026-1234 的分析</title>"
                "<meta name='author' content='StubTester'><meta property='article:published_time' content='2026-06-25T10:00:00+08:00'>"
                "</head><body><article class='post-content'>"
                "<p>本文详细分析 CVE-2026-1234 远程代码执行漏洞的触发路径、补丁绕过点与安全修复建议，仅供安全学习研究。</p>"
                "<div class='post-copyright'>未经授权，禁止转载</div>"
                "</article></body></html>"
            ),
        }

        def _handler(request: httpx.Request) -> httpx.Response:
            html_doc = stub_routes.get(str(request.url), "")
            return httpx.Response(200, text=html_doc, headers={"content-type": "text/html; charset=utf-8"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            for bad_url in (
                "https://stub.example.top/404",
                "https://stub.example.top/redirect",
                "https://stub.example.top/randomacg",
                "https://stub.example.top/life/music/",
                "https://stub.example.top/blog/index.php/category/web",
                "https://stub.example.top/w1ndys-archive",
            ):
                with self.subTest(bad_url=bad_url):
                    with self.assertRaises(CollectError):
                        collect_one(bad_url, repo_root=self.tmp_dir, http_client=client)

            res = collect_one(
                "https://stub.example.top/posts/about-cve-2026-1234/",
                category="01-web-security",
                repo_root=self.tmp_dir,
                http_client=client,
            )
            self.assertEqual(res["title"], "关于 CVE-2026-1234 的分析")
            self.assertTrue(Path(res["index_path"]).exists())

    def test_index_md_max_bytes_guard_cleans_up_bundle(self) -> None:
        self.assertEqual(MAX_INDEX_MD_BYTES, 44_500_000)

        def _handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, text=SAMPLE_POST_HTML, headers={"content-type": "text/html; charset=utf-8"})

        with (
            httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client,
            mock.patch.object(collect_mod, "MAX_INDEX_MD_BYTES", 100),
        ):
            with self.assertRaises(CollectError) as ctx:
                collect_one(
                    "https://alice-sec.example.org/2026/06/28/too-big-md/",
                    category="01-web-security",
                    repo_root=self.tmp_dir,
                    http_client=client,
                )
        self.assertIn("上限", str(ctx.exception))
        self.assertEqual(list((self.tmp_dir / "articles").glob("*/*")), [])

    def test_cjk_adjacent_secret_detection_and_redaction(self) -> None:
        cjk_ltai = "直接搜索就能看见" + "LTAI" + "5tAbCdEfGhIjKlMnOpQr"
        cjk_ghp_short = "密钥" + "ghp_" + "1234567890abcdefghijklmnop"
        cjk_ghp_full = "密钥" + "ghp_" + "1234567890abcdefghijklmnopqrstuvwxyz"

        self.assertTrue(scan_push_protection_secrets(cjk_ltai))
        self.assertTrue(scan_push_protection_secrets(cjk_ghp_short))
        self.assertTrue(scan_push_protection_secrets(cjk_ghp_full))

        redacted_ltai = redact_push_protection_secrets(cjk_ltai)
        self.assertEqual(redacted_ltai, "直接搜索就能看见[REDACTED_ALIBABA_ACCESS_KEY]")
        self.assertEqual(scan_push_protection_secrets(redacted_ltai), [])

        redacted_ghp = redact_push_protection_secrets(cjk_ghp_full)
        self.assertEqual(redacted_ghp, "密钥[REDACTED_GITHUB_TOKEN]")
        self.assertEqual(scan_push_protection_secrets(redacted_ghp), [])

        html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>中文紧邻密钥测试 {cjk_ltai}</title>
  <meta name="author" content="AliceSec">
  <meta property="article:published_time" content="2026-06-29T10:00:00+08:00">
</head>
<body>
  <div class="post-content">
    <p>测试紧贴中文字符的密钥：{cjk_ltai} 以及 {cjk_ghp_full}，应完整脱敏而不漏网。</p>
  </div>
</body>
</html>
"""

        def _handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, text=html_doc, headers={"content-type": "text/html; charset=utf-8"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            res = collect_one(
                "https://alice-sec.example.org/2026/06/29/cjk-secret/",
                category="01-web-security",
                repo_root=self.tmp_dir,
                http_client=client,
            )
        written = Path(res["index_path"]).read_text(encoding="utf-8")
        self.assertEqual(scan_push_protection_secrets(written), [])
        self.assertIn("直接搜索就能看见[REDACTED_ALIBABA_ACCESS_KEY]", written)
        self.assertIn("密钥[REDACTED_GITHUB_TOKEN]", written)

    def test_gate2_functional_paths_rejected_and_dated_post_allowed(self) -> None:
        rejected_paths = (
            "/2022/02",
            "/2025/12/",
            "/atom",
            "/box/nav/index.html",
            "/box/animation/index.html",
            "/page/friends",
            "/page/atom",
            "/sponsor",
            "/now",
            "/works",
            "/page/cc",
            "/page/tools/MD5_BCrypt.html",
        )
        for p in rejected_paths:
            with self.subTest(path=p):
                self.assertTrue(
                    bool(_detect_stub_or_functional_page("普通标题", f"https://gate2.example.top{p}", "正文" * 30))
                )

        self.assertEqual(
            _detect_stub_or_functional_page(
                "CVE 漏洞复现",
                "https://gate2.example.top/2022/02/my-cve-writeup/",
                "本文详细复现 CVE 漏洞原理与利用链过程。",
            ),
            "",
        )

        post_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>CVE-2022-0001 漏洞分析</title>
  <meta name="author" content="Gate2Sec">
  <meta property="article:published_time" content="2022-02-15T10:00:00+08:00">
</head>
<body>
  <article class="post-content">
    <p>这是一篇真实的日期归档路径下的安全漏洞分析与复现文章，详细记录了漏洞触发条件、利用链构造思路与修复建议。</p>
  </article>
</body>
</html>
"""

        def _handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, text=post_html, headers={"content-type": "text/html; charset=utf-8"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            for p in rejected_paths:
                with self.subTest(collect_path=p):
                    with self.assertRaises(CollectError):
                        collect_one(
                            f"https://gate2.example.top{p}",
                            repo_root=self.tmp_dir,
                            http_client=client,
                        )

            res = collect_one(
                "https://gate2.example.top/2022/02/my-cve-writeup/",
                category="01-web-security",
                repo_root=self.tmp_dir,
                http_client=client,
            )
            self.assertEqual(res["title"], "CVE-2022-0001 漏洞分析")
            self.assertTrue(Path(res["index_path"]).exists())


class TestImageCompressionAndRecompress(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="sec-blogs-img-"))
        shutil.copytree(REPO_ROOT / "config", self.tmp_dir / "config")
        (self.tmp_dir / "articles").mkdir()
        (self.tmp_dir / "indexes").mkdir()
        shutil.copy(REPO_ROOT / "README.md", self.tmp_dir / "README.md")

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    @staticmethod
    def _make_noisy_image(width: int, height: int, fmt: str, **save_kwargs) -> bytes:
        # High-entropy deterministic RGB noise so original PNG/lossless WebP is genuinely oversized
        raw = random.Random(42).randbytes(width * height * 3)
        img = Image.frombytes("RGB", (width, height), raw)
        buf = io.BytesIO()
        img.save(buf, format=fmt, **save_kwargs)
        return buf.getvalue()

    def test_constants_and_downscale_wide_image_to_1080(self) -> None:
        self.assertEqual(MAX_IMAGE_WIDTH, 1080)
        self.assertEqual(WEBP_QUALITY, 65)

        wide_png = self._make_noisy_image(2000, 1000, "PNG")

        def _handler(request: httpx.Request) -> httpx.Response:
            if request.url.path.endswith(".png"):
                return httpx.Response(200, content=wide_png, headers={"content-type": "image/png"})
            return httpx.Response(200, text=SAMPLE_POST_HTML, headers={"content-type": "text/html; charset=utf-8"})

        with httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True) as client:
            res = collect_one(
                "https://alice-sec.example.org/2026/06/20/wide-img/",
                category="01-web-security",
                compress_webp=True,
                repo_root=self.tmp_dir,
                http_client=client,
            )

        webp_path = Path(res["index_path"]).parent / "images" / "01.webp"
        self.assertTrue(webp_path.exists())
        with Image.open(webp_path) as im:
            self.assertEqual(im.format, "WEBP")
            self.assertEqual(im.width, 1080)
            self.assertEqual(im.height, 540)

    def test_recompress_articles_images_updates_bundle_and_preserves_frontmatter(self) -> None:
        bundle_dir = self.tmp_dir / "articles" / "01-web-security" / "2026-06-21_Tester_big-bundle"
        images_dir = bundle_dir / "images"
        images_dir.mkdir(parents=True, exist_ok=True)

        big_png = self._make_noisy_image(2000, 1000, "PNG")
        big_webp = self._make_noisy_image(2400, 1200, "WEBP", quality=100, lossless=True)
        png_path = images_dir / "01.png"
        webp_path = images_dir / "02.webp"
        png_path.write_bytes(big_png)
        webp_path.write_bytes(big_webp)

        orig_meta = {
            "title": "图片二次压缩测试",
            "author": "Tester",
            "blog_name": "Tester Blog",
            "blog_url": "https://tester.example.top/",
            "source_url": "https://tester.example.top/posts/big-bundle",
            "published_at": "2026-06-21",
            "archived_at": "2026-12-28",
            "category": "01-web-security",
            "tags": ["Web安全", "图片压缩"],
            "summary": "验证 recompress_articles_images 不会破坏 frontmatter。",
        }
        orig_body = (
            "正文开始。\n\n"
            "![截图一](./images/01.png)\n\n"
            "![截图二](./images/02.webp)\n"
        )
        index_path = bundle_dir / "index.md"
        index_path.write_text(dump_frontmatter(orig_meta, orig_body), encoding="utf-8")

        recompress_articles_images(self.tmp_dir / "articles")

        new_webp_1 = images_dir / "01.webp"
        self.assertTrue(new_webp_1.exists())
        self.assertFalse(png_path.exists())
        self.assertLess(new_webp_1.stat().st_size, len(big_png))
        with Image.open(new_webp_1) as im1:
            self.assertEqual(im1.format, "WEBP")
            self.assertEqual(im1.width, 1080)

        self.assertTrue(webp_path.exists())
        self.assertLess(webp_path.stat().st_size, len(big_webp))
        with Image.open(webp_path) as im2:
            self.assertEqual(im2.format, "WEBP")
            self.assertEqual(im2.width, 1080)

        parsed_meta, parsed_body = parse_frontmatter(index_path.read_text(encoding="utf-8"))
        self.assertEqual(parsed_meta, orig_meta)
        self.assertIn("./images/01.webp", parsed_body)
        self.assertNotIn("./images/01.png", parsed_body)
        self.assertIn("./images/02.webp", parsed_body)

        errors, warnings = validate_repo(self.tmp_dir)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_rewrite_markdown_images_edge_cases(self) -> None:
        url_map = {
            "https://img.example.com/a/图片(1).png": "./images/01.webp",
            "https://img.example.com/屏幕截图 2024-12-20 231606.png": "./images/02.webp",
            "https://img.example.com/a/b(2).png": "./images/03.webp",
            "https://img.example.com/titled.png": "./images/04.webp",
            "https://img.example.com/hailuo.png": "./images/05.webp",
        }
        md = (
            "![p1](https://img.example.com/a/图片(1).png)\n"
            "![p2](https://img.example.com/屏幕截图 2024-12-20 231606.png)\n"
            "![p3](<https://img.example.com/a/b(2).png>)\n"
            '![p4](https://img.example.com/titled.png "my title")\n'
            r"![\[海螺\] img](https://img.example.com/hailuo.png)" + "\n"
            "![keep](https://img.example.com/keep.png)\n"
        )
        rewritten = rewrite_markdown_images(md, url_map)
        self.assertIn("![p1](./images/01.webp)", rewritten)
        self.assertIn("![p2](./images/02.webp)", rewritten)
        self.assertIn("![p3](./images/03.webp)", rewritten)
        self.assertIn('![p4](./images/04.webp "my title")', rewritten)
        self.assertIn(r"![\[海螺\] img](./images/05.webp)", rewritten)
        self.assertIn("![keep](https://img.example.com/keep.png)", rewritten)

    def test_saved_image_max_bytes_guard(self) -> None:
        self.assertEqual(MAX_SAVED_IMAGE_BYTES, 44_500_000)
        png_data = self._make_noisy_image(600, 300, "PNG")
        images_dir = self.tmp_dir / "img_guard_test"
        with mock.patch.object(image_handler_mod, "MAX_SAVED_IMAGE_BYTES", 128):
            with self.assertRaises(ValueError):
                _save_image_bytes(
                    data=png_data,
                    content_type="image/png",
                    url="https://example.org/big.png",
                    images_dir=images_dir,
                    index=1,
                    compress_webp=False,
                )
        self.assertFalse((images_dir / "01.png").exists())


if __name__ == "__main__":
    unittest.main()
