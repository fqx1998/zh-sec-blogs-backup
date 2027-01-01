---
title: 统一 API 网关：三个项目后端合并成 api.dujie.cc
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/33.html
published_at: '2026-10-24'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 博客、图床、友链检测各自一个 Worker，每加项目多一套域名和密钥。这篇记录合并成单一 Hono 网关的全过程，模块挂载、安全清单、部署 API 的三个坑、48 小时并行回滚策略。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:aaf781b0eed75a5a8e1e48946761bc3ce4797399a41d10d11f69cfc953029e96
---

> **原文标题**：统一 API 网关：三个项目后端合并成 api.dujie.cc
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/33.html>
> **发布日期**：2026-10-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年10月24日·3 分钟

博客、图床、友链检测各自一个 Worker，每加项目多一套域名和密钥。这篇记录合并成单一 Hono 网关的全过程，模块挂载、安全清单、部署 API 的三个坑、48 小时并行回滚策略。

[![统一 API 网关：三个项目后端合并成 api.dujie.cc](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-033.webp)

约 900 字3 分钟

## 从三个后端到一个入口

那会儿我正琢磨着把开源 CMS 迁过来，迁之前后端是这么个德行。博客互动（评论、点赞、浏览量）一个 Worker，图床一个 Worker，友链检测又一个 Worker。每加一个项目，就多一个 Worker、多绑一套域名、多一处密钥要管，烦得要死。这篇就唠唠我怎么把它们塞进一个网关 `api.dujie.cc` 里的。

## 设计，一个 Worker 装所有模块

网关我用 Hono 挂了三个模块，以后再来新项目，就加个路由文件夹的事，不用再新建一个 Worker。

纯文本

```
/blog/*   → 评论、点赞、浏览量、说说（自 dujiecode 迁移）
/media/*  → 图床读写（自 dujie-media 迁移）
/link/*   → 友链健康检测（edgelink 重建）
/healthz  → 健康检查
```

## 安全清单，一样都不能少

安全这块我是真不敢省，一样一样都得有。

- CORS 白名单，写接口只放自己的域名，Origin 不在名单里就不带 CORS 头。静态资源那种 GET 放宽点。
- per-IP 限流，靠 KV 跨实例计数，写接口 60 秒 30 次，超了就 429。
- 安全响应头，中间件统一加上 X-Content-Type-Options、Referrer-Policy、X-Frame-Options。
- 密钥全 Secret 化，上传令牌、Turnstile 密钥全部 secret 绑定，代码里一个明文都不留。

## 部署时踩的三个 API 坑

真正让我挠头的，是部署时候踩的三个 API 坑。

### plain_text 绑定的字段名

Worker 上传的 metadata 里，plain_text 类型绑定的字段是 `text` 不是 `value`，KV 绑定的字段是 `namespace_id` 不是 `id`。这些差异文档里藏得死死的，我只能靠报错一个一个试出来。

### DNS 占位加路由接管

自定义域给 Worker 用的时候，DNS 记录内容随便填（占位 IP 192.0.2.1），关键是 Proxied 得开着，然后再建个 Worker Route 把 `api.dujie.cc/*` 指到网关上。

### 空仓库的 Git API

往空私库推代码，Git Data API 的 blob 上传会报 409，空仓库没有基线。得先走 Contents API 放个 README 把分支初始化了，再走 Data API。

## 回滚策略

切换我没敢一刀切，是并着跑的。旧 Worker 留 48 小时，前端带个「新地址失败自动退回旧地址」的降级逻辑。网关跑稳了再把旧的退役。每次迭代代码都进 GitHub 私库，回滚就是 revert 一下再重新部署。

上线之后验证特简单，`/healthz` 返回全绿，各模块探针都拿到真数据（存量评论浏览量原样读出来、友链检测真出延迟数据、图床直读 200）。

合并后端最大的好处，是脑子不用记那么多份了，省资源反倒排不上号。一份密钥、一份日志、一处部署。

✿

感谢阅读，希望这篇记录对你有用。
