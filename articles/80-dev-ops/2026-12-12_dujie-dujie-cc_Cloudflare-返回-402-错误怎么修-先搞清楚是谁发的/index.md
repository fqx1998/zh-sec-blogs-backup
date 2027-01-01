---
title: Cloudflare 返回 402 错误怎么修，先搞清楚是谁发的
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/82.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' Hono'
- ' 调试'
summary: 看到 402 就翻 Cloudflare 文档，多半会扑空。402 是保留状态码，含义由发它的人自己定。这篇讲怎么在三步内定位 402 到底来自源站、边缘策略还是你自己的 Worker，再对症修。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:355207dbae1e068a5d56b358ef9e490c38920a3c580d90941b3aa4efbb232b8b
---

> **原文标题**：Cloudflare 返回 402 错误怎么修，先搞清楚是谁发的
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/82.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[Cloudflare](/category/Cloudflare)

![](./images/01.webp)

渡劫·2026年12月12日·4 分钟

看到 402 就翻 Cloudflare 文档，多半会扑空。402 是保留状态码，含义由发它的人自己定。这篇讲怎么在三步内定位 402 到底来自源站、边缘策略还是你自己的 Worker，再对症修。

[![Cloudflare 返回 402 错误怎么修，先搞清楚是谁发的](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-082.webp)

约 1,200 字4 分钟

碰到 402 的第一反应，通常是去搜 Cloudflare 的错误码文档。搜不到，因为 Cloudflare 对外展示的自家错误是 1xxx 那一串，1020、1027，或者 403、429、52x。402 不在其中。

这不是 Cloudflare 漏写了文档。402 Payment Required 在 HTTP 规范里是保留状态码，只说留着以后用，没规定它长什么样、代表什么。所以任何一个 402 的含义，都是发它的那个应用自己定义的。看到响应头里 `server: cloudflare` 加上 402，只能说明请求经过了 Cloudflare，不能说明 402 是 Cloudflare 发的。

修之前先做一件事，判断这串 402 到底是谁吐出来的。这一步做错，后面全是白忙。

## 先定位 402 是谁发的

**现象** 访问某个地址拿到 402，页面可能是 Cloudflare 风格，也可能是别的应用文案，响应头带 `cf-ray`。

**原因** 402 的常见来源有三个。源站应用用它表示余额或配额耗尽，经 Cloudflare 原样透传；站点自己的 Worker 里写了 `new Response(..., {status: 402})`；再就是 Cloudflare 的 Pay Per Crawl 策略，对没付费的 AI 爬虫返回 402，不过这个默认关着。

**定位** 先看完整响应头和响应体，再换 UA 复测。

Shell

```
# 看完整响应头，重点关注 cf-mitigated / retry-after / www-authenticate
curl -sS -D - -o /tmp/b.html -A 'Mozilla/5.0 (compatible; Probe/1.0)' \
  https://TARGET/path | tr -d '\r'

# 看响应体是 Cloudflare 模板还是源站文案
head -c 800 /tmp/b.html

# 换 UA 和无 UA 各测一次，判断是否跟爬虫识别有关
curl -sS -o /dev/null -w '%{http_code}\n' https://TARGET/path
curl -sS -o /dev/null -w '%{http_code}\n' -A '' https://TARGET/path

# 看 robots 里有没有 AI 爬虫或付费信号声明
curl -sS https://TARGET/robots.txt | grep -iE 'crawler|ai|content-signal|pay'
```

**验证** 想下最终结论，得在 Cloudflare 控制台用 GraphQL Analytics 同时取 `edgeResponseStatus` 和 `originResponseStatus`。边缘和源站都是 402，就是源站发的；边缘是 402 而源站为空或对不上，就是边缘侧的策略或 Worker 发的。这是唯一能定性的证据，其余都算推测。

## 源站发的 402 怎么修

**现象** 上面查出来边缘和源站状态码一致，响应体是应用自己的文案，比如余额不足、套餐到期。

**原因** 402 来自你的服务端业务逻辑，Cloudflare 只是透传。

**修复** 去业务侧解决，缴费、续套餐、修正配额判断逻辑。Cloudflare 这一层不用动。如果 402 是某个第三方 API 返回的，检查调用方的密钥和额度。

**验证** 源站直接请求一次拿到 200，再走 Cloudflare 请求一次也应该是 200。

## 自己的 Worker 返回 402 怎么修

**现象** 边缘是 402，源站对不上，你能在 Worker 代码里搜到 `status: 402`。

**原因** 代码里主动返回了这个状态，常见于自己做访问控制或付费墙。

**修复** 改 Worker 里的判断逻辑或把它返回的状态码换成更合适的，比如未授权用 401、禁止用 403。改完重新部署。

**验证** 部署完用不同的请求条件各测一次，确认返回码符合预期。

## Pay Per Crawl 导致的 402 怎么修

**现象** 只有 AI 爬虫的请求拿到 402，普通浏览器正常，robots 里可能有相关声明。

**原因** 站点开了按次抓取的付费策略，对未付费的 agent 返回 402。

**修复** 走站点的付费协议，或者用经过认证的 agent 身份访问。这类策略默认关闭，如果是你自己误开的，去控制台关掉即可。别去想办法绕过它，那是产品协议层面的东西。

**验证** 换成认证身份或关掉策略后，用同样的爬虫 UA 复测拿到 200。

## 还有一种情况是你记错了状态码

**现象** 日志或监控里记着 402，但复现不出来，实际返回的是 429 或 403。

**原因** 客户端或日志系统把状态码记错了，这种事比想象中常见。

**修复** 用 `curl -w '%{http_code}'` 拿一次真实状态码，修正日志或监控的配置。

**验证** 日志里的码和 curl 实测的码一致。

## 速查

| 谁发的 402 | 判断依据 | 修法 |
| --- | --- | --- |
| 源站应用 | 边缘和源站状态码都是 402 | 修业务侧的余额或配额 |
| 自己的 Worker | 边缘 402，代码里能搜到 | 改代码返回码并重新部署 |
| Pay Per Crawl | 只有 AI 爬虫拿到 | 付费或认证，误开则关闭策略 |
| 日志记错 | 复现不出来，实测是别的码 | 修正客户端或监控配置 |

402 本身不告诉你任何信息，它就是个空壳。真正能修好问题的是先分清谁发的，再去对应的那层动手。下次看到它，先别翻 Cloudflare 文档，先跑一遍定位命令。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# Hono](/tag/Hono)[# 调试](/tag/%25E8%25B0%2583%25E8%25AF%2595)
