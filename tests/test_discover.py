"""Offline unit tests for blog article discovery, friend-link crawling, and candidate evaluation."""

from __future__ import annotations

import unittest

import httpx

from scripts.common import load_blocklist
from scripts.discover import (
    BlogEvaluation,
    DiscoveryResult,
    FriendLinkCandidate,
    _is_excluded_article_url,
    discover_blog_articles,
    discover_friend_links,
    evaluate_blog_candidate,
)


def _mock_client(routes: dict[str, httpx.Response | Exception]) -> httpx.Client:
    def _handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if url in routes:
            target = routes[url]
            if isinstance(target, Exception):
                raise target
            return target
        return httpx.Response(404, text="Not Found")

    return httpx.Client(transport=httpx.MockTransport(_handler), follow_redirects=True)


class TestDiscoverArticles(unittest.TestCase):
    def test_rss_atom_same_domain_and_dedup(self) -> None:
        base = "https://secblog.example.top"
        routes = {
            f"{base}/": httpx.Response(
                200,
                text="""<!DOCTYPE html><html><head>
                <title>SecBlog</title>
                <link rel="alternate" type="application/atom+xml" href="/atom.xml">
                </head><body><p>欢迎来到独立安全博客</p></body></html>""",
                headers={"content-type": "text/html"},
            ),
            f"{base}/index.xml": httpx.Response(
                200,
                text="""<?xml version="1.0" encoding="utf-8"?>
                <rss version="2.0"><channel><title>SecBlog</title>
                <item><link>https://secblog.example.top/posts/rss-1/</link></item>
                <item><link>https://external.example.com/ad</link></item>
                <item><link>https://xz.aliyun.com/t/999</link></item>
                </channel></rss>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base}/atom.xml": httpx.Response(
                200,
                text="""<?xml version="1.0" encoding="utf-8"?>
                <feed xmlns="http://www.w3.org/2005/Atom">
                  <entry><link rel="alternate" href="https://secblog.example.top/posts/atom-1/"/></entry>
                  <entry><link rel="alternate" href="https://www.secblog.example.top/posts/rss-1"/></entry>
                </feed>""",
                headers={"content-type": "application/atom+xml"},
            ),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertIsInstance(res, DiscoveryResult)
        self.assertEqual(res.domain, "secblog.example.top")
        self.assertFalse(res.reprint_prohibited)
        self.assertEqual(
            set(res.article_urls),
            {
                "https://secblog.example.top/posts/rss-1",
                "https://secblog.example.top/posts/atom-1",
            },
        )
        self.assertTrue(len(res.feeds_checked) >= 2)

    def test_nested_sitemapindex(self) -> None:
        base = "https://mapblog.example.top"
        routes = {
            f"{base}/": httpx.Response(200, text="<html><body><p>Blog</p></body></html>"),
            f"{base}/robots.txt": httpx.Response(
                200,
                text=f"User-agent: *\nSitemap: {base}/sitemap_index.xml\n",
            ),
            f"{base}/sitemap_index.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <sitemap><loc>{base}/post-sitemap.xml</loc></sitemap>
                </sitemapindex>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base}/post-sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base}/2026/05/01/sqli-notes/</loc></url>
                  <url><loc>{base}/tags/web/</loc></url>
                  <url><loc>{base}/assets/logo.png</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertEqual(res.article_urls, [f"{base}/2026/05/01/sqli-notes"])
        self.assertTrue(any("post-sitemap.xml" in s for s in res.sitemaps_checked))

    def test_html_archives_pagination_and_typecho_preservation(self) -> None:
        base = "https://typecho.example.top"
        routes = {
            f"{base}/": httpx.Response(
                200,
                text='<html><body><a href="/archives/">归档</a></body></html>',
            ),
            f"{base}/archives/": httpx.Response(
                200,
                text="""<html><body>
                <article><h2 class="post-title"><a href="/archives/123/">SQL注入分析</a></h2></article>
                <article><h2 class="post-title"><a href="/archives/456.html">SSRF绕过</a></h2></article>
                <div class="archive-item"><a href="/pages/about">关于页面文章</a></div>
                <a href="/archives/2026/">2026归档</a>
                <a href="/category/web/">Web分类</a>
                <div class="pagination"><a rel="next" href="/archives/page/2/">下一页</a></div>
                </body></html>""",
            ),
            f"{base}/archives/page/2/": httpx.Response(
                200,
                text="""<html><body>
                <article><h2 class="post-title"><a href="/archives/789/">内网渗透笔记</a></h2></article>
                </body></html>""",
            ),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/archives/", client=client, delay=0.0)

        self.assertEqual(
            set(res.article_urls),
            {
                f"{base}/archives/123",
                f"{base}/archives/456.html",
                f"{base}/pages/about",
                f"{base}/archives/789",
            },
        )
        self.assertNotIn(f"{base}/archives", res.article_urls)
        self.assertNotIn(f"{base}/archives/page/2", res.article_urls)
        self.assertNotIn(f"{base}/archives/2026", res.article_urls)
        self.assertNotIn(f"{base}/category/web", res.article_urls)

    def test_subpath_blog_and_unreachable_recording(self) -> None:
        base = "https://user.github.io/blog"
        routes = {
            f"{base}/": httpx.Response(
                200,
                text="""<html><head>
                <link rel="alternate" type="application/rss+xml" href="/blog/index.xml">
                </head><body><a href="/blog/archives/">Archive</a></body></html>""",
            ),
            f"{base}/index.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0"?>
                <rss version="2.0"><channel>
                <item><link>{base}/posts/subpath-post-1/</link></item>
                </channel></rss>""",
            ),
            f"{base}/archives/": httpx.Response(
                200,
                text="""<html><body>
                <a class="post-link" href="/blog/posts/subpath-post-2/">Post 2</a>
                <a rel="next" href="/blog/archives/page/2/">Next</a>
                </body></html>""",
            ),
            f"{base}/archives/page/2/": httpx.Response(500, text="Server Error"),
            "https://user.github.io/rss.xml": httpx.ConnectError("connection refused"),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertEqual(
            set(res.article_urls),
            {
                f"{base}/posts/subpath-post-1",
                f"{base}/posts/subpath-post-2",
            },
        )
        self.assertTrue(
            any("archives/page/2" in u for u, _ in res.unreachable),
            f"Expected failing page/2 in unreachable, got {res.unreachable}",
        )

    def test_blog_wide_reprint_prohibition(self) -> None:
        base = "https://noarchive.example.top"
        routes = {
            f"{base}/": httpx.Response(
                200,
                text='<html><body><div class="copyright-info">全站文章未经授权，严禁转载</div></body></html>',
            ),
        }
        with _mock_client(routes) as client:
            res_strict = discover_blog_articles(
                f"{base}/", client=client, delay=0.0, respect_reprint=True
            )
            res_default = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertTrue(res_strict.reprint_prohibited)
        self.assertTrue(bool(res_strict.reprint_reason))
        self.assertFalse(res_default.reprint_prohibited)

    def test_excludes_collections_taxonomy_pages(self) -> None:
        base = "https://fixit.example.top"
        routes = {
            f"{base}/": httpx.Response(200, text="<html><body><p>FixIt Blog</p></body></html>"),
            f"{base}/sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base}/posts/real-article/</loc></url>
                  <url><loc>{base}/collections/</loc></url>
                  <url><loc>{base}/collections/ctf-misc/</loc></url>
                  <url><loc>{base}/collections/ctf-misc/page/2/</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base}/posts/": httpx.Response(
                200,
                text="""<html><body>
                <article><a href="/posts/real-article/">Real Article</a></article>
                <a href="/collections/">Collections</a>
                <a href="/collections/web-sec/">Web Sec Collection</a>
                </body></html>""",
            ),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertEqual(res.article_urls, [f"{base}/posts/real-article"])

    def test_excludes_hugo_section_listing_pages_without_breaking_slug_articles(self) -> None:
        # Case A: Blog with /posts/... articles and a Hugo section listing page (/javasec) in sitemap.xml
        base_a = "https://papermod.example.top"
        section_list_html = """<!DOCTYPE html>
<html><body class="list">
  <main class="main">
    <header class="page-header"><h1>JavaSec</h1></header>
    <article class="post-entry">
      <header class="entry-header"><h2>Java反序列化基础</h2></header>
      <a class="entry-link" href="/posts/java-1/"></a>
    </article>
    <article class="post-entry">
      <header class="entry-header"><h2>JNDI注入总结</h2></header>
      <a class="entry-link" href="/posts/java-2/"></a>
    </article>
  </main>
</body></html>"""
        post_single_html = """<!DOCTYPE html>
<html><body class="">
  <main class="main">
    <article class="post-single">
      <header class="post-header"><h1 class="post-title">Docker 逃逸分析</h1></header>
      <div class="post-content"><p>这是一篇完整的安全研究文章正文，包含漏洞原理分析与复现验证步骤。</p></div>
    </article>
  </main>
</body></html>"""
        routes_a = {
            f"{base_a}/": httpx.Response(200, text="<html><body class='list'><p>PaperMod</p></body></html>"),
            f"{base_a}/sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base_a}/posts/docker-escape/</loc></url>
                  <url><loc>{base_a}/javasec/</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base_a}/posts/docker-escape/": httpx.Response(200, text=post_single_html),
            f"{base_a}/javasec/": httpx.Response(200, text=section_list_html),
        }
        with _mock_client(routes_a) as client:
            res_a = discover_blog_articles(f"{base_a}/", client=client, delay=0.0)

        self.assertEqual(res_a.article_urls, [f"{base_a}/posts/docker-escape"])
        self.assertNotIn(f"{base_a}/javasec", res_a.article_urls)

        # Case B: Blog using root-level /:slug/ articles (no /posts/ prefix) alongside a <body class="list"> section page
        base_b = "https://slugblog.example.top"
        routes_b = {
            f"{base_b}/": httpx.Response(200, text="<html><body class='list'><p>SlugBlog</p></body></html>"),
            f"{base_b}/sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base_b}/cve-2026-1234/</loc></url>
                  <url><loc>{base_b}/javasec/</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base_b}/cve-2026-1234/": httpx.Response(200, text=post_single_html),
            f"{base_b}/javasec/": httpx.Response(200, text=section_list_html),
        }
        with _mock_client(routes_b) as client:
            res_b = discover_blog_articles(f"{base_b}/", client=client, delay=0.0)

        self.assertEqual(res_b.article_urls, [f"{base_b}/cve-2026-1234"])
        self.assertNotIn(f"{base_b}/javasec", res_b.article_urls)

    def test_excludes_papermod_post_entry_cards_with_entry_content_and_keeps_single_entry_content(self) -> None:
        base = "https://papermod-entry.example.top"
        section_cards_html = """<!DOCTYPE html>
<html><body class="list">
  <main class="main">
    <header class="page-header"><h1>JavaSec</h1></header>
    <article class="post-entry">
      <header class="entry-header"><h2>Java 反序列化利用链</h2></header>
      <div class="entry-content"><p>摘要：分析 CommonsCollections 利用链构造思路...</p></div>
      <a class="entry-link" href="/posts/cc-chain/"></a>
    </article>
    <article class="post-entry">
      <header class="entry-header"><h2>Fastjson 漏洞复盘</h2></header>
      <div class="entry-content"><p>摘要：梳理 Fastjson 1.2.24-1.2.80 绕过历程...</p></div>
      <a class="entry-link" href="/posts/fastjson/"></a>
    </article>
  </main>
</body></html>"""
        single_entry_content_html = """<!DOCTYPE html>
<html><body class="">
  <main class="main">
    <article class="post">
      <header class="entry-header"><h1 class="entry-title">单篇独立安全文章</h1></header>
      <div class="entry-content">
        <p>这是一篇使用 entry-content 作为正文容器的真实单篇文章，包含完整漏洞成因与修复分析。</p>
      </div>
    </article>
  </main>
</body></html>"""
        routes = {
            f"{base}/": httpx.Response(200, text="<html><body class='list'><p>Blog</p></body></html>"),
            f"{base}/sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base}/javasec/</loc></url>
                  <url><loc>{base}/real-single-entry/</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base}/javasec/": httpx.Response(200, text=section_cards_html),
            f"{base}/real-single-entry/": httpx.Response(200, text=single_entry_content_html),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertEqual(res.article_urls, [f"{base}/real-single-entry"])
        self.assertNotIn(f"{base}/javasec", res.article_urls)

    def test_excludes_friendlinks_authors_verify_games_and_cjk_utility_pages(self) -> None:
        base = "https://clean.example.top"
        routes = {
            f"{base}/": httpx.Response(200, text="<html><body><p>Blog</p></body></html>"),
            f"{base}/sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base}/posts/real-vuln/</loc></url>
                  <url><loc>{base}/friendlinks/</loc></url>
                  <url><loc>{base}/authors/alice/</loc></url>
                  <url><loc>{base}/baidu-verify-code-123.html</loc></url>
                  <url><loc>{base}/games/</loc></url>
                  <url><loc>{base}/留言板/</loc></url>
                  <url><loc>{base}/友情链接/</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base}/posts/real-vuln/": httpx.Response(
                200,
                text='<html><body><article class="post-content"><p>真实漏洞分析文章正文内容。</p></article></body></html>',
            ),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertEqual(res.article_urls, [f"{base}/posts/real-vuln"])

    def test_excludes_functional_paths_while_preserving_about_cve_and_typecho_post(self) -> None:
        base = "https://funcfilter.example.top"
        routes = {
            f"{base}/": httpx.Response(200, text="<html><body><p>Blog</p></body></html>"),
            f"{base}/sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base}/posts/about-cve/</loc></url>
                  <url><loc>{base}/blog/index.php/archives/123</loc></url>
                  <url><loc>{base}/blog/index.php/category/web</loc></url>
                  <url><loc>{base}/life/music/</loc></url>
                  <url><loc>{base}/social/fcircle/</loc></url>
                  <url><loc>{base}/box/gallery/</loc></url>
                  <url><loc>{base}/personal/bb/</loc></url>
                  <url><loc>{base}/about.html</loc></url>
                  <url><loc>{base}/randomacg</loc></url>
                  <url><loc>{base}/recruitment/index.md.bak.html</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base}/posts/about-cve/": httpx.Response(
                200,
                text='<html><body><article class="post-content"><p>关于 CVE 漏洞的深入原理分析与复现记录。</p></article></body></html>',
            ),
            f"{base}/blog/index.php/archives/123": httpx.Response(
                200,
                text='<html><body><article class="post-content"><p>Typecho 文章归档编号 123 的真实安全研究正文。</p></article></body></html>',
            ),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertEqual(
            set(res.article_urls),
            {
                f"{base}/posts/about-cve",
                f"{base}/blog/index.php/archives/123",
            },
        )

    def test_excludes_gate2_monthly_archives_atom_box_nav_and_page_tools(self) -> None:
        base = "https://gate2-disc.example.top"
        domain = "gate2-disc.example.top"
        blocklist = load_blocklist()
        excluded_paths = (
            "/2022/02",
            "/2025/12/",
            "/atom",
            "/box/nav/index.html",
            "/page/cc",
            "/page/tools/MD5_BCrypt.html",
        )
        for p in excluded_paths:
            with self.subTest(excluded_path=p):
                self.assertTrue(_is_excluded_article_url(f"{base}{p}", domain, "", blocklist))

        self.assertFalse(_is_excluded_article_url(f"{base}/2022/02/my-cve-writeup/", domain, "", blocklist))

        routes = {
            f"{base}/": httpx.Response(200, text="<html><body><p>Blog</p></body></html>"),
            f"{base}/sitemap.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0" encoding="UTF-8"?>
                <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
                  <url><loc>{base}/2022/02/my-cve-writeup/</loc></url>
                  <url><loc>{base}/2022/02</loc></url>
                  <url><loc>{base}/2025/12/</loc></url>
                  <url><loc>{base}/atom</loc></url>
                  <url><loc>{base}/box/nav/index.html</loc></url>
                  <url><loc>{base}/page/cc</loc></url>
                  <url><loc>{base}/page/tools/MD5_BCrypt.html</loc></url>
                </urlset>""",
                headers={"content-type": "application/xml"},
            ),
            f"{base}/2022/02/my-cve-writeup/": httpx.Response(
                200,
                text='<html><body><article class="post-content"><p>真实 CVE 漏洞利用与分析文章正文。</p></article></body></html>',
            ),
        }
        with _mock_client(routes) as client:
            res = discover_blog_articles(f"{base}/", client=client, delay=0.0)

        self.assertEqual(res.article_urls, [f"{base}/2022/02/my-cve-writeup"])


class TestDiscoverFriendLinksAndEvaluate(unittest.TestCase):
    def test_discover_friend_links_filtering(self) -> None:
        base = "https://myblog.example.top"
        routes = {
            f"{base}/": httpx.Response(
                200,
                text="""<html><body>
                <nav><a href="https://nav-only.example.org/">Nav Chrome</a><a href="/friends/">友链</a></nav>
                <main><p>欢迎</p></main>
                <footer>
                  <a href="https://hexo.io/">Hexo</a>
                  <a href="https://beian.miit.gov.cn/">ICP备案</a>
                  <a href="https://travellings.cn/">开往</a>
                  <a href="https://footer-only.example.org/">Footer Chrome</a>
                </footer>
                </body></html>""",
            ),
            f"{base}/friends/": httpx.Response(
                200,
                text="""<html><body>
                <nav><a href="https://nav-chrome.example.org/">Nav Link</a></nav>
                <main class="post-content">
                  <h2>友情链接</h2>
                  <ul>
                    <li><a href="https://friend1.github.io/">Friend One</a></li>
                    <li><a href="https://secnote.top/">SecNote</a></li>
                    <li><a href="https://github.com/someone/my-repo">GitHub Repo</a></li>
                    <li><a href="https://xz.aliyun.com/u/123">Xianzhi</a></li>
                    <li><a href="https://blog.csdn.net/secuser">CSDN</a></li>
                    <li><a href="https://x.com/secuser">X</a></li>
                    <li><a href="https://t.me/secgroup">Telegram</a></li>
                    <li><a href="https://travellings.cn/go.html">Travellings</a></li>
                    <li><a href="https://hexo.io/">Hexo</a></li>
                    <li><a href="https://beian.miit.gov.cn/">Beian</a></li>
                    <li><a href="https://myblog.example.top/about/">Self</a></li>
                  </ul>
                </main>
                <footer><a href="https://footer-chrome.example.org/">Theme</a></footer>
                </body></html>""",
            ),
        }
        blocklist = load_blocklist()
        with _mock_client(routes) as client:
            friends = discover_friend_links(f"{base}/", client=client, blocklist=blocklist, delay=0.0)

        self.assertTrue(all(isinstance(f, FriendLinkCandidate) for f in friends))
        domains = {f.domain for f in friends}
        self.assertIn("friend1.github.io", domains)
        self.assertIn("secnote.top", domains)
        for excluded in (
            "github.com",
            "xz.aliyun.com",
            "blog.csdn.net",
            "x.com",
            "t.me",
            "travellings.cn",
            "hexo.io",
            "beian.miit.gov.cn",
            "myblog.example.top",
            "footer-only.example.org",
            "nav-chrome.example.org",
            "footer-chrome.example.org",
        ):
            self.assertNotIn(excluded, domains, f"{excluded} should be filtered out")

    def test_evaluate_blog_candidate(self) -> None:
        blocklist = load_blocklist()

        # 1. Multi-user portals rejected
        for portal_url in ("https://www.cnblogs.com/secuser/", "https://www.yuque.com/secnote"):
            with self.subTest(portal=portal_url):
                with _mock_client({}) as client:
                    ev = evaluate_blog_candidate(portal_url, client=client, blocklist=blocklist, delay=0.0)
                self.assertIsInstance(ev, BlogEvaluation)
                self.assertFalse(ev.allowed)
                self.assertTrue(bool(ev.reject_reason))

        # 2. Prohibits reprinting on /about/
        about_ban_base = "https://aboutban.example.top"
        about_ban_routes = {
            f"{about_ban_base}/": httpx.Response(
                200,
                text="""<html lang="zh-CN"><head><title>AboutBan Blog</title></head>
                <body><a href="/about/">关于</a><a href="/posts/p1/">CVE-2026-0001 漏洞分析</a></body></html>""",
            ),
            f"{about_ban_base}/about/": httpx.Response(
                200,
                text='<html><body><div class="post-content"><p>本站所有文章未经授权，禁止转载。</p></div></body></html>',
            ),
        }
        with _mock_client(about_ban_routes) as client:
            ev_ban = evaluate_blog_candidate(
                f"{about_ban_base}/",
                client=client,
                blocklist=blocklist,
                delay=0.0,
                respect_reprint=True,
            )
            ev_allow = evaluate_blog_candidate(
                f"{about_ban_base}/",
                client=client,
                blocklist=blocklist,
                delay=0.0,
            )
        self.assertFalse(ev_ban.allowed)
        self.assertTrue(bool(ev_ban.reject_reason))
        self.assertTrue(ev_allow.allowed)

        # 3. Qualifying Simplified Chinese cybersecurity blog
        good_base = "https://chinesesec.example.top"
        good_routes = {
            f"{good_base}/": httpx.Response(
                200,
                text="""<!DOCTYPE html><html lang="zh-CN">
                <head>
                  <title>玄武安全笔记</title>
                  <meta name="author" content="XuanWu">
                  <meta name="generator" content="Hugo 0.130.0">
                  <link rel="alternate" type="application/rss+xml" href="/index.xml">
                </head>
                <body>
                  <p>专注于 Web安全、Java代码审计、反序列化漏洞分析与渗透测试笔记。</p>
                  <article><h2><a href="/posts/java-rce/">Fastjson 反序列化 CVE 漏洞分析</a></h2></article>
                  <article><h2><a href="/posts/bypass/">WAF 绕过与内存马研究</a></h2></article>
                </body></html>""",
            ),
            f"{good_base}/index.xml": httpx.Response(
                200,
                text=f"""<?xml version="1.0"?><rss version="2.0"><channel>
                <item><title>Fastjson 反序列化 CVE 漏洞分析</title><link>{good_base}/posts/java-rce/</link></item>
                <item><title>WAF 绕过与内存马研究</title><link>{good_base}/posts/bypass/</link></item>
                </channel></rss>""",
            ),
            f"{good_base}/posts/java-rce/": httpx.Response(
                200,
                text="<html><body><article><p>本文深入分析反序列化漏洞原理与安全修复方案，包含代码审计细节。</p></article></body></html>",
            ),
        }
        with _mock_client(good_routes) as client:
            ev_good = evaluate_blog_candidate(
                f"{good_base}/", client=client, blocklist=blocklist, delay=0.0
            )
        self.assertTrue(ev_good.reachable)
        self.assertTrue(ev_good.allowed)
        self.assertTrue(ev_good.is_chinese_sec_blog)
        self.assertGreaterEqual(ev_good.sample_post_count, 1)

    def test_evaluate_blog_candidate_rejects_non_blog_domains_english_traditional_and_general_dev(self) -> None:
        blocklist = load_blocklist()

        # 1. _NON_BLOG_DOMAINS rejected immediately
        for non_blog in (
            "https://music.163.com/",
            "https://www.php.net/",
            "https://hexo.fluid-dev.com/",
        ):
            with self.subTest(non_blog=non_blog):
                with _mock_client({}) as client:
                    ev = evaluate_blog_candidate(non_blog, client=client, blocklist=blocklist, delay=0.0)
                self.assertFalse(ev.allowed)
                self.assertFalse(ev.is_chinese_sec_blog)
                self.assertTrue(bool(ev.reject_reason))

        # 2. Pure-English security blog -> allowed=True, is_chinese_sec_blog=False
        en_base = "https://englishsec.example.org"
        en_routes = {
            f"{en_base}/": httpx.Response(
                200,
                text="""<!DOCTYPE html><html lang="en"><head><title>Binary Research Notes</title></head>
                <body><p>Deep dive into CVE exploit development, kernel heap UAF, ROP chains, and reverse engineering.</p>
                <a href="/posts/kernel-uaf/">Linux Kernel UAF Exploit</a></body></html>""",
            ),
            f"{en_base}/posts/kernel-uaf/": httpx.Response(
                200,
                text="<html><body><article><p>Detailed analysis of privilege escalation via shellcode and payload delivery.</p></article></body></html>",
            ),
        }
        with _mock_client(en_routes) as client:
            ev_en = evaluate_blog_candidate(f"{en_base}/", client=client, blocklist=blocklist, delay=0.0)
        self.assertTrue(ev_en.allowed)
        self.assertFalse(ev_en.is_chinese_sec_blog)

        # 3. Pure-Traditional-Chinese security blog -> allowed=True, is_chinese_sec_blog=False
        tw_base = "https://tradsec.example.tw"
        tw_routes = {
            f"{tw_base}/": httpx.Response(
                200,
                text="""<!DOCTYPE html><html lang="zh-TW"><head><title>資安研究筆記</title></head>
                <body><p>這是一個繁體中文網路安全與滲透測試部落格，分享程式碼審計、漏洞分析與逆向工程實戰經驗與技術總結。</p>
                <a href="/posts/tw-vuln/">反序列化漏洞繞過與程式碼審計</a></body></html>""",
            ),
            f"{tw_base}/posts/tw-vuln/": httpx.Response(
                200,
                text="<html><body><article><p>本文記錄 CVE 漏洞檢測與權限提升技術細節，提供完整測試環境驗證過程與防護建議。</p></article></body></html>",
            ),
        }
        with _mock_client(tw_routes) as client:
            ev_tw = evaluate_blog_candidate(f"{tw_base}/", client=client, blocklist=blocklist, delay=0.0)
        self.assertTrue(ev_tw.allowed)
        self.assertFalse(ev_tw.is_chinese_sec_blog)

        # 4. Simplified Chinese general-dev / lifestyle blog -> allowed=True, is_chinese_sec_blog=False
        dev_base = "https://frontenddev.example.top"
        dev_routes = {
            f"{dev_base}/": httpx.Response(
                200,
                text="""<!DOCTYPE html><html lang="zh-CN"><head><title>前端工程与生活随笔</title></head>
                <body><p>这里记录前端开发、Vue3 组件封装、数据库调优、日常摄影游记以及周末美食探索笔记，欢迎大家交流。</p>
                <a href="/posts/vue-perf/">Vue3 响应式原理与性能优化实践</a></body></html>""",
            ),
            f"{dev_base}/posts/vue-perf/": httpx.Response(
                200,
                text="<html><body><article><p>通过合理使用虚拟列表、防抖节流与代码分割技巧，可以显著提升大型前端页面的首次渲染速度。</p></article></body></html>",
            ),
        }
        with _mock_client(dev_routes) as client:
            ev_dev = evaluate_blog_candidate(f"{dev_base}/", client=client, blocklist=blocklist, delay=0.0)
        self.assertTrue(ev_dev.allowed)
        self.assertFalse(ev_dev.is_chinese_sec_blog)

        # 5. Simplified Chinese security blog with non-reprint notice still qualifies by default (respect_reprint=False)
        reprint_sec_base = "https://noarchive-sec.example.top"
        reprint_sec_routes = {
            f"{reprint_sec_base}/": httpx.Response(
                200,
                text="""<!DOCTYPE html><html lang="zh-CN"><head><title>安全攻防小站</title>
                <meta name="robots" content="noarchive"></head>
                <body><p>专注 Web安全、Java代码审计、反序列化漏洞复现与内网渗透技术笔记，版权所有禁止转载。</p>
                <a href="/posts/jndi-rce/">JNDI 注入与 WAF 绕过分析</a></body></html>""",
            ),
            f"{reprint_sec_base}/posts/jndi-rce/": httpx.Response(
                200,
                text="<html><body><article><p>本文分析 CVE-2026-8888 反序列化与内存马利用链，含本地环境调试验证细节。</p></article></body></html>",
            ),
        }
        with _mock_client(reprint_sec_routes) as client:
            ev_reprint_default = evaluate_blog_candidate(
                f"{reprint_sec_base}/", client=client, blocklist=blocklist, delay=0.0
            )
            ev_reprint_strict = evaluate_blog_candidate(
                f"{reprint_sec_base}/", client=client, blocklist=blocklist, delay=0.0, respect_reprint=True
            )
        self.assertTrue(ev_reprint_default.allowed)
        self.assertTrue(ev_reprint_default.is_chinese_sec_blog)
        self.assertFalse(ev_reprint_strict.allowed)


if __name__ == "__main__":
    unittest.main()
