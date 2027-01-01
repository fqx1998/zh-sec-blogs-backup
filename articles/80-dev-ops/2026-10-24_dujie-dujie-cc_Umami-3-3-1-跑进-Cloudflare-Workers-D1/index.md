---
title: Umami 3.3.1 跑进 Cloudflare Workers + D1
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/34.html
published_at: '2026-10-24'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 官方 Umami 不支持 Workers，Umami Cloud 要收费。选社区源码快照移植版，D1 零成本自建，配置改造、10057 报错、同域代理埋点、官方文档的构建与运行时变量区分，全流程实录。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:c26ce8f2297b63e716f6a85c7a8df1f2599c129450b9d20249be3b0cf828fdc6
---

> **原文标题**：Umami 3.3.1 跑进 Cloudflare Workers + D1
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/34.html>
> **发布日期**：2026-10-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年10月24日·3 分钟

官方 Umami 不支持 Workers，Umami Cloud 要收费。选社区源码快照移植版，D1 零成本自建，配置改造、10057 报错、同域代理埋点、官方文档的构建与运行时变量区分，全流程实录。

[![Umami 3.3.1 跑进 Cloudflare Workers + D1](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-034.webp)

约 900 字3 分钟

## 为什么是 Umami，为什么是 Cloudflare

新博客后台有块「近 30 天热门」面板，数据来自 Umami。官方的部署姿势是 Docker/Vercel + 外部 Postgres，要么就掏钱用 Umami Cloud。可我整个项目都跑在 Cloudflare 免费生态上，不想为一个统计服务再引入第二个平台。这篇记记我把 Umami 3.3.1 塞进 Cloudflare Workers + D1 的全过程。

## 选型，官方没有的路，走得稳吗

我先去翻了官方仓库，v3.x 已经不支持 Workers 了，v2 各个 tag 里也没有 Cloudflare 的部署目录。社区倒是有一个基于 Umami 3.3.1 官方源码快照的 Workers + D1 移植版（vinext + Drizzle，把 Prisma/Postgres 依赖去了），README 带 CI、迁移脚本和建管理员脚本，最后一次提交就在几天前。我选它跟「社区版更好」没关系，官方姿势要 Postgres，我想零成本又不引入新平台，这是唯一的路。

## 部署全过程

### 资源三分钟

D1 建库（migrations 自带）、Worker 名、自定义域，配置文件里改四个值，accountId、Worker name、domains、D1 id。迁移脚本里写死的数据库 id 也得一起换。

### 两个必须保密的密钥

`APP_SECRET`（签名令牌和访客 ID 派生）和 `TWO_FACTOR_ENCRYPTION_KEY`（两步验证密钥加密）都得用 `openssl rand -hex 32` 单独生成。文档特意提醒，TWO_FACTOR 密钥丢了，存过的两步验证凭据全作废，APP_SECRET 一换，所有登录态全失效。

### 首次部署的 10057 报错

直接 `cf deploy` 报 `cannot inherit bindings: no previous version exists`，Worker 第一次部署，没历史版本能继承 secrets。解法是部署时带上 `--secrets-file`，让密钥跟着第一次部署一起传上去。

### 数据流验证

前端埋点走的是同域代理，页面里是 `<script src="/stats.js">`，由博客 Worker 代理到 Umami。同域加载不怕广告拦截插件，跨域问题也一并绕开了。验证特直接，手动 POST 一条事件到代理端点，再查 D1 的 `website_event` 表，行数从 0 变 1，整条就通了。

## 接入博客，官方文档的两个坑

博客侧照着 flare-stack-blog 官方文档配，变量分两类。

- 构建时，`VITE_UMAMI_WEBSITE_ID` 打进客户端脚本，改了必须重新构建部署。
- 运行时，`UMAMI_WEBSITE_ID`、`UMAMI_SRC`、`UMAMI_USERNAME`、`UMAMI_PASSWORD` 自托管用账号密码认证（Cloud 版用 API Key），全是 Secret 类型。

> 最容易犯的错就是把运行时变量写成构建变量，站点本来跑得好好的，某次重新部署后统计悄悄没了。变量类型错了，功能不会马上坏，是等到下一次部署才坏。

## 现在的效果

统计后台在 stats.dujie.cc，博客每次访问实时落库到自己的 D1，数据全是自己的，成本为零。后台「近 30 天热门」随着真实访问自己就冒出数据了，文章热度排序也跟着动。

✿

感谢阅读，希望这篇记录对你有用。
