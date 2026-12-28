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
from scripts.collect import (
    BlockedDomainError,
    CollectError,
    DuplicateArticleError,
    NonReprintError,
    RepoBudgetError,
    collect_one,
)
from scripts.common import REPO_ROOT, dump_frontmatter, parse_frontmatter
from scripts.image_handler import (
    MAX_IMAGE_WIDTH,
    WEBP_QUALITY,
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


if __name__ == "__main__":
    unittest.main()
