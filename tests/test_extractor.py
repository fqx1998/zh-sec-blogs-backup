"""Unit tests for personal blog HTML extraction (Hexo Fluid, Hugo FixIt, Hugo PaperMod, Hexo Cactus)."""

from __future__ import annotations

import unittest

from scripts.extractor import detect_reprint_prohibition, extract_article

HEXO_FLUID_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>RuoYi&lt;=4.8.2后台代码执行 - Infernity&#39;s Blog</title>
  <meta name="author" content="Infernity">
  <meta property="og:title" content="RuoYi&lt;=4.8.2后台代码执行">
  <meta property="og:site_name" content="Infernity&#39;s Blog">
  <meta property="article:published_time" content="2026-05-13T09:31:26.000Z">
  <meta property="article:tag" content="JAVA">
  <meta property="article:tag" content="代码审计">
  <meta name="description" content="分析 RuoYi 4.8.2 后台定时任务代码执行漏洞的触发路径。">
</head>
<body>
  <article class="post-content mx-auto">
    <div class="markdown-body">
      <h2 id="环境搭建"><a href="#环境搭建" class="headerlink" title="环境搭建"></a>环境搭建</h2>
      <p>克隆代码仓库并执行测试：</p>
      <figure class="highlight java">
        <table><tr>
          <td class="gutter"><pre><span class="line">1</span><br><span class="line">2</span><br></pre></td>
          <td class="code"><pre><code class="hljs java">String cmd = "whoami";<br>Runtime.getRuntime().exec(cmd);<br></code></pre></td>
        </tr></table>
      </figure>
      <p><img src="/./img/ruoyi/poc.png" srcset="/img/loading.gif" lazyload alt="poc"></p>
      <div class="post-copyright">版权挂件噪音</div>
    </div>
  </article>
</body>
</html>
"""

HUGO_FIXIT_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>CTF-Misc Guide - Lunatic BLOG</title>
  <meta name="author" content="Lunatic">
  <meta property="og:site_name" content="Lunatic BLOG">
  <meta property="og:title" content="CTF-Misc Guide">
  <meta property="article:published_time" content="2026-04-01T09:10:17+08:00">
  <meta property="article:tag" content="Misc">
</head>
<body>
  <article>
    <div class="details-content toc-content" id="toc-content-static">目录噪音</div>
    <div class="content" id="content">
      <h2>隐写分析</h2>
      <p>利用 Python 提取隐写数据，下面是示例代码与说明文字，确保正文长度足够触发主容器识别。</p>
      <div class="code-block">
        <div class="code-header"><span class="code-title">python</span><button class="copy-btn">Copy</button></div>
        <div class="highlight"><div class="chroma"><table class="lntable"><tr>
          <td class="lntd"><pre class="chroma"><code><span class="lnt">1</span><span class="lnt">2</span></code></pre></td>
          <td class="lntd"><pre class="chroma"><code class="language-python" data-lang="python"><span class="line"><span class="cl">import base64</span></span><span class="line"><span class="cl">print(base64.b64decode(b"ZmxhZw=="))</span></span></code></pre></td>
        </tr></table></div></div>
      </div>
      <p><img loading="lazy" data-src="/posts/1ad9200/imgs/demo.png" src="/img/placeholder.gif" alt="demo"></p>
    </div>
  </article>
</body>
</html>
"""

HUGO_PAPERMOD_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>Docker逃逸学习</title>
  <meta name="author" content="Me">
  <meta property="og:site_name" content="root@wanth3f1ag">
  <meta property="og:title" content="Docker逃逸学习">
  <meta property="article:published_time" content="2026-05-28T20:27:36+08:00">
  <meta property="article:tag" content="Docker逃逸, 容器安全">
</head>
<body>
  <div class="post-content md-content">
    <h2>判断容器环境</h2>
    <p>首先检查根目录下的 .dockerenv 文件以及 cgroup 信息，判断是否处于容器隔离环境中，确认后续逃逸思路与利用面。</p>
    <div class="highlight"><pre tabindex="0" class="chroma"><code class="language-bash" data-lang="bash"><span class="line"><span class="cl">ls -la /.dockerenv
</span></span><span class="line"><span class="cl">cat /proc/1/cgroup
</span></span></code></pre></div>
  </div>
</body>
</html>
"""


class TestExtractor(unittest.TestCase):
    def test_hexo_fluid_code_and_lazy_image(self) -> None:
        blogs = [{"domain": "infernity.top", "author": "Infernity", "blog_name": "Infernity's Blog"}]
        res = extract_article(HEXO_FLUID_HTML, "https://infernity.top/2026/05/13/RuoYi4-8-2/", blogs)

        self.assertEqual(res.title, "RuoYi<=4.8.2后台代码执行")
        self.assertEqual(res.author, "Infernity")
        self.assertEqual(res.published_at, "2026-05-13")
        self.assertIn("JAVA", res.tags)
        self.assertIn("```java", res.markdown_body)
        self.assertIn('String cmd = "whoami";\nRuntime.getRuntime().exec(cmd);', res.markdown_body)
        # Gutter line numbers and copyright noise must be stripped
        self.assertNotIn("版权挂件噪音", res.markdown_body)
        self.assertNotIn("loading.gif", res.markdown_body)
        self.assertEqual(res.image_urls, ["https://infernity.top/img/ruoyi/poc.png"])

    def test_hugo_fixit_lntable_and_data_src(self) -> None:
        res = extract_article(HUGO_FIXIT_HTML, "https://goodlunatic.github.io/posts/1ad9200/")

        self.assertEqual(res.title, "CTF-Misc Guide")
        self.assertEqual(res.published_at, "2026-04-01")
        self.assertIn("```python", res.markdown_body)
        self.assertIn("import base64\nprint(base64.b64decode(b\"ZmxhZw==\"))", res.markdown_body)
        self.assertNotIn("目录噪音", res.markdown_body)
        self.assertEqual(res.image_urls, ["https://goodlunatic.github.io/posts/1ad9200/imgs/demo.png"])

    def test_hugo_papermod_generic_author_override_and_tags_split(self) -> None:
        blogs = [{"domain": "wanth3f1ag.top", "author": "wanth3f1ag", "blog_name": "root@wanth3f1ag"}]
        res = extract_article(HUGO_PAPERMOD_HTML, "https://wanth3f1ag.top/posts/docker/", blogs)

        # Generic "Me" must be overridden by blogs.yml profile
        self.assertEqual(res.author, "wanth3f1ag")
        self.assertEqual(res.tags, ["Docker逃逸", "容器安全"])
        self.assertIn("```bash", res.markdown_body)
        self.assertIn("ls -la /.dockerenv\ncat /proc/1/cgroup", res.markdown_body)

    def test_tags_from_href_tag_slugs(self) -> None:
        html = """<!DOCTYPE html>
<html lang="zh-CN">
<head><title>ASP.NET 序列化分析</title></head>
<body>
<article><p>本文分析 ASP.NET 序列化链的构造方式与利用过程，包含详细代码示例与调试步骤说明。</p></article>
<nav class="tag-list">
  <ul>
    <li><a href="/tags">Tags</a></li>
    <li><a href="/tags/dotnet/">dotnet</a></li>
    <li><a href="/tags/deserialization/">Deserialization</a></li>
    <li><a href="/tags/bypass/">Bypass</a></li>
  </ul>
</nav>
</body>
</html>"""
        res = extract_article(html, "https://example.top/posts/serial/", [])
        self.assertEqual(res.tags, ["dotnet", "Deserialization", "Bypass"])

    def test_detect_reprint_prohibition_cases(self) -> None:
        cases = [
            (
                "meta robots noarchive",
                '<html><head><meta name="robots" content="noindex, noarchive"></head><body><p>正文</p></body></html>',
                True,
            ),
            (
                "simplified post-copyright",
                '<html><body><article><p>正文内容</p><div class="post-copyright">未经授权，严禁转载</div></article></body></html>',
                True,
            ),
            (
                "traditional footer",
                '<html><body><footer><p>本站原創技術文章，嚴禁轉載與任何形式鏡像。</p></footer></body></html>',
                True,
            ),
            (
                "copyright-info simplified",
                '<html><body><div class="copyright-info">版权声明：本文禁止任何形式的转载或归档。</div></body></html>',
                True,
            ),
            (
                "negation fei-bing-jinzhi",
                '<html><body><div class="post-copyright">说明：本文并非禁止转载，欢迎分享交流。</div></body></html>',
                False,
            ),
            (
                "negation bu-jinzhi",
                '<html><body><footer>本文不禁止转载，只需注明作者与出处。</footer></body></html>',
                False,
            ),
            (
                "permissive cc-by-nc-sa",
                '<html><body><div class="post-copyright">采用 CC BY-NC-SA 4.0 协议，禁止商业转载，非商业转载请注明出处。</div></body></html>',
                False,
            ),
            (
                "permissive non-commercial",
                '<html><body><footer>禁止用于商业用途，允许转载，转载请保留原文链接。</footer></body></html>',
                False,
            ),
            (
                "code block false positive avoidance",
                '<html><body><article><p>分析爬虫协议：</p><code>禁止转载</code><pre>未经授权，严禁转载</pre></article></body></html>',
                False,
            ),
        ]
        for label, html_doc, expected in cases:
            with self.subTest(label=label):
                prohibited, reason = detect_reprint_prohibition(html_doc)
                self.assertEqual(prohibited, expected)
                if expected:
                    self.assertTrue(bool(reason))
                else:
                    self.assertEqual(reason, "")

    def test_jsonld_date_published_and_lazy_image_fallbacks(self) -> None:
        html_doc = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>JSON-LD 与懒加载图片测试</title>
  <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "BlogPosting",
      "headline": "JSON-LD 与懒加载图片测试",
      "datePublished": "2026-07-15T14:20:00+08:00"
    }
  </script>
</head>
<body>
  <article class="post-content">
    <p>这是一篇用于验证 JSON-LD 发布时间回退与多种懒加载图片属性解析逻辑的安全技术文章，正文长度充足。</p>
    <p><img data-lazyload="/img/lazy1.png" src="/img/loading.gif" alt="lazy1"></p>
    <p><img data-echo="https://cdn.example.top/echo.webp" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="echo"></p>
    <picture>
      <source srcset="/img/pic.webp 1x, /img/pic2x.webp 2x">
      <img src="/img/placeholder.gif" alt="pic">
    </picture>
  </article>
</body>
</html>
"""
        res = extract_article(html_doc, "https://example.top/posts/vuln-note/")
        self.assertEqual(res.published_at, "2026-07-15")
        self.assertEqual(
            res.image_urls,
            [
                "https://example.top/img/lazy1.png",
                "https://cdn.example.top/echo.webp",
                "https://example.top/img/pic.webp",
            ],
        )

    def test_title_rejects_site_name_og_title_and_extracts_ym_url_and_post_time(self) -> None:
        html_ym = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>SecSite</title>
  <meta property="og:site_name" content="SecSite">
  <meta property="og:title" content="SecSite">
</head>
<body>
  <article class="post-content">
    <h1 class="post-title">真正的文章标题</h1>
    <p>这是一篇用于验证 og:title 与 og:site_name 相同时回退到 h1.post-title，且从 URL 年月提取发布日期的测试文章。</p>
  </article>
</body>
</html>
"""
        res_ym = extract_article(html_ym, "https://example.top/post/2018/07/my-article/")
        self.assertEqual(res_ym.title, "真正的文章标题")
        self.assertEqual(res_ym.published_at, "2018-07-01")

        html_post_time = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>Post-Time 日期提取测试</title>
</head>
<body>
  <header class="post-header">
    <span class="post-time">2025-11-09</span>
  </header>
  <article class="post-content">
    <p>这是一篇仅在可见 .post-time 元素中提供发布日期的安全文章，确保无 meta/JSON-LD/URL 日期时也能正确提取。</p>
  </article>
</body>
</html>
"""
        res_pt = extract_article(html_post_time, "https://example.top/posts/post-time-demo/")
        self.assertEqual(res_pt.published_at, "2025-11-09")

    def test_su18_and_kingkk_preserve_body_h1_headings(self) -> None:
        su18_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>[旧文归档] FRP 内网穿透 | 素十八</title>
  <meta name="author" content="su18">
</head>
<body>
  <header><h1 class="site-title">素十八</h1></header>
  <main>
    <article class="post">
      <h2 class="post-title">[旧文归档] FRP 内网穿透</h2>
      <div class="post-info"><span>2019-08-14</span></div>
      <div class="post-content">
        <h1 id="一-前言">一、前言</h1>
        <p>本文介绍 FRP 内网穿透的常见配置方式与渗透测试场景下的代理转发实战。</p>
      </div>
    </article>
  </main>
</body>
</html>
"""
        su18_blogs = [{"domain": "su18.org", "author": "su18", "blog_name": "素十八"}]
        res_su18 = extract_article(su18_html, "https://su18.org/post/frp/", su18_blogs)
        self.assertEqual(res_su18.title, "[旧文归档] FRP 内网穿透")
        self.assertEqual(res_su18.published_at, "2019-08-14")
        self.assertIn("# 一、前言", res_su18.markdown_body)

        kingkk_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>Java 代码审计入门技巧 | Kingkk&#39;s Blog</title>
</head>
<body>
  <article class="post-content">
    <h1>前言</h1>
    <p>记录常见 Java Web 应用代码审计入口定位与危险函数排查思路。</p>
  </article>
</body>
</html>
"""
        res_kk = extract_article(kingkk_html, "https://kingkk.com/2020/03/java-audit/")
        self.assertEqual(res_kk.title, "Java 代码审计入门技巧")
        self.assertIn("# 前言", res_kk.markdown_body)

    def test_title_right_suffix_stripping_and_fup1p1_spaceless_og_title(self) -> None:
        html_hyphen = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>A - B - SecNotes Blog</title>
</head>
<body>
  <div class="post-content">
    <p>测试标题内部包含连字符时右侧站点名剥离不会误切正文标题中的连字符部分。</p>
  </div>
</body>
</html>
"""
        res_hyphen = extract_article(html_hyphen, "https://secnotes.example.top/posts/1/")
        self.assertEqual(res_hyphen.title, "A - B")

        fup_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <title>某框架反序列化漏洞分析 - Fup1p1 &#39;s Blog</title>
  <meta property="og:title" content="某框架反序列化漏洞分析-Fup1p1 &#39;s Blog">
</head>
<body>
  <div class="post-content">
    <p>验证 Halo 主题 og:title 无空格连字符站点名后缀在提供 profile 时能被正确剥离。</p>
  </div>
</body>
</html>
"""
        fup_blogs = [{"domain": "fup1p1.cn", "author": "Fup1p1", "blog_name": "Fup1p1 's Blog-null"}]
        res_fup = extract_article(fup_html, "https://www.fup1p1.cn/archives/vuln-1", fup_blogs)
        self.assertEqual(res_fup.title, "某框架反序列化漏洞分析")


if __name__ == "__main__":
    unittest.main()
