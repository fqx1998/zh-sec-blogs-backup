---
title: 使用 EdgeOne 加速 Cloudflare Workers
author: LynxFrost
blog_name: RF极客日志
blog_url: https://blog.itrf.cn/
source_url: https://blog.itrf.cn/posts/6a9f
published_at: '2026-09-08'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- EdgeOne
- Cloudflare Workers
- 编程技术
- 软件开发
- 前端开发
- 后端开发
- 算法设计
- 开源项目
- 个人博客
- 人工智能
- 大数据
- 云计算
summary: 使用 EdgeOne 加速 Cloudflare Workers，解决直接回源导致的 522 报错，减少 CF 请求次数
license: 版权归原作者所有
content_hash: sha256:ce164ba253fdb0c5cdc4f6cfdce824ad531e27567e18da4ffe62d04af9057ac7
---

> **原文标题**：使用 EdgeOne 加速 Cloudflare Workers
> **作者 / 博客**：LynxFrost（[RF极客日志](https://blog.itrf.cn/)）
> **原文链接**：<https://blog.itrf.cn/posts/6a9f>
> **发布日期**：2026-09-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[学习心得](/categories/%E5%AD%A6%E4%B9%A0%E5%BF%83%E5%BE%97/)[零碎知识](/tags/%E9%9B%B6%E7%A2%8E%E7%9F%A5%E8%AF%86/)LynxFrost2026-09-082026-11-19

## 问题复现

使用 Cloudflare Workers 部署图床，想用 EdgeOne 加速 Worker。直接回源 xxx.workers.dev 域名，会出现 522 报错。

## 问题分析

先厘清一个关键点：这个 522 是 EdgeOne 返回的（回源连接超时），不是 Cloudflare 返回的。

EdgeOne 节点向 Cloudflare 发起回源连接时，在握手阶段就发生了超时失败，请求甚至还没到达 HTTP 七层，所以 Cloudflare 也没有机会返回 403、429 这类状态码。只有底层连接建立成功，后续被 WAF、限流等策略拦截时，Cloudflare 才会返回 4xx 状态码，再由 EdgeOne 透传给用户。

一开始我惯性以为和 Vercel 场景一样，是回源 Host 头配置不对导致的，调试之后发现并不是 Host 的问题。就算回源重写 Host 为 xxx.workers.dev，依然无法正常访问。

推测根源在于 xxx.workers.dev 与普通托管站点在底层路由路径、共享域名风控以及跨境链路上的差异：xxx.workers.dev 本身在跨境网络中丢包和干扰较为严重，且对云厂商、CDN 机房 IP 的回源连接限制更严格，导致 EdgeOne 回源时极易握手超时，抛出 522。

> 另外实测：给 Worker 绑定 Custom Domain 之后再交给 EdgeOne 回源，效果和直接回源 xxx.workers.dev 没有本质区别，同样容易 522，这个方案在 EO 回源场景下不可用。
> 原因不是“自定义域名”本身有问题，而是 Custom Domain 在路由和连接处理上似乎与 xxx.workers.dev 走了类似的策略，依然容易触发回源超时。

## 解决方案

准备一个托管在 Cloudflare 的域名作为中转域名，通过 **Route 路由** 的方式，让流量先接入 Cloudflare 普通托管站点，七层再转发到 Worker。再由 EdgeOne 加速这个中转域名，实测可以有效绕开直接回源的 522 问题。

> 核心思路：借助托管站点的 Route 路由改变流量接入方式，中转域名只是载体，并不代表拥有风控豁免，只是握手成功率比直接回源 xxx.workers.dev 或 Custom Domain 高得多。

具体配置步骤如下：

1. 在 Cloudflare 托管域名下添加一条子域名解析，记录类型选 **AAAA**，记录值填 `100::`，**必须开启橙云代理**；
2. 在 Workers 的 **Routes** 里添加这条中转域名路由，绑定图床 Worker；

> 重点：是添加 **Route 路由**，不是 Worker 的 Custom Domain。Route 模式下，流量会先进入普通站点的边缘接入层，七层匹配路由后再交给 Worker 执行。

1. EdgeOne 接入对外加速域名，回源协议选 HTTPS，回源地址、回源 HOST 以及回源 SNI 均填写中转域名（或将 SNI 设为跟随回源 HOST）。

## 总结

直接回源 xxx.workers.dev 或 Worker Custom Domain 时，受限于跨境链路干扰及底层路由/风控策略，EdgeOne 极易发生回源连接超时，导致 EO 侧抛出 522。

改用 **Route 方案（CF 托管子域名 + AAAA 记录 `100::` + 橙云代理）** 后，流量先接入普通托管站点，七层再匹配路由转发给 Worker，实测回源握手成功率明显更高。配合 EdgeOne 的缓存策略，命中缓存的请求不再经过 Cloudflare，既提升了国内访问速度，也能有效节约 Worker 调用次数。
