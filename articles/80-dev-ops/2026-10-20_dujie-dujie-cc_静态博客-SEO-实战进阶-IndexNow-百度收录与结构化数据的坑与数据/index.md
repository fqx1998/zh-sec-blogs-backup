---
title: 静态博客 SEO 实战进阶：IndexNow、百度收录与结构化数据的坑与数据
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/1.html
published_at: '2026-10-20'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' SEO'
- ' IndexNow'
- ' 百度'
- ' 结构化数据'
summary: 承接 SEO 全流程，这篇只讲上线后的真事：IndexNow 18 条 URL 的提交记录、百度为什么不认 IndexNow、lastmod 与修订文章的矛盾、JSON-LD 静默失效——以及 Search Console 里三类信号各自的含义。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:df3591d911d15cd4da052304f08a7631f1e687557ae0f4c31a7af477a479c3ba
---

> **原文标题**：静态博客 SEO 实战进阶：IndexNow、百度收录与结构化数据的坑与数据
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/1.html>
> **发布日期**：2026-10-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年10月20日·5 分钟

承接 SEO 全流程，这篇只讲上线后的真事：IndexNow 18 条 URL 的提交记录、百度为什么不认 IndexNow、lastmod 与修订文章的矛盾、JSON-LD 静默失效——以及 Search Console 里三类信号各自的含义。

[![静态博客 SEO 实战进阶：IndexNow、百度收录与结构化数据的坑与数据](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-001.webp)

约 1,500 字5 分钟

先唠个前情。上一篇[《静态博客 SEO 全流程》](/post/14.html)把静态博客 SEO 的全套流程过了一遍，软 404、sitemap 纪律、RSS、结构化数据、收录提交，都在里头。那篇算施工图，这篇就当房子盖完之后的巡查记录，只讲上线以后真碰上的坑和数字，还有我自己盯着看的那些变化。

## IndexNow 提交归提交，收录归收录

我们的发布流程里，IndexNow 是全自动的。push 到 main，`indexnow.yml` 工作流跑 `scripts/indexnow.py --new`，从 sitemap 里挑没提交过的 URL，POST 到 `api.indexnow.org`，成功了就回写记录文件。现在 `.indexnow-submitted.json` 里躺着 18 条 URL，首页、归档、标签、说说、友链、关于，再加 12 篇文章，一条没落。

不过我得先泼盆冷水。IndexNow 只管告知，不管收录。它对接的是 Bing、Yandex、Seznam、Naver 这些引擎，百度压根不在名单里。Google 更绝，完全不走 IndexNow，只认正经的 sitemap 和 Search Console。所以三个入口都得交，倒不是我有洁癖，纯粹是各管各的。IndexNow 管 Bing 那一系，Search Console 管 Google，百度搜索资源平台管百度。谁也替不了谁。

Shell

```
# IndexNow 的成功返回只有 200/202，语义是「已接收」不是「已收录」
python3 scripts/indexnow.py --new
# [indexnow] 模式: 增量（上限 10 条）；待提交 6 条 URL
# [indexnow] 提交成功，HTTP 202（IndexNow API 已接收）
# [indexnow] 记录文件已更新（累计 18 条）
```

这个记录文件本身就是个小宝贝。有它之后，每次发文只推新 URL，同一个 key 反复推会被引擎当成噪声。再配上 CI 自动回写，提交去重这事我根本不用操心。

## 百度又慢又限配额，还不认 IndexNow

百度搜索资源平台（ziyuan.baidu.com）完全是另一套逻辑。站点验证靠 DNS TXT 或者文件验证，提交入口三个，sitemap、手动提交 URL、API 推送。手动提交有每日配额，收录周期按周算，有的甚至按月。我们的做法也实在，sitemap 照交，新文章发布当天手动提一次，然后就认了它慢。个人站跟百度之间没啥窍门，就俩字，耐心，外加别停更。

还有个被平台差异逼出来的分工。百度早些年对无扩展名 URL 的兼容出过问题，所以 GitHub Pages 镜像那端我保留了 `.html` 形态（sitemap-github.xml 的注释里写着这条），主域 CF Pages 端用无扩展名。同一篇文章两个 URL 形态，靠 canonical 把权重收到主域。倒不是我设计得多漂亮，是适配出来的活法。

## sitemap 的新坑 lastmod 跟改文章打架

上一篇我立过规矩，lastmod 必须真实，取 `posts.json` 里的 date。真跑起来才发现一个边角。修订已经发出去的文章时，date 不变，lastmod 也就不动。搜索引擎看到声明从来没更新过的页面，会把重抓频率降下来，等于我内容改了，抓取那边却压根不知道。

我们的处理是，正文有实质修订，就在 posts.json 里把 date 更新到修订那天。对个人站来说，发布时间那点精确意思，可以让位给重抓信号；纯笔误就不动。两条路都不完美，可最差的是装死。声明跟事实对不上，比两头选一头都伤信任。

还有个特容易漏的动作。Search Console 和 Bing 站长平台得分别提交各自的 sitemap。robots.txt 里声明两条（主域加 GitHub 端）只是让爬虫发现这文件，不代表站长平台收录了这份 sitemap。提交这个动作，得在每个平台手动做一遍，提交完还得盯一眼已读取状态。

## 结构化数据写错了它静默失效

现在每篇文章页都由 gen_posts.py 注入两块 JSON-LD，BlogPosting（headline/datePublished/author/mainEntityOfPage）和 BreadcrumbList。最大的教训出在验证那一步。JSON-LD 有语法错误时，页面照样渲染，搜索引擎直接把整块数据静默忽略，不报错、不告警、也不降权，就当它不存在。唯一靠谱的验证是 Google Rich Results Test 和 Schema.org Validator，改完模板必须跑一遍，拿肉眼扫 JSON 等于没扫。

OG 分享卡也有静默的坑。`og:image` 尺寸不达标时，社交平台给你显示个残缺缩略图，也不报错。我们用 `scripts/gen_og_image.py` 统一产出 1200×630 的默认分享图，全站就这一个出口，跟文章页一样，模板化自动注入，省得手写页面漏配。

## 提交之后盯着看三类信号三种病

| Search Console 状态 | 啥意思 | 咋整 |
| --- | --- | --- |
| sitemap 报错 | 文件坏了或读不到 | 先修文件，再谈收录 |
| 已抓取，尚未编入索引 | 质量存疑或新站信任期 | 查重复内容，然后等 |
| 软 404 | 状态码错了 | 补 404.html（见上一篇） |

新站的信任期按月算，这期间最该干的有三件事。更新别断（我们现在 18 篇，节奏稳着），内链保证爬虫三跳内能摸到任何一篇文章，收录没稳之前绝不改 URL。改 URL 对 SEO 来说就是拆迁，301 帮你把权重搬走，可重建信任的那段时间，它搬不走。

## 能照着做的清单

- 发布当天，IndexNow 自动推 Bing 系，百度手动提一次，两个站长平台确认 sitemap 状态
- 修订文章，date 跟 lastmod 一起更新，宁可选显示更新，也别选装死
- 改完模板，拿 Rich Results Test 验 JSON-LD，`og:image` 对一下尺寸
- 每周一次，看覆盖率报告那三类信号，没观测的优化咱不做

SEO 到这一步，能自动的活儿我全给它自动化了，剩下的其实就是谁更老实看数据。下一篇唠唠把这些玩意儿跑进 Cloudflare 免费额度里，[一个月到底要花几个钱](cloudflare-free-tier.html)。

✿

感谢阅读，希望这篇记录对你有用。

[# SEO](/tag/SEO)[# IndexNow](/tag/IndexNow)[# 百度](/tag/%25E7%2599%25BE%25E5%25BA%25A6)[# 结构化数据](/tag/%25E7%25BB%2593%25E6%259E%2584%25E5%258C%2596%25E6%2595%25B0%25E6%258D%25AE)
