"""Unit tests for personal blog HTML extraction (Hexo Fluid, Hugo FixIt, Hugo PaperMod, Hexo Cactus)."""

from __future__ import annotations

import unittest

from scripts.extractor import extract_article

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


if __name__ == "__main__":
    unittest.main()
