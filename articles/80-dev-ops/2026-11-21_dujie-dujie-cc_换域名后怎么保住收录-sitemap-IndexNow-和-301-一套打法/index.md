---
title: 换域名后怎么保住收录：sitemap、IndexNow 和 301 一套打法
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/52.html
published_at: '2026-11-21'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' SEO'
- ' IndexNow'
- ' Bing'
summary: 换域最怕收录清零。这篇记我换到 dujie.cc 之后做的全套动作，sitemap 用环境变量动态生成、IndexNow 推 54 个新 URL、Bing 站长重新验证、robots 指向新域、旧域全量 301 保权重，以及爬虫正文
  fallback 为什么不能丢。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:aee642ece34790deb07334dae8af29c91f13f6ec537eb2dc0405ed5e910eb359
---

> **原文标题**：换域名后怎么保住收录：sitemap、IndexNow 和 301 一套打法
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/52.html>
> **发布日期**：2026-11-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年11月21日·4 分钟

换域最怕收录清零。这篇记我换到 dujie.cc 之后做的全套动作，sitemap 用环境变量动态生成、IndexNow 推 54 个新 URL、Bing 站长重新验证、robots 指向新域、旧域全量 301 保权重，以及爬虫正文 fallback 为什么不能丢。

[![换域名后怎么保住收录：sitemap、IndexNow 和 301 一套打法](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-052.webp)

约 1,200 字4 分钟

换域名不等于收录清零，但你要是什么都不做，那基本就清零了。这篇把我换到 `dujie.cc` 之后为保收录做的动作捋一遍，都是能照抄的操作，没什么玄学。

sitemap 是搜索引擎找到你的入口，换域之后它得第一个改对。我的 sitemap 是动态生成的，域名没写死在代码里，是从服务端的 `DOMAIN` 变量读出来。

TypeScript

```
// buildSitemapXml 里
const base = `https://${serverEnv(env).DOMAIN}`;
// 每个 <loc> 都从这个 base 拼出来
```

这里就带出我踩过的最大的那个坑，踩坑那篇细说了。`DOMAIN` 是 Worker 的 secret，光改配置文件没用，得 `wrangler secret put DOMAIN` 再重新部署。改完我打开 sitemap 一验，`dujie.cc` 54 处，`520691` 0 处。54 个 URL 全换成新域名，一个旧的都不剩。这一步是后面所有动作的地基，地基不对，推再多 URL 都是白推。

sitemap 对了之后，第一件事就是把新 URL 主动推给搜索引擎。IndexNow 是目前最快的通道，对接 Bing、Yandex、Seznam、Naver 一系，提交后基本当天能被抓。我直接读新 sitemap 里的全部 URL 一次性推。

Python

```
import requests, re
xml = open('sitemap.xml').read()
urls = re.findall(r'<loc>([^<]+)</loc>', xml)   # 54 条

payload = {"host": "blog.dujie.cc", "key": KEY, "urlList": urls}
requests.post("https://api.indexnow.org/indexnow", json=payload)
requests.post("https://www.bing.com/indexnow", json=payload)
```

返回 202 已接收和 200，54 条全推进去了。有个容易漏的点，IndexNow 要求你域名根目录能访问到一个 `key.txt`，内容就是你的 key。换域之后这文件必须在新域名根目录也放一份，否则提交会被拒。我验了下 `https://blog.dujie.cc/{key}.txt` 返回 200，没问题。

至于百度，IndexNow 它根本不认，只认自己的搜索资源平台。我在旧域名上试过百度推送，效果一直不好，这次就先集中火力做 Bing。别贪多，先把一个引擎做透。这个思路后来也救了我，天天在那几个引擎之间横跳，最后哪个都做不好。

新域名要在 Bing Webmaster Tools 里当成一个全新站点重新加、重新验证。API 能查数据，但加站点和验证这步只能网页手动点。验证方式我选的是 DNS CNAME。

纯文本

```
62ff1bea....dujie.cc  →  verify.bing.com
```

这条 CNAME 我提前用 API 加到 Cloudflare 的 dujie.cc zone 里，然后在 Bing 后台点验证，秒过。验证完记得重新提交一次 sitemap，`https://blog.dujie.cc/sitemap.xml`。顺带说一句，Bing 和 GSC 里旧域名的那个资源别删，留着还能继续看外链分布、抓取报告这些历史数据，删了就两眼一抹黑。

robots.txt 里 Sitemap 指向要改成新域的绝对地址。

纯文本

```
Sitemap: https://blog.dujie.cc/sitemap.xml
```

这个一般也是动态生成，跟着 `DOMAIN` 走，DOMAIN 改对了它自动就对了。

301 是保权重的核心。旧域名的每一个 URL 都要 301 到新域的对应地址，路径和查询串原样保留。

纯文本

```
www.520691.xyz/posts/xxx  →  blog.dujie.cc/posts/xxx
```

搜索引擎会顺着 301，用几周把旧域积累的权重慢慢挪到新域。这里几个细节别错，用 301 永久跳转，别用 302；旧域名至少留一年别注销，这是权重转移的窗口期；所有子域都要跳，别只跳主站，我建了个专门的 301 Worker，11 个子域全覆盖。外站指向旧域的链接、读者收藏的书签，都会顺着 301 到新站，权重能传过去，读者也不会撞上 404。

还有一项跟收录直接相关、但重新部署时特别容易搞丢的，爬虫正文 fallback。我的博客是 SPA，正常用户看到的是客户端渲染的页面。但 Bingbot 这类爬虫，你得给它一份能直接读到的正文 HTML，不然它爬到的是个空壳，收了也是空白页。我的做法是在服务端对爬虫 UA 注入一段 `crawler-fallback` 的 noscript 正文。换域重新部署之后，我专门验了一遍。

Shell

```
curl -s "https://blog.dujie.cc/post/49.html" \
  -H "User-Agent: bingbot" | grep -o 'crawler-fallback'
```

标记在，正文也在。重新部署之后这一项一定要重验，我就差点因为 URL 路径记错，是 `/post/49.html`，不是 `/posts/xxx`，误以为正文丢了，白紧张一场。

这套做下来，站点从 site 查询零命中，变成了 54 个 URL 全进索引。说到底就是那么几件事，sitemap 全换新区名、IndexNow 加 key 文件主动推、Bing 站长重新验证并重交 sitemap、robots 指新域、旧域全量 301、爬虫正文重新部署后重验。域名干净了，推送到位了，收录慢慢就跟上了。

✿

感谢阅读，希望这篇记录对你有用。

[# SEO](/tag/SEO)[# IndexNow](/tag/IndexNow)[# Bing](/tag/Bing)
