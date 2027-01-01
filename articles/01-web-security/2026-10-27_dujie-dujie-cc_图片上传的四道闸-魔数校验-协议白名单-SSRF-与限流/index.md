---
title: 图片上传的四道闸：魔数校验、协议白名单、SSRF 与限流
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/39.html
published_at: '2026-10-27'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- ' Cloudflare'
- ' Workers'
- ' 安全'
summary: 只看 MIME 能被改名绕过，z.string().url() 会放行 javascript:。记录文件头魔数校验、httpUrlSchema 协议白名单、抓取内网地址拦截、RateLimiter 限流与完整 CSP 的落地和实测。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:1a0873cfae58d12b8a3a7fbf925282090222380e3ede55228477efa4e80d5ba9
---

> **原文标题**：图片上传的四道闸：魔数校验、协议白名单、SSRF 与限流
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/39.html>
> **发布日期**：2026-10-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工程实践](/category/%25E5%25B7%25A5%25E7%25A8%258B%25E5%25AE%259E%25E8%25B7%25B5)

![](./images/01.webp)

渡劫·2026年10月27日·4 分钟

只看 MIME 能被改名绕过，z.string().url() 会放行 javascript:。记录文件头魔数校验、httpUrlSchema 协议白名单、抓取内网地址拦截、RateLimiter 限流与完整 CSP 的落地和实测。

[![图片上传的四道闸：魔数校验、协议白名单、SSRF 与限流](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-039.webp)

约 1,200 字4 分钟

跟你说，图片上传这块我一开始真没当回事，后来才发现它是最容易被钻空子的地方。最开始那版校验只看 MIME 声明，前端传啥 Content-Type 我就信啥，它说这是 png 我就当 png。外链校验更省心，直接一个 z.string().url()，结果 `javascript:` 和 `data:` 也能大摇大摆地过。我操，这一轮下来我把上传这一整条流程拆成四道闸，挨个堵。

## 第一道，文件头魔数，不信 MIME

先把第一道。你要是把一个 .html 改名成 .png，再声明成 image/png，只看 MIME 的校验直接就放行了，我一开始就是这么被人糊弄的。到底啥格式，得看文件头那几个字节，这玩意儿作不了假。

TypeScript

```
const magic = new Uint8Array(await file.slice(0, 12).arrayBuffer());
const isJpeg = magic[0] === 0xff && magic[1] === 0xd8 && magic[2] === 0xff;
const isPng  = magic[0] === 0x89 && magic[1] === 0x50 && magic[2] === 0x4e && magic[3] === 0x47;
const isGif  = magic[0] === 0x47 && magic[1] === 0x49 && magic[2] === 0x46;
const isWebp = magic[8] === 0x57 && magic[9] === 0x45 && magic[10] === 0x42 && magic[11] === 0x50;
if (![isJpeg, isPng, isGif, isWebp].some(Boolean)) return new Response("Unsupported", { status: 415 });
```

对不上就直接 415 打回去，连 R2 都不让它落。就这么着，文件名和 MIME 就算伪装得再像，也进不来。

## 第二道，只允许 http/https

第二道，协议这块我也踩了坑。z.string().url() 这玩意儿，它只管「能不能被当成 URL 解析」，不管「跳过去安不安全」，所以 `javascript:alert(1)` 和 `data:text/html,...` 都能过，你说坑不坑。后来我统一换成了 httpUrlSchema，协议白名单里就剩 http 和 https 俩，别的全挡外面。

TypeScript

```
export const httpUrlSchema = z.string().url().refine((v) => {
  const u = new URL(v);
  return u.protocol === "http:" || u.protocol === "https:";
}, "Only http/https allowed");
```

我实测了一下，`javascript:alert(1)` 和 `data:text/html,<script>` 都返回 400，稳了。

## 第三道，抓取目标要挡内网（SSRF）

第三道是防 SSRF，就是抓友链那块。抓取是服务端自己发起的，你要是只校验个格式，人家把 feed_url 指到 localhost 或者 10.x，Worker 就傻乎乎地帮你去访问内网了。现在抓取之前我先把主机名解析出来，私有地址一律拒绝，平台那边还叠了一层 global_fetch_strictly_public，双保险。

- 拒绝 localhost、127.0.0.0/8、10.0.0.0/8、192.168.0.0/16、169.254.0.0/16、`::1`
- 只允许 http/https，跟随重定向上限 3 次
- 抓取超时 8 秒，失败了就写个 fetch_error，也不重试去轰炸人家站点

## 第四道，限流与完整 CSP

第四道，限流加完整的 CSP。上传频率我是拿 Durable Object 做的计数器，每个用户 10 分钟 20 张，超了就 429。CSP 那边管的是脚本、图片、连接和 iframe 从哪儿来，challenges.cloudflare.com、clarity、music.163.com 这几个加进白名单，剩下的一律拒绝。

http

```
content-security-policy:
  default-src 'self';
  script-src 'self' 'unsafe-inline' 'unsafe-eval'
    https://challenges.cloudflare.com https://www.clarity.ms;
  img-src 'self' data: blob: https:;
  frame-src https://challenges.cloudflare.com https://music.163.com;
  object-src 'none'; base-uri 'self'; frame-ancestors 'none'
```

顺手还把 Referrer-Policy、Permissions-Policy（摄像头、麦克风、定位、支付、USB 全给禁了）、COOP 和 X-DNS-Prefetch-Control 也补齐了。

## 还有个坑没填上

不过到这儿还剩一个坑没填上。我代码里明明生成了完整的 CSP，线上返回的还是 Cloudflare 边缘那条简版的 frame-ancestors 'none'，说明有 Transform Rule 在 Worker 之后把响应头给重写了。要么把那条规则删了，要么把完整策略贴进去，二选一，反正得处理一个。

> 反正就一句话，别以为加个后缀白名单就万事大吉了。魔数管文件本身，协议白名单管跳转，内网校验管服务端请求，限流和 CSP 管滥用，四道闸各管各的一段，少哪一段都给人留了空子。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# Workers](/tag/Workers)[# 安全](/tag/%25E5%25AE%2589%25E5%2585%25A8)
