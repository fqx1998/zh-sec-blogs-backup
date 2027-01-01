---
title: 香港服务器调用 OpenAI API 也许最佳实践
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/vKI8j3h0
published_at: '2026-11-25'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 在香港服务器上接入 OpenAI API，会遇到 403 unsupported_country_region_territory 的错误。为了绕过地区限制，我先后试了 Cloudflare Workers 和 Vercel
  Serverless Functions 做转发。结果 Cloudflar
license: 版权归原作者所有
content_hash: sha256:102962d60d394318beb2375ec8c3a4baf036421d2cbd1bd1ab00e099c344acd7
---

> **原文标题**：香港服务器调用 OpenAI API 也许最佳实践
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/vKI8j3h0>
> **发布日期**：2026-11-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted
*2026-11-25*

Updated
*2026-11-
25*

By
*mian*

*7~9 min*
read

在香港服务器上接入 OpenAI API，会遇到 403 `unsupported_country_region_territory` 的错误。为了绕过地区限制，我先后试了 Cloudflare Workers 和 Vercel Serverless Functions 做转发。结果 Cloudflare Workers 不行，Vercel 的新加坡区域可以。

## **为什么 Cloudflare Workers 不行**

我最早用的是 Workers，但即使在代码里指定了区域，请求依然会被 OpenAI 拦截。

原因是请求没有离开 Cloudflare 的网络。OpenAI 的 API 本身也托管在 Cloudflare 上（`api.openai.com` 的响应头里就是 `server: cloudflare`）。在 Workers 里请求 `api.openai.com` 时，请求并没有真正“离开” Cloudflare，地区判定会跟随最初的调用方，而不是 Worker 实际执行的机房。

我用 Durable Object 把发请求的位置钉在北美（`wnam`），也设置过 `placement.region`，还清除了 `cf-ipcountry`、`x-forwarded-for` 等请求头，结果都一样。用 `cdn-cgi/trace` 检查，得到的是 `colo=LAX`（机房在洛杉矶）、`loc=HK`（地区仍被判定为香港）。

## **改用 Vercel 新加坡区域**

Vercel 的函数运行在 AWS 上。在 `vercel.json` 里把函数固定在新加坡（`sin1`）区域，流量就会从 AWS 新加坡的 IP 发出。这是一个普通的公网请求，OpenAI 看到的地区就是新加坡。

### **配置方式**

在项目根目录的 `vercel.json` 中配置区域：

```
{
  "regions": ["sin1"],
  "functions": {
    "api/index.js": { "maxDuration": 300 }
  },
  "rewrites": [{ "source": "/:path*", "destination": "/api/index?__path=:path*" }]
}
```

`regions` 一定要显式指定，选一个 OpenAI 支持的地区。有人反馈函数部署在香港区域（`hkg1`）时，同样会返回 403。

部署后同样用 `cdn-cgi/trace` 检查，结果是 `loc=SG`。从香港服务器经它调用 OpenAI 返回 200，流式输出也正常。

### **代理逻辑**

函数做的事很简单：把 `https://xxx.vercel.app/<口令>/api.openai.com/v1/...` 转发到 `https://api.openai.com/v1/...`，同时去掉 `x-forwarded-*` 这类带来源信息的请求头。API Key 由调用方随请求带来，函数本身不存。为了不被别人当成公开代理，最好加一个口令，并给目标域名设白名单。

## **几个细节**

1. **响应压缩**： Node.js 的 `fetch` 会自动解压响应体，但会保留 `content-encoding` 响应头。原样返回的话，调用方会再解压一次，然后报错。

   - **解决**：请求时带上 `accept-encoding: identity`，转发响应时去掉 `content-encoding` 头。
2. **流式转发**： 用 Node.js 的 `fetch` 以流的形式转发请求体时，必须设置 `duplex: "half"`，否则会报错。另外要监听调用方的 `close` 事件，断开时及时取消上游请求，不然上游会继续生成，白白计费。
3. **WebSocket**： 如果要支持 OpenAI 的实时转写这类 WebSocket 功能，Vercel 需要导出 Node.js 的 `http.Server` 对象，才能处理 `Upgrade` 请求。我试过在 `vercel.json` 里按 `Upgrade` 头把请求分到两个函数，部署后不生效，最后只能用同一个 server 同时处理 HTTP 和 WebSocket。
4. **免费版限制**：

   - **时长**：单次请求最长 300 秒，流式输出和 WebSocket 都算在内，长连接要自己处理断线续接。
   - **大小**：请求体上限 4.5MB，长音频文件别走这里。

---

代码在这里：[intmian/platform - ai-proxy-vercel](https://github.com/intmian/platform/tree/master/workers/ai-proxy-vercel)

[从一开始的编程之路](/categories/从一开始的编程之路)

[serverless](/tags/serverless)

License:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Share

### Further Reading

[Dec 27, 2026

#### 用 GPT-Live、IM 与卡片单片机，打造专属于你的 AI Agnet助手

这篇文章记录我搭建个人本地 AI 助手 Christina 的工程实践：以本地 Codex 订阅为底座，拆出轻量主控与独立上下文专项；用微信 / 飞书长连接解决无公网 IP 的远程接入；最后用一台 M5Stack Cardputer Adv 搭配 GPT-Live，做成放在桌边的全双工语音与键盘终端](/archives/cWc1aGVQ)

[Dec 23, 2026

#### 记一次查到汇编与 CPU 里的 LuaJIT 偶现故障

背景 前阵子在一台 Windows x64 机器上遇到一个奇怪的 LuaJIT 报错： attempt to call local 'tb' (a table value)
把 table 当函数调，本来是写 Lua 很常见的低级错误。但翻开报错那一行，写的明明是 for k, v in pair](/archives/BuYCe15A)

[Nov 25, 2026

#### 香港服务器调用 OpenAI API 也许最佳实践

在香港服务器上接入 OpenAI API，会遇到 403 unsupported_country_region_territory 的错误。为了绕过地区限制，我先后试了 Cloudflare Workers 和 Vercel Serverless Functions 做转发。结果 Cloudflar](/archives/vKI8j3h0)

[OLDER

人类将何去何从](/archives/MvqqN8Fk)
[NEWER

用Apple Watch 睡眠数据建一套可解释的健康分析模型](/archives/mhCQUiwJ)
