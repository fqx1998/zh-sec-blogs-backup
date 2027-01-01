---
title: 为什么我用 Cloudflare 而不是传统服务器
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/76.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' Workers'
- ' 边缘计算'
- ' VPS'
summary: 为什么个人项目用 Cloudflare 而不是传统服务器。运维时间、免费额度怎么按形态分层、KV 写次数这条先撞的墙、国内访问的 Gitee 镜像兜底，以及 DO class 未声明、站长验证文件被 307 这些真踩过的坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:324c279eb9e9c6c1504e546aee5ab0dd8541cc8c614d9e6da0fc1e7b0ce017cb
---

> **原文标题**：为什么我用 Cloudflare 而不是传统服务器
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/76.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[架构](/category/%25E6%259E%25B6%25E6%259E%2584)

![](./images/01.webp)

渡劫·2026年12月3日·5 分钟

为什么个人项目用 Cloudflare 而不是传统服务器。运维时间、免费额度怎么按形态分层、KV 写次数这条先撞的墙、国内访问的 Gitee 镜像兜底，以及 DO class 未声明、站长验证文件被 307 这些真踩过的坑。

[![为什么我用 Cloudflare 而不是传统服务器](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-076.webp)

约 1,500 字5 分钟

老有人问我，好好的服务器不用，为啥全挪到 Cloudflare 上。机器钱那点根本排不上号。半夜的报警、过期的证书、忘了续的域名，还有国内访问绕路，这些才磨人。一年下来我把这套栈跑通了，月度账单还是 0。这篇说说为什么这么选，还有哪条额度会先撞墙。

## 运维被压成一份配置

一台 VPS 要操心的事有清单。系统更新、备份、证书续期、数据库主从，还得防着国内访问绕路。Workers、Pages、D1、KV、R2、Durable Objects 这一套把上面全换成绑定即用，请求在离用户最近的 PoP 执行，存储和计算同一家打通。博客和渡劫code 共用同一套边缘环境，改一个端，另一个端跟着受益。

绑定关系写在配置里，Worker 代码通过 `env` 访问，SDK 初始化那套完全省掉。

TypeScript

```
env: {
  DB: bindings.d1({ id: d1DatabaseId }),
  KV: bindings.kv({ id: kvNamespaceId }),
  R2: bindings.r2({ name: bucketName }),
  QUEUE: bindings.queue({ name: queueName }),
},
```

同一份配置里还定了运行时和行为。`compatibilityDate` 是 2026-02-17，flags 开了 `nodejs_compat`。定时任务每六小时跑一次，队列消费挂在同一个 Worker 上，`maxBatchSize` 是 10，`maxBatchTimeout` 是 5 秒，`maxRetries` 是 3。这些东西放在 VPS 上，得写好几个 crontab 和守护进程盯着。

## 免费额度按形态分层

先看一眼边界，数字以官方文档和 Dashboard 为准。

| 数据形态 | 放哪 | 额度边界 |
| --- | --- | --- |
| 静态页面、图片、CSS | Pages | 不限带宽和请求数 |
| API、鉴权、限流 | Workers | 10 万请求/天，单次 10ms CPU |
| 会话、热配置 | KV | 10 万读/天，1,000 写/天，1 GiB |
| 评论、关系数据 | D1 | 5 GiB，500 万行读/天 |
| 上传物、文件 | R2 | 10 GiB，出流量免费 |
| 单点协调、长连接 | DO | 按请求和 GB-s 时长 |

思路就一条，把不限量的产品用在最可能爆的流量形态上。博客三端静态站全放 Pages，动态 API 全走 Workers。R2 最被低估的是出流量永久免费，S3 那类存储的账单大头从来都不是存储，是流量，个人项目把用户上传和工作区文件放 R2，等于把最不可控的那笔成本归零。

Workers 那 10 万请求摊到每小时才四千多次，对个人项目是天文数字。要盯的是单次 10ms CPU，流式响应的拼装、大 JSON 序列化、没走索引的 join，都可能超。CPU 时间才是这里看不见的货币，请求数反倒只是明码标价的那个。

## 第一个会撞的墙是 KV 写

KV 的免费额度极度不对称，读 10 万一天，写只有 1,000 一天。我们把它用在三处，登录写 session、每次 API 请求写限流桶、登出删 session。坑就在中间那处，每调一次 API 就跟着写一次 KV。折算下来平均 86 秒才来一次请求就会顶到头，这比 Workers 请求数早得多撞墙，是全站第一个会满的额度。

预案有两个。限流计数降级到 isolate 本地内存，牺牲跨实例那点精度换零成本，个人站这个量级够用；或者 KV 写失败时干脆放行，限流就当尽力而为。限流组件自己成了单点，这是架构里挺尴尬的死法，所以这一项列进重点监控，撞墙之前就得看见曲线抬头。

KV 的最终一致性也得记着，写完最长约 60 秒才全球生效，同一个 key 并发写还可能互相覆盖。浏览量、点赞数这种精确计数必须放 D1 用 UPSERT，KV 只配做粗略限流那种丢几次也无所谓的场景。某个 key 真成了全站热点，比如全局计数器，别硬扛，挪进 Durable Objects 用串行内存累加，定时落库。

## 国内访问和站长验证

国内能不能访问，靠三端同步兜底。静态镜像走 Gitee Pages，边缘 API 由 Workers 直服，不做地域跳转。CF Pages、GitHub Pages、Gitee Pages 三端都返回 200，谁挂了还有一个顶着。

站长验证文件上栽过一次。配置里有这么一行。

TypeScript

```
assets: { htmlHandling: "none" },
```

它让 `/xxx.html` 直接返回文件本身，而不是 307 跳到无后缀路径。百度和 Google 的站长验证文件必须是 `.html` 且不可重定向，否则验证失败。默认值会跳转，验证就一直过不了，这类坑光看文档不明显，得自己踩一遍。

`compatibilityDate` 也别老改，它决定运行时行为版本，升级前先在预览部署里跑一遍测试。

## 踩坑记录

Durable Objects 的 class 如果用老办法声明，必须写进 `[[migrations]]` 才会实例化，漏配了运行时直接报 `No such class`。这个项目改走 `exports` 方式，DO 从 `cloudflare:workers` 拿，不需要绑定。有个代价，一旦按这种方式部署过，再想退回 migrations 那套配置会被拒，所以选型时得想清楚。

日常排错靠几个命令。`wrangler dev` 在本地把绑定全模拟一遍，断网也能写代码；怀疑边缘行为不对，加 `--remote` 连真实环境复现；线上看日志用 `wrangler tail --status error`，只留错误。

Shell

```
npx wrangler dev
npx wrangler dev --remote
npx wrangler tail --status error
```

发布一律走 GitHub Actions，别在本地 `wrangler deploy`。这样每次上线都有 commit、日志和回滚点能查。Dashboard 的用量页面当日报看，免费额度不是保证书，是悬崖边的护栏，知道每项用了百分之几，才知道哪条增长曲线会先撞上去。

## 唠到这儿

合计下来，选 Cloudflare 的理由很朴素，运维压缩成配置，成本压进免费档，状态按一致性分层放。它也有天花板，KV 的写次数、D1 的单写点、DO 的声明方式，都是要提前算清楚的账。算清楚之后，一个人也能把全球架构跑起来，半夜还能睡整觉。渡劫code 就是这么跑的，cone.dujie.cc 打开就能写，后端全在边缘上。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# Workers](/tag/Workers)[# 边缘计算](/tag/%25E8%25BE%25B9%25E7%25BC%2598%25E8%25AE%25A1%25E7%25AE%2597)[# VPS](/tag/VPS)
