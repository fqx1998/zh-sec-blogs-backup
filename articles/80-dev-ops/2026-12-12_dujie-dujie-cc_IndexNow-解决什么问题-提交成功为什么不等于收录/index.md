---
title: IndexNow 解决什么问题，提交成功为什么不等于收录
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/108.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: IndexNow 接入全流程复盘：key 部署、CI 自动推送、Bing CNAME 26 秒验证、SubmitUrlBatch 24 条全 200；Google 不支持 IndexNow，收录只能靠 sitemap 与等待。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:bd0370cb971bbe1b8f9d480493193a018380b8b5679c494f65c3e9cb16abad74
---

> **原文标题**：IndexNow 解决什么问题，提交成功为什么不等于收录
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/108.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[运维](/category/%25E8%25BF%2590%25E7%25BB%25B4)

![](./images/01.webp)

渡劫·2026年12月12日·8 分钟

IndexNow 接入全流程复盘：key 部署、CI 自动推送、Bing CNAME 26 秒验证、SubmitUrlBatch 24 条全 200；Google 不支持 IndexNow，收录只能靠 sitemap 与等待。

[![IndexNow 解决什么问题，提交成功为什么不等于收录](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-108.webp)

约 2,400 字8 分钟

新文章发出去，最尴尬的不是没人看，是压根没人知道它存在。搜索引擎收录就是这事儿的第一道闸，Bing 不收录，站长工具里一片空白，Google 不收录，你连诊断数据的边都摸不着。这篇就讲渡劫博客接入 IndexNow 时怎么解决 key 文件被路由吞掉、CI 推送怎么不泄密、Bing 站长工具怎么验证和提交，以及 Google 那边为什么只能等。你如果也在运营静态站，正卡在 key 文件验证、自动推送或收录等待上，可以照着这里的步骤排查，把 Bing 侧的收录从等天变成等分钟，同时把 Google 侧的预期摆正。

## IndexNow 解决什么问题，提交成功为什么不等于收录

**现象** 新文章发布后，Bing 不收录，站长工具里一片空白，Google 不收录，你连诊断数据的边都摸不着。传统模式下，搜索引擎靠爬虫自己发现新 URL，发文章、等蜘蛛哪天再来、收录，整个流程按天算。

**原因** 爬虫自己发现新 URL 的速度不可控，新站和新文章尤其被动。

**修复** IndexNow 是 Bing、Yandex、Seznam、Naver 这些引擎一块儿推的协议，思路特别直白，网站有了新 URL，主动打电话通知引擎一句，你快来爬。协议本身简单到没啥可讲的。站点根目录放一个 key 文件，纯文本，8-127 位，字符范围 `[a-zA-Z0-9-]`，文件名跟 key 一致。然后 POST 一个 JSON 到 `https://api.indexnow.org/IndexNow`，带上 host、key、keyLocation、urlList 四个字段。

**验证** 接口返回 200 或者 202，意思是提交收到了。注意最后这条，返回 200 只代表引擎收到了你的通知，不代表收录。把提交成功当收录的人，能对着站长工具反复失眠。200 只等于收到，中间还隔着爬取、质检、索引三道工序。

## key 文件部署后验证失败，被路由或 CDN 重写吃掉怎么办

**现象** 我们的博客是静态站，构建产物直接扔上去部署。key 文件 `a1b2c3d4e5f6g7h8.txt` 放在构建输出根目录，跟 `index.html` 同级。本地开发一切正常，部署到线上，Bing 提示没法验证 key 文件，我 curl 上去一看，返回 200 但内容是 SPA 的 index.html。

**原因** CDN 的 fallback 规则把所有不认识的路径全重写到入口页了。

**修复** 给 .txt 开个精确匹配，优先级压过 fallback。错误示范是这样的。

Nginx

```
# 错误示范：catch-all 把所有请求塞给 SPA
location / {
  try_files $uri $uri/ /index.html;
}
```

解法是给 .txt 开个精确匹配，优先级压过 fallback。

Nginx

```
location ~ \.txt$ {
  add_header Content-Type text/plain;
  try_files $uri =404;
}
```

要是你的站跑在 Cloudflare Pages 上，还有个更隐蔽的坑，`_redirects` 里写了条 SPA fallback，却没把 `/*.txt` 排除掉，症状一模一样。

**验证** 验证的办法就一条，部署完先 curl key 文件，确认返回体就是 key 本身，再去提交。

## 每次发布都要手动推送怎么办，CI 自动提交怎么做

**现象** 手动 curl 推送，撑不过三篇文章。

**原因** 每次发布都靠手敲，迟早会漏，也不适合静态站频繁更新。

**修复** 我们在构建流程末尾加了一步，比对这次构建和上次构建的产物清单，拿到新增和修改的 HTML URL 列表，直接调 IndexNow。

Shell

```
# publish.sh 片段：收集新增 URL 并推送
NEW_URLS=$(git diff --name-only --diff-filter=AM HEAD~1 HEAD | grep '\.html$' \
  | sed 's|index\.html$||' | sed "s|^|https://blog.dujie.cc/|" | head -100)
if [ -n "$NEW_URLS" ]; then
  curl -sS -X POST "https://api.indexnow.org/IndexNow" \
    -H "Content-Type: application/json" \
    -d "{\"host\":\"blog.dujie.cc\",\"key\":\"$INDEXNOW_KEY\",\"keyLocation\":\"https://blog.dujie.cc/$INDEXNOW_KEY.txt\",\"urlList\":[$(echo "$NEW_URLS" | sed 's/.*/"&"/' | paste -sd,)]}"
fi
```

**验证** 单次 urlList 上限 10000 条，对个人博客来说这数字这辈子都碰不到。得留神的是 CI 环境变量里的 key 别打进构建日志。我们第一版把整个 JSON 都打出来了，GitHub Actions 日志里直接裸奔，后来改成只输出 URL 数量才算完。

## Bing 站长工具 CNAME 验证怎么过，26 秒通过算正常吗

**现象** key 文件搞定，只是拿到了提交资格，想在站长工具里看到收录数据，还得验证站点所有权。

**原因** Bing 支持好几种方式，我们选了 CNAME，理由也简单，DNS 本来就托管在 Cloudflare，加一条解析的事儿。

**修复** 流程就是，Bing 站长工具、添加站点、选 CNAME 验证、拿到类似 `7f3a9c2b1d.verify.bing.com` 的目标域名、在 DNS 加一条 CNAME 记录指向它、点验证。

**验证** 实测从点验证到显示通过，用了 26 秒。这速度有点出乎我意料。之前在另一个站上，Google 验证记录的刷新是按分钟计的。通过之后第一件事就是提交 sitemap。Bing 同样吃 sitemap.xml，IndexNow 和 sitemap 是互补关系，不是二选一。

## SubmitUrlBatch 返回 200 但响应体没有计数怎么看

**现象** IndexNow 协议之外，Bing 站长工具还提供 URL Submission API，适合精选提交，把最重要的页面单独再推一遍。我们拿 Node 脚本试了一次。

**原因** 全量推过之后，重点页面还想再补一遍，SubmitUrlBatch 适合做这种精选提交。

**修复** 用 Node 脚本调 SubmitUrlBatch。

JavaScript

```
const res = await fetch(
  "https://ssl.bing.com/webmaster/api.svc/json/SubmitUrlBatch?apikey=" + API_KEY,
  {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      siteUrl: "https://blog.dujie.cc/",
      urlList: urls, // 本次 24 条：18 篇文章 + 归档、标签、关于页
    }),
  }
);
console.log(res.status, await res.text());
```

**验证** 24 条全返回 200，响应体是 `{"d":null}`。对，Bing 这套 API 连个成功计数都不回你，状态码就是全部信息，别指望在响应体里找安慰。API Key 在站长工具后台生成，有每日配额（后台能看见），个人站点完全够用。提交时机上我们的经验是，文章发出来先 IndexNow 全量推，隔天再把还没被收录的 URL 用 SubmitUrlBatch 补一遍，相当于一个温和的重试。

## Google 不支持 IndexNow，新文章收录只能等怎么办

**现象** Google 不支持 IndexNow，新文章收录只能等。截至本文写作的时候，Google 不支持 IndexNow，别再在 CI 里给 Google 的 endpoint 发请求了，那边压根没这个接口。

**原因** Google 的收录入口和 IndexNow 不是一套东西，那边能用的还是老三样。

**修复** Google 的收录还是老三样。

- sitemap.xml，在 Search Console 提交，每次大版本发布后能在 GSC 里手动重新提交 sitemap
- URL 检查工具，顶部输入框粘新 URL，点请求编入索引，适合重点文章人工催一次
- 内链，新文章从首页、归档页三跳之内能点到，这是 Googlebot 发现它的自然路径

**验证** 收录耗时上，俩引擎的差距特别直观。同一批文章，Bing 通常在推送后 10-40 分钟内就出现收录记录，Google 那边，新域名冷启动期普遍 3-7 天，首页和关于页优先，长尾文章更慢。对比是这样。Bing 的提交方式是 IndexNow / SubmitUrlBatch，新文章收录耗时中位数约 25 分钟，数据反馈走站长工具 URL 检查，主动推送接口有。Google 的提交方式是 sitemap 加 GSC 手动，中位数约 4.5 天，数据反馈走 Search Console 网页收录，主动推送接口没有，得手动。

有个反直觉的经验，Google 对新站的观察期跟域名历史强相关，推送技术压缩不了。天天刷 GSC 没用，把内链和 sitemap 做扎实更实在，等域名信任度攒够了，收录速度自己就上来了。内链结构那块我们在 [静态博客 SEO 实战](static-blog-seo.html) 里写过，这儿不重复。

## 踩坑速查，遇到这些问题怎么快速修

| 问题 | 原因 | 修复 |
| --- | --- | --- |
| key 文件能访问但内容不是 key | SPA fallback 或 CDN 重写规则把 .txt 吞了 | 部署完先 curl key 文件，确认返回体就是 key 本身；给 .txt 精确匹配或排除 `/*.txt` |
| IndexNow 返 400 | key 里有非法字符，或者长度不在 8-127 之间 | 按 `[a-zA-Z0-9-]` 和长度要求改 key，错误信息含糊也要先查 key |
| 把 200 当收录 | 200 只代表引擎收到 | 记住中间还隔着爬取、质检、索引三道工序 |
| 给 Google 发 IndexNow | Google 不支持 IndexNow | Google 收录入口只有 GSC，走 sitemap、URL 检查、内链 |
| CI 日志泄漏 key | 把整个 JSON 或密钥打进日志 | 密钥只进环境变量，日志里只打 URL 条数 |
| 手动推送撑不过三篇 | 每次发布都要 curl | 构建流程末尾比对产物清单，自动调 IndexNow |
| Bing 验证站点所有权 | key 文件只拿到提交资格 | 站长工具选 CNAME，Cloudflare 加解析，实测 26 秒通过 |
| 精选页面想再推一遍 | IndexNow 全量推过 | 用 SubmitUrlBatch，24 条全 200，响应体 `{"d":null}` |
| Google 新文章收录慢 | 新域名冷启动，Google 不支持 IndexNow | sitemap 加 GSC 手动加内链，中位数约 4.5 天，Bing 约 25 分钟 |

IndexNow 是目前性价比最高的收录提交方案，半小时接上、零成本，Bing 侧收录从等天变成等分钟。预期要摆对，它解决的是通知，不是排名。Google 不支持 IndexNow 这事儿短期不会变，那边能做的就只有 sitemap、内链加耐心。接入顺序建议先 sitemap，再 IndexNow，再考虑 SubmitUrlBatch 这种精修手段。

✿

感谢阅读，希望这篇记录对你有用。
