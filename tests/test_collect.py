"""Offline end-to-end tests for collection, WebP compression, blocklist, and deduplication."""

from __future__ import annotations

import io
import shutil
import tempfile
import unittest
from pathlib import Path

import httpx
from PIL import Image

from scripts.collect import CollectError, collect_one
from scripts.common import REPO_ROOT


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

        # Verify image was downscaled to <= 1920 width and saved as WEBP
        webp_path = index_path.parent / "images" / "01.webp"
        self.assertTrue(webp_path.exists())
        with Image.open(webp_path) as im:
            self.assertEqual(im.format, "WEBP")
            self.assertLessEqual(im.width, 1920)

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


if __name__ == "__main__":
    unittest.main()
