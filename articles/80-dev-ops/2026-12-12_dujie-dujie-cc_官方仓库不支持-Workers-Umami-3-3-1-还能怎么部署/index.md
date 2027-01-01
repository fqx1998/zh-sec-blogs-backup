---
title: 官方仓库不支持 Workers，Umami 3.3.1 还能怎么部署
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/117.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 官方 Umami 不支持 Workers，Umami Cloud 要收费。选社区源码快照移植版，D1 零成本自建，配置改造、10057 报错、同域代理埋点、官方文档的构建与运行时变量区分，全流程实录。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:5c7ae65f29f4bced38f7e38863562d16e72ced2def26c140cd7405f71d15b308
---

> **原文标题**：官方仓库不支持 Workers，Umami 3.3.1 还能怎么部署
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/117.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月12日·6 分钟

官方 Umami 不支持 Workers，Umami Cloud 要收费。选社区源码快照移植版，D1 零成本自建，配置改造、10057 报错、同域代理埋点、官方文档的构建与运行时变量区分，全流程实录。

[![官方仓库不支持 Workers，Umami 3.3.1 还能怎么部署](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-117.webp)

约 1,800 字6 分钟

把 Umami 3.3.1 部署进 Cloudflare Workers + D1，会遇到几个不太显眼但很致命的问题。如果你的博客或 side project 整个跑在 Cloudflare 免费生态上，不想为了一个统计服务再拉一个 Postgres 或者多开一个平台，这篇的路径可以直接照抄。密钥怎么生成、首次部署的报错怎么绕、数据怎么确认真的落库、博客侧变量配错会在什么时候爆，都是踩过之后才写下来的。

## 官方仓库不支持 Workers，Umami 3.3.1 还能怎么部署

**现象**。新博客后台需要一块「近 30 天热门」面板，数据来自 Umami。官方给的部署姿势是 Docker/Vercel 加外部 Postgres，要么就掏钱用 Umami Cloud。可整个项目都跑在 Cloudflare 免费生态上，不想为一个统计服务再引入第二个平台。

**原因**。翻官方仓库就能确认，v3.x 已经不支持 Workers 了，v2 各个 tag 里也没有 Cloudflare 的部署目录。官方路线就是要一个外部 Postgres。

**修复**。社区有一个基于 Umami 3.3.1 官方源码快照的 Workers + D1 移植版，技术栈是 vinext + Drizzle，把 Prisma/Postgres 依赖去掉了，README 带 CI、迁移脚本和建管理员脚本。选它跟「社区版更好」没关系，官方姿势要 Postgres，想零成本又不引入新平台，这是唯一的路。

**验证**。判断这个移植版能不能跟得上，看两件事就够了，README 里的 CI、迁移脚本、建管理员脚本是否齐全，以及最后一次提交时间。原文这一版最后一次提交就在几天前，还在活跃维护。

## 配置文件里要改哪几个值，迁移脚本为什么也得跟着改

**现象**。D1 建库、Worker 名、自定义域这些资源都要落进配置文件，少改一处就跑不起来。

**原因**。这套移植版的配置分散在两个地方，配置文件管部署目标，迁移脚本管数据库连接，两边各自写死了一份数据库 id。

**修复**。配置文件里改四个值，`accountId`、Worker name、`domains`、D1 id。D1 建库时 migrations 是自带的，不用自己写。迁移脚本里写死的数据库 id 也得一起换掉。

**验证**。确认配置文件和迁移脚本里的 D1 id 是同一个，迁移才会落到新建的那个库上，而不是打到别处。

## APP_SECRET 和 TWO_FACTOR_ENCRYPTION_KEY 怎么生成，弄丢了会怎样

**现象**。部署前有两个必须保密的密钥要填，`APP_SECRET` 和 `TWO_FACTOR_ENCRYPTION_KEY`。

**原因**。这两个密钥职责不同。`APP_SECRET` 负责签名令牌和访客 ID 派生，`TWO_FACTOR_ENCRYPTION_KEY` 负责两步验证密钥的加密。文档特意提醒过后果，TWO_FACTOR 密钥丢了，存过的两步验证凭据全作废；APP_SECRET 一换，所有登录态全失效。

**修复**。两个都用 `openssl rand -hex 32` 单独生成，不要图省事复用同一个值。

Shell

```
openssl rand -hex 32
```

生成完各自存好，别只留在部署命令的历史记录里。

**验证**。这一步没有报错可看，只能靠备份。密钥一旦丢失或更换，对应的凭据和登录态就是不可逆地作废，所以生成之后先存进密码管理器再往下走。

## 首次 cf deploy 报 10057，cannot inherit bindings 怎么解

**现象**。配置都填好了，直接 `cf deploy` 报错，提示 `cannot inherit bindings: no previous version exists`，错误码 10057。

**原因**。Worker 是第一次部署，Cloudflare 这边没有历史版本可以继承 secrets。密钥没地方继承，部署就卡住了。

**修复**。部署时带上 `--secrets-file`，让密钥跟着第一次部署一起传上去，而不是指望从上一版继承。

**验证**。部署命令跑完不再报 10057，Worker 上已经有了这两个密钥，后续再改密钥就可以走正常的 secrets 更新流程。

## 埋点数据有没有真的进 D1，怎么验证

**现象**。埋点脚本挂上去之后，看上去一切正常，但你不确定事件到底有没有写进自己的库。

**原因**。前端埋点走的是同域代理，页面里是 `<script src="/stats.js">`，由博客 Worker 代理到 Umami。同域加载不怕广告拦截插件，跨域问题也一并绕开了。链路多了一跳代理，所以更需要一个端到端的验证手段。

**修复**。埋点脚本保持同域引用，由博客 Worker 把 `/stats.js` 代理到 Umami，不要在页面里直接写 Umami 的跨域地址。

**验证**。验证方式很直接，手动 POST 一条事件到代理端点，再去查 D1 的 `website_event` 表。行数从 0 变 1，说明从代理到 Umami 再到 D1 整条链路都通了。

## 重新部署后统计悄悄没了，变量类型错在哪

**现象**。站点本来跑得好好的，某次重新部署之后统计悄悄没了，页面看不出任何异常。

**原因**。博客侧照着 flare-stack-blog 官方文档配，变量分两类，很容易混。构建时变量 `VITE_UMAMI_WEBSITE_ID` 会被打进客户端脚本，改了必须重新构建部署。运行时变量 `UMAMI_WEBSITE_ID`、`UMAMI_SRC`、`UMAMI_USERNAME`、`UMAMI_PASSWORD` 全是 Secret 类型，自托管用账号密码认证，Cloud 版用 API Key。最容易犯的错就是把运行时变量写成构建变量。变量类型错了，功能不会马上坏，是等到下一次部署才坏。

**修复**。按官方文档把两类变量分清楚，该进构建的进构建，该做 Secret 的做 Secret，运行时的四个变量不要塞进构建配置里。

**验证**。配完先看构建产物里有没有把 `VITE_UMAMI_WEBSITE_ID` 正确打进去，再触发一次重新部署，确认统计还在上报。这一步别省，因为错误的类型不会在当次部署暴露。

## 跑起来之后是什么效果

**现象**。统计后台在 stats.dujie.cc，博客每次访问都实时落库到自己的 D1。

**结果**。数据全是自己的，成本为零。后台「近 30 天热门」随着真实访问自己就冒出数据了，文章热度排序也跟着动。

## 速查

| 遇到的问题 | 解法 |
| --- | --- |
| 官方 v3.x 不支持 Workers，v2 也没有 Cloudflare 部署目录 | 用基于 Umami 3.3.1 官方源码快照的 Workers + D1 移植版，vinext + Drizzle，已去掉 Prisma/Postgres 依赖 |
| 配置文件少改一处就部署失败 | 改四个值 `accountId`、Worker name、`domains`、D1 id，迁移脚本里写死的数据库 id 一起换 |
| 两个密钥怎么来、丢了怎么办 | `APP_SECRET` 和 `TWO_FACTOR_ENCRYPTION_KEY` 各自用 `openssl rand -hex 32` 生成，TWO_FACTOR 密钥丢失则两步验证凭据作废，APP_SECRET 更换则登录态全失效 |
| 首次 `cf deploy` 报 10057 `cannot inherit bindings: no previous version exists` | 部署时带 `--secrets-file`，让密钥随第一次部署一起上传 |
| 不确定埋点有没有写进 D1 | 手动 POST 一条事件到代理端点，查 D1 的 `website_event` 表，行数从 0 变 1 即通 |
| 重新部署后统计悄悄消失 | 构建时变量 `VITE_UMAMI_WEBSITE_ID` 与运行时 Secret `UMAMI_WEBSITE_ID`、`UMAMI_SRC`、`UMAMI_USERNAME`、`UMAMI_PASSWORD` 分清，别把运行时变量写成构建变量 |

✿

感谢阅读，希望这篇记录对你有用。
