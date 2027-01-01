---
title: Pages Functions 和独立 Workers 在写法上有什么不同
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/103.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 静态站想加点动态能力，Pages Functions 和独立 Workers 到底选哪个，拿渡劫博客和渡劫code 跑了一年的真实分工唠唠，哪些能接着用，哪些得趁早分开。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:6e31df13cb0f06e73e4c0bce49a9bd9372c89ea0bff84184265822f965994018
---

> **原文标题**：Pages Functions 和独立 Workers 在写法上有什么不同
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/103.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[Cloudflare](/category/Cloudflare)

![](./images/01.webp)

渡劫·2026年12月12日·10 分钟

静态站想加点动态能力，Pages Functions 和独立 Workers 到底选哪个，拿渡劫博客和渡劫code 跑了一年的真实分工唠唠，哪些能接着用，哪些得趁早分开。

[![Pages Functions 和独立 Workers 在写法上有什么不同](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-103.webp)

约 3,000 字10 分钟

静态博客跑在 Cloudflare 上，早晚会遇到要给站点加动态能力的时刻。重定向、状态接口、评论 API、定时备份，每一件都不大，但放错地方就要付部署耦合、额度核算、灰度回滚上的代价。这篇把 Pages Functions 和独立 Workers 两条路的差异、真实项目里的分工、以及踩过的坑整理成可查的排查手册。如果你正在给静态站加第一个接口，或者纠结现有 Pages 项目要不要迁到 Workers，下面的判断线和修复步骤能直接用。

## Pages Functions 和独立 Workers 在写法上有什么不同

**现象** 要给静态站加一个 `/api/hello` 接口，两种项目结构都能做到，但文件放哪、怎么导出处理函数完全不一样。

**原因** 两者跑在同一套 Workers 运行时上，HTTP 场景下 API 几乎一样，差别在部署形态。Pages Functions 跟着 Pages 项目一起部署，文件即路由。独立 Workers 是单独一个 Worker 应用，自己配路由或者自定义域名。

**修复** Pages Functions 的写法是文件即路由，在 Pages 项目里放个 `functions/` 目录，文件路径决定路由，导出的 `onRequestGet`、`onRequestPost` 处理对应的方法。

TypeScript

```
// functions/api/hello.ts → /api/hello
export const onRequestGet: PagesFunction = async (ctx) => {
  return Response.json({ ok: true, ts: Date.now() });
};
```

也能上高级模式，在输出目录放个 `_worker.js`，让整个 Worker 接管 Pages 的全部请求，先匹配静态资产，再走你的逻辑，相当于「Pages 壳 + 完整 Worker」。

独立 Workers 就是常规 Worker 项目，`export default { fetch }`，自己配路由或者自定义域名，部署、版本、日志、回滚全跟 Pages 无关，跟静态站没有半毛钱关系。

**验证** 请求 `/api/hello` 能不能命中，全看文件路径和路由是否一一对应。路径写错，接口就是 404。

## 选型前先对照兼容矩阵，哪些能力 Pages 给不了

**现象** 项目写着写着发现要加 Cron、要消费队列、要原生 WebSocket，Pages Functions 突然不支持了。

**原因** 照 Cloudflare 官方兼容矩阵（2026 年 10 月核对的）捋，关键差异是这样。

| 能力 | Pages Functions | 独立 Workers |
| --- | --- | --- |
| 静态资产托管 | ✅ 原生，免费带宽 | ✅ Static Assets |
| Cron Triggers | ❌ 不支持 | ✅ 原生 |
| Queue 消费者 | ❌ 只能生产消息 | ✅ 原生 |
| Durable Objects | 🟡 类要写在独立 Worker 里 | ✅ 原生 |
| WebSocket | 🟡 仅高级模式 | ✅ 原生 |
| Workers Logs / Tail / Logpush | ❌ 有限 | ✅ 完整 |
| 灰度发布（Gradual Deployments） | ❌ | ✅ |
| 分支预览部署 | ✅ 原生 | 需 Workers Builds |
| _redirects / _headers 约定 | ✅ 原生 | 需代码实现 |

还有个更大的背景，Cloudflare 已经官宣 **Pages 进入维护模式**，新功能（Secrets Store、Workflows 这些）全只上 Workers，官方原话是「把 Pages 的能力逐步变成 Workers 的通用能力」。

**修复** 选型时先对着这张表勾一遍。有非 HTTP 触发器、DO、原生 WebSocket、完整日志需求，直接上独立 Workers，别等写到一半才发现 Pages 这条路走不通。

**验证** 现有的 Pages 项目放心接着用，Pages 明确说了长期支持。新起的项目多想一层时间维度，省得以后再迁一次。

## 博客站和产品 API 怎么分工

**现象** 渡劫博客和渡劫code 在 Cloudflare 上跑了一年，动态这块一开始也给我整懵过。两个站的需求完全不同，硬用一套方案会互相拖累。

**原因** 一个是静态站要打补丁，一个是产品要开 API，生命周期和触发器都不一样。

**修复** 渡劫博客主站（CF Pages 端）这么分。

- 静态资产、文章页、列表页、RSS 走 Pages 静态托管，免费带宽随便造
- 边缘补丁逻辑用 Pages Functions 高级模式做**整站 301 重写**，旧域名的请求按 Host 判断一下就跳到新域（详见 [域名迁移实战](blog-domain-migration.html)）
- 状态页数据接口用 `functions/status-data.json.ts` 读 KV 返回 JSON（见 [零成本监控体系](zero-cost-monitoring.html)）

评论 API（独立 Worker，api.dujie.cc）单拆出来有三个理由。

1. **三端共用**。博客三端部署里，Gitee、GitHub 端没有 Functions，就 CF 端有，API 必须独立于 Pages 存在，三端才能调同一套（架构见 [三端同步架构记](three-end-sync.html)）
2. **需要非 HTTP 触发器**。评论通知走 Queues 消费者、D1 备份走 Cron，这两样 Pages Functions 都不支持，没辙
3. **部署节奏不一样**。评论系统一周改三回，不该拖着博客构建一起发

渡劫code（全套独立 Workers）就更好说了，它本身是个应用，不是个站。AI Agent 循环跑在 DO 里、终端房间要原生 WebSocket、工作区文件要 R2 直传（见 [R2 预签名上传](r2-presigned-upload.html)），这些 Pages 要么不支持要么很别扭，没啥好纠结的。

**验证** 判断分工是否合理，看一条。这个接口是不是只服务当前这个站，是不是跟着 `git push` 一起发。答案是是，留 Pages。答案是否，拆 Worker。

## 怎么快速判断一段逻辑该放 Pages 还是 Workers

**现象** 写新接口时最常卡住的问题不是怎么写，而是放哪边。放错了，后面额度和部署都会来讨债。

**原因** 两边的 HTTP 写法几乎一样，容易只看代码不看运行时能力。

**修复** 用三条判断线过一遍。

1. **触发器是不是 HTTP？** 纯 HTTP 请求才进得了 Pages Functions。要 Cron、Queue 消费、邮件触发，一律独立 Workers，没有第二条路。
2. **逻辑的生命周期跟不跟站点绑一起？** 跟着 `git push` 一起发、只服务这个站的逻辑（重定向、header 注入、小表单、SSR 注水），进 Pages；独立演化、给好几个前端共用的 API，进 Workers。
3. **要不要 DO / 原生 WebSocket / 灰度 / 完整日志？** 要其中任何一个，进 Workers。Pages 的 DO 玩法要求类声明在独立 Worker 里，那简直脱裤子放屁。

**验证** 三条里只要有一条指向上 Workers，就别在 Pages 上硬凑。

## 新项目从零开始，为什么建议直接上 Workers Static Assets

**现象** 今天从零起一个带动态能力的静态站，按老经验会拆成「Pages + 独立 Worker」两个项目，部署和版本要维护两套。

**原因** Pages 已经进入维护模式，新能力全在 Workers 侧。同一个运行时下，Workers Static Assets 能把静态资产加 Worker 逻辑放进一个项目，Cron、Queue、DO、WebSocket、灰度发布、Workers Logs 全都有。

**修复** 直接选 Workers Static Assets，不用再拆什么「Pages + 独立 Worker」。代价是丢了 Pages 两个原生便利，`_redirects`/`_headers` 约定文件（得用代码或 Cloudflare 规则实现）、开箱即用的分支预览（得用 Workers Builds 补）。

**验证** 对个人项目来说，这俩便利远不如「一套通吃」值钱。存量的 Pages 项目（比如本站）接着用，主动去迁纯属自找麻烦。

## `_worker.js` 接管全站后整站 502 怎么救

**现象** 高级模式下用 `_worker.js` 接管一切，第一版重写脚本写崩了，整站 502。

**原因** 高级模式下静态资产的 404 逻辑、缓存逻辑都得自己写。脚本一崩，静态资产也跟着不可用。

**修复** 靠 Pages 部署历史一键回滚救回来。写 `_worker.js` 时先把静态资产的兜底逻辑补齐，再动重写规则。

**验证** 回滚后站点恢复访问。Pages 的部署历史这次真救了命，也是它到现在唯一让我舍不得搬去 Workers 的点。

## Functions 的请求额度怎么算，高 QPS 逻辑别往里塞

**现象** 把高 QPS 逻辑塞进 Functions，额度烧得比想象的还快。

**原因** Pages 的静态请求不计入 Workers 请求额度（免费带宽），但 Functions 请求计入，免费 10 万/天全账户共享。

**修复** Functions 只放低频的边缘逻辑，重定向、header 注入、小表单这类。高 QPS 接口拆独立 Worker，额度和部署都分开算。

**验证** 上线前先估一下日请求量，对照 10 万/天的共享额度，别等跑爆了才发现。

## 改一行 Functions 要等整站构建，部署耦合怎么破

**现象** 改一行 Functions 也得等整个 Pages 构建完，我们博客构建 40–90 秒。急性子能被来回折磨疯。

**原因** Pages Functions 跟 Pages 项目一起部署，构建和发布是同一条流水线。

**修复** 独立演化、改得频繁的 API 拆独立 Worker，`wrangler deploy` 三秒就发。这也是评论 API 拆独立 Worker 没说出口的原因。

**验证** 看这个接口的改动频率。一周改三回的，留在 Pages 里就是给自己找等待。

## 本地开发命令和函数路由写错了怎么排查

**现象** 两个项目的 dev 脚本搞混，CI 里跑错命令。函数路由大小写敏感、动态段用方括号，从 Next.js 转过来的人容易按文件系统那套直觉写错。

**原因** Pages 用 `wrangler pages dev ./dist`，Worker 用 `wrangler dev`，两套命令不能互换。路由规则也不一样，动态段要写成 `functions/api/posts/[slug].ts`。

**修复** 两个项目的 dev 脚本别搞混，CI 里更要写清楚。路由按 Pages Functions 的约定写，大小写和方括号都别按 Next.js 的习惯来。

**验证** 本地起服务后直接打对应路径，404 先查文件名大小写和方括号。

## 想灰度发布和秒级回滚，Pages 给不了怎么办

**现象** 独立开发者上线也得讲灰度，先放 10% 流量用新代码，错误率没涨再全量。Pages 上找不到对应的切流能力。

**原因** Workers 原生支持 Gradual Deployments，一条 `wrangler versions upload` 加 `wrangler gradual-deployments create` 就能按百分比切流，出问题秒级退回上个版本。Pages 没这能力，它的「灰度」是分支预览部署，能看不能切流，生产回滚靠部署历史整体回退。

**修复** 要灰度就把服务放 Workers。评论 Worker 只要动鉴权就走灰度，这能力在 Pages 上要么没有要么很笨。

**验证** 先切 10% 流量，盯错误率，没涨再全量。选型时把这跟安全边际搁一块儿掂量，**能灰度发布的系统，才敢频繁发布**。

## 两者是竞争关系还是分层

Pages Functions 是「站的边缘层」，独立 Workers 是「产品的 API 层」，不是竞争关系。纯 HTTP 的逻辑两边都能写，真正的分水岭在非 HTTP 能力和部署节奏上。再算上 Pages 已经进维护模式、投资全转向 Workers，落地的建议就三条。存量 Pages 接着用，别瞎折腾迁移。新项目直接 Workers Static Assets。要定时、队列、DO 那部分，从第一天就丢进独立 Worker。这条线划清楚，架构这事至少能少吵一半的架。

## 速查

| 遇到的问题 | 解法 |
| --- | --- |
| 静态站要加重定向、header 注入、小表单、SSR 注水 | Pages Functions，跟着 Pages 项目一起部署 |
| 要开产品 API、给多个前端共用 | 独立 Workers，自己配路由或自定义域名 |
| 要 Cron、Queue 消费、邮件触发 | 独立 Workers，Pages Functions 只支持 HTTP |
| 要 DO、原生 WebSocket、灰度、完整日志 | 独立 Workers，Pages 要么不支持要么很别扭 |
| 新项目从零开始 | Workers Static Assets，一套通吃 |
| 存量 Pages 项目 | 接着用，Pages 明确长期支持，别主动迁 |
| `_worker.js` 写崩导致整站 502 | Pages 部署历史一键回滚，补齐静态资产兜底逻辑再动重写 |
| Functions 额度烧得比想象快 | 静态请求不计额度，Functions 请求计入，免费 10 万/天全账户共享，高 QPS 逻辑拆出去 |
| 改一行要等整站构建 40–90 秒 | 高频改的 API 拆独立 Worker，`wrangler deploy` 三秒发 |
| 本地 dev 命令混了 | Pages 用 `wrangler pages dev ./dist`，Worker 用 `wrangler dev` |
| 函数路由 404 | 大小写敏感，动态段写 `functions/api/posts/[slug].ts` |
| 上线要灰度、要秒级回滚 | Workers Gradual Deployments，`wrangler versions upload` 加 `wrangler gradual-deployments create` |

✿

感谢阅读，希望这篇记录对你有用。
