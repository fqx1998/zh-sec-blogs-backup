---
title: 软 404 为什么比真的 404 还坑站
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/97.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 软 404 治理、sitemap 三条纪律（只收主域/lastmod 真实/形态与 canonical 一致）、RFC-822 pubDate、JSON-LD 与 IndexNow 提交——个人站点能做的最大技术 SEO。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:b26657fb16f1a62c254396ead8a0b6c961ff94b9fe701940d0f086e01be88e53
---

> **原文标题**：软 404 为什么比真的 404 还坑站
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/97.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[教程](/category/%25E6%2595%2599%25E7%25A8%258B)

![](./images/01.webp)

渡劫·2026年12月12日·8 分钟

软 404 治理、sitemap 三条纪律（只收主域/lastmod 真实/形态与 canonical 一致）、RFC-822 pubDate、JSON-LD 与 IndexNow 提交——个人站点能做的最大技术 SEO。

[![软 404 为什么比真的 404 还坑站](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-097.webp)

约 2,400 字8 分钟

静态博客没有后端，但状态码、sitemap、RSS、结构化数据和收录提交一样躲不开。这篇解决的是静态站 SEO 从能爬到被收录这段路上最常见的一串问题，包括软 404、sitemap 混入 GitHub Pages URL、pubDate 格式、canonical 口径和 Search Console 观察。你如果正被收录慢、重复页、软 404 或 sitemap 报错卡住，可以按下面的修复和验证步骤逐项对照。

## 软 404 为什么比真的 404 还坑站

**现象** 服务器对一个根本不存在的路径，返回了 `200 + text/html`。访问 `/assets/avatar.png` 这种错路径，会拿到一个 200 状态的 index.html 内容。

**原因** 之前那个 CF Pages 站点没放根级 `404.html`。搜索引擎的判罚很直接，全站不同 URL 返回一样的内容等于重复页加低质量信号，收录会被系统性地压下去。

**修复** 修复就一步，站点根目录放一个真的 `404.html`。CF Pages 检测到根路径有这文件，未命中的路径就返回它，还带上 `404` 状态码。再给 404 页加个 `<meta name="robots" content="noindex">`，放上返回首页和站内搜索的入口，把走丢的流量捞回内容里。

Shell

```
curl -sI https://blog.dujie.cc/assets/avatar.png
# HTTP/2 404   ← 修复后
curl -sI https://blog.dujie.cc/404.html
# HTTP/2 200   ← 页面本身可访问
```

**验证** 用上面的 curl 检查错路径返回 404，404 页本身返回 200。再确认 404 页带 `noindex`，并且有返回首页和站内搜索的入口。

## sitemap 的三条死规矩分别怎么守

**现象** sitemap 里混进 `gjsvip.github.io` 的 URL，或者 lastmod 全写成同一天、URL 形态跟 canonical 对不上。我们刚踩的一个真实大坑，就是把 GitHub Pages 的 URL 混进主域的 sitemap 里了。

**原因** sitemap 是个契约，这文件描述的就是这些 URL。你把 `gjsvip.github.io` 的 URL 写进 `blog.dujie.cc` 的 sitemap，搜索引擎要么直接忽略，要么判定你跨域作弊。全写成同一天等于没写。URL 形态跟 canonical 不一致，搜索引擎又得猜。

**修复** 只收主域。GitHub 端真需要覆盖，就单独出个 `sitemap-github.xml`。lastmod 得真实，文章的 lastmod 取 `posts.json` 里的 date，静态页用 `git log -1 --format=%cs -- <文件>` 拿真实修改日期。URL 形态跟 canonical 对上。CF Pages 支持无扩展名 URL（`/posts/hello-world`），那 canonical 和 sitemap 就都写无扩展名；GitHub Pages 不支持，它的 sitemap 就用 `.html` 形态。

XML

```
<url>
  <loc>https://blog.dujie.cc/posts/hello-world</loc>
  <lastmod>2024-12-26</lastmod>
  <changefreq>monthly</changefreq>
  <priority>0.8</priority>
</url>
```

priority 按页面类型分层，首页 1.0、文章 0.8、归档/标签 0.5、说说/友链/关于 0.4。它就是个权重提示，但口径一直保持一致，本身就是个质量信号。

**验证** 检查主域 sitemap 里没有 `gjsvip.github.io` 的 URL，每条 lastmod 能溯源，URL 形态跟 canonical 对上，priority 口径保持一致。

## robots.txt 的双向声明怎么写才不打架

**现象** robots.txt 只放行全站，不声明 Sitemap 入口，两个站的 sitemap 就少了一条被发现的路。

**原因** robots.txt 允许多写几条 Sitemap 行，主域和 GitHub Pages 的入口可以同时声明。

**修复** robots.txt 放行全站，再用 Sitemap 指令声明俩入口。

Shell

```
User-agent: *
Allow: /

Sitemap: https://blog.dujie.cc/sitemap.xml
Sitemap: https://gjsvip.github.io/blog/sitemap-github.xml
```

**验证** 检查两个 Sitemap 行都指向可访问的 `sitemap.xml` 和 `sitemap-github.xml`。

## RSS 的 pubDate 写错会怎样

**现象** pubDate 格式写错，聚合器直接把整条 item 扔掉。

**原因** RSS 2.0 要求 `pubDate` 是 RFC-822 格式。

**修复** 我们的生成规则，文章 date 加上 `08:00:00 +0800`，星期几让程序算，别手写。channel 里留着 `atom:link rel="self"` 指向 RSS 自己，防止订阅源被镜像站抓走改成它们的地址。

Shell

```
<pubDate>Wed, 21 Oct 2026 08:00:00 +0800</pubDate>
```

**验证** 检查每条 pubDate 是 RFC-822 格式，`atom:link rel="self"` 还在。

## 结构化数据与 OG 标签哪里最容易错

**现象** `og:url` 跟 canonical 不是同一个值，搜索引擎得在两个官方地址中间猜。JSON-LD 有语法错误会静默失效。

**原因** 每篇文章页嵌 BlogPosting JSON-LD，首页嵌 Blog，OG 标签配齐。关键一条，`og:url` 跟 canonical 得是同一个值。

**修复** 把结构化数据字段交给脚本生成。这些字段现在都是 `gen_posts.py` 从 posts.json 自动生成的，手写漏配这事从根上没了。文章模板化的完整方案，在[工作台架构](ai-coding-agent.html)那篇的工程化思路里。

JSON

```
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "静态博客 SEO 全流程",
  "datePublished": "2026-10-21",
  "author": { "@type": "Person", "name": "gjsvip" },
  "mainEntityOfPage": "https://blog.dujie.cc/posts/static-blog-seo"
}
```

**验证** 结构化数据写完，拿 Google Rich Results Test 验一下。JSON-LD 有语法错误是静默失效的，不测等于白写。

## 收录提交要做哪些动作

**现象** 新文章发完不主动推，收录就慢。Search Console 里的覆盖率也需要有人盯。

**原因** IndexNow 可以把新文章主动推给接入的搜索引擎，Search Console 能看网页编入索引的覆盖率，内链决定爬虫能不能顺利摸到文章。

**修复** 把下面三件事做完。

- IndexNow 这块，新文章发完主动推给接入的搜索引擎（key 文件托管在各站根路径），当天就能看到收录。机制见[三端同步架构记](three-end-sync.html)
- Search Console 提交 sitemap，盯网页编入索引的覆盖率，软 404 会在 `已抓取 – 尚未编入索引` 里现形
- 内链，归档页、标签页、相关文章全都是静态可达的，保证爬虫三跳之内能摸到任何一篇文章

**验证** 新文章推完后看当天收录，Search Console 里检查覆盖率，再沿着归档页、标签页和相关文章确认爬虫三跳内能到文章。

## 内容层面的 SEO 怎么守纪律

**现象** 重复内容和口径不一会拖收录，标题党能骗来点击但骗不回回访。

**原因** 重复内容是静态博客的隐形杀手，www 和 apex、http 和 https，必须 301 归一。标题党能骗来点击，骗不回回访，搜索引擎看停留指标，迟早收拾你。

**修复** 每篇就谈一个明确的主题，标题带关键词但别硬堆。内链锚文本写描述性的话，别写点击这里。每篇文章的 description 就是搜索结果里免费的广告位，摘要写成这篇解决啥问题，别复述标题。归档页和标签页给每篇文章多个静态入口，再加上文章之间的相关链接，爬虫三跳内能到任何页面。对新站这种没啥外链积累的，这是最便宜的抓取保障。我们全收拢到 `https://blog.dujie.cc`，canonical、`og:url`、sitemap 三处口径一致，免得搜索引擎精神分裂。改旧文章的时候，顺手把它的 lastmod 也刷一下。你要是声明更新了内容却没动，搜索引擎慢慢就不信你了。

**验证** 检查 canonical、`og:url`、sitemap 三处口径一致，改过的旧文章 lastmod 已刷新，结构化数据用 Google Rich Results Test 验过。收录这事按周算，个人站最缺的就是耐心，把基础做对，然后接着写。

## 提交 sitemap 之后看什么指标

**现象** 提交 sitemap 才刚开始，后面还要看覆盖率报告里的信号。

**原因** 三类信号各有各的意思。sitemap 报错是文件坏了，已抓取未索引是质量存疑，软 404 是状态码错了。我们那软 404 当初就是在这张表里现的原形。

**修复** 每周翻一次 Search Console 的覆盖率报告，按三类信号分别处理。

**验证** 根目录补上 404.html 之后两周，`已抓取 – 尚未编入索引` 的数量肉眼可见地往下掉。数据不会骗人，但它只回答你盯着看的问题。

## 这轮 SEO 折腾下来怎么判断做到位了

**现象** 这轮折腾下来，主域 sitemap 就 12 篇文章加 6 个静态页，每条 lastmod 都能溯源。错路径统一 404，RSS 全合法。

**原因** SEO 没啥黑魔法，就是把诚实声明这几样，状态码、日期、canonical，老老实实做到位。

**修复** 把状态码、日期、canonical 这三样在模板和生成脚本里固定下来，别靠手写。

**验证** 主域 sitemap 就 12 篇文章加 6 个静态页，每条 lastmod 都能溯源。错路径统一 404，RSS 全合法。个人站能做到这份上，也就到顶了。

## 遇到这些问题先查哪张表

| 问题 | 解法 |
| --- | --- |
| 错路径返回 200 造成软 404 | 根目录放真的 `404.html`，加 `noindex`，放返回首页和站内搜索入口 |
| sitemap 混入 GitHub Pages URL | 主域 sitemap 只收主域，GitHub 端单独出 `sitemap-github.xml` |
| lastmod 全写成同一天 | 文章取 `posts.json` 的 date，静态页用 `git log -1 --format=%cs -- <文件>` |
| URL 形态跟 canonical 对不上 | CF Pages 用无扩展名，GitHub Pages 用 `.html`，两边各自对齐 canonical |
| robots.txt 没声明 sitemap 入口 | 放行全站，多写几条 Sitemap 行声明两个入口 |
| RSS pubDate 格式错导致 item 被扔 | 用 RFC-822 格式，文章 date 加 `08:00:00 +0800`，星期几程序算 |
| 订阅源被镜像站抓走 | channel 里保留 `atom:link rel="self"` 指向 RSS 自己 |
| og:url 跟 canonical 不一致 | 两处写成同一个值，结构化数据字段交给 `gen_posts.py` 生成 |
| JSON-LD 语法错误静默失效 | 用 Google Rich Results Test 验 |
| 收录慢 | IndexNow 主动推，Search Console 提交 sitemap，内链三跳可达 |
| 重复内容拖收录 | www 和 apex、http 和 https 用 301 归一，canonical、og:url、sitemap 三处一致 |
| 旧文章改了没刷 lastmod | 改旧文章时顺手刷新 lastmod，别声明更新却不动 |
| 提交后不知道看什么 | 每周看 Search Console 覆盖率，sitemap 报错、已抓取未索引、软 404 分开处理 |

✿

感谢阅读，希望这篇记录对你有用。
