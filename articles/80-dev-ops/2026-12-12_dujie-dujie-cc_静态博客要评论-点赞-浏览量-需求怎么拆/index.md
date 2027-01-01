---
title: 静态博客要评论、点赞、浏览量，需求怎么拆
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/93.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 不引入任何第三方评论服务，用 Cloudflare D1 + Worker 自建评论 API，三端静态站共用一套数据，国内发的评论国际站也能看到。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:f187628d5761af01f1a2cc7c8206af3ed5a79b25a1b6aa7b9b48f1c4f554b723
---

> **原文标题**：静态博客要评论、点赞、浏览量，需求怎么拆
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/93.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·8 分钟

不引入任何第三方评论服务，用 Cloudflare D1 + Worker 自建评论 API，三端静态站共用一套数据，国内发的评论国际站也能看到。

[![静态博客要评论、点赞、浏览量，需求怎么拆](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-093.webp)

约 2,400 字8 分钟

静态博客想加评论、点赞、浏览量，又不想被第三方评论服务绑住，或者想避开国内访问费劲、死绑 GitHub 账号这类限制，这篇就是一套可落地的搭法。场景是多个静态站共用一套后端，国内 Gitee Pages、海外 GitHub Pages / blog.dujie.cc 都要看到同一份数据。读完后你能知道怎么用 Cloudflare D1 做存储、Worker 做 API，把树形评论、点赞、UV 浏览、防滥用和前端互动一起接上，并用三端交叉操作验证同步。

## 静态博客要评论、点赞、浏览量，需求怎么拆

**现象** 静态博客缺少动态能力，评论、点赞、浏览量全都要服务端。第三方评论服务（Disqus、Giscus 那类）要么国内访问费劲，要么死绑 GitHub 账号。

**原因** 静态站本身没有服务端，第三方评论服务又不适合多站全球同步的场景。

**修复** 自己造一套后端，Cloudflare D1 做存储，Worker 做 API，三个静态站共用一套后端，并按下面几条拆需求。

- 全球数据同步。国内用户从 Gitee Pages 发评论，海外用户从 GitHub Pages / blog.dujie.cc 看到的必须是同一条
- 零依赖静态站。博客本身还是纯 HTML，不引构建工具
- 树形评论，支持楼中楼回复
- 互动统计。点赞（toggle）、浏览量（UV 级）、评论数
- 防滥用。访客指纹限流，不用登录

**验证** 逐条核对需求覆盖情况，全球数据同步、零依赖静态站、树形评论、互动统计、防滥用都要能对上。

## 三个静态站怎么共用一套后端并保持全球同步

**现象** 国内用户从 Gitee Pages 发评论，海外用户从 GitHub Pages / blog.dujie.cc 看到的必须是同一条，三端不能各存各的。

**原因** 三个静态站都没有服务端，需要把动态读写收口到同一个 API 和同一套存储。

**修复** 前端统一调同一个 API 根地址，Worker 按 zone 路由绑到主域，读写同一套 D1。架构如下。

Shell

```
┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐
│  blog.dujie.cc │   │ gjsvip.github.io│   │ gitee 镜像      │
│  (CF Pages)      │   │ /blog/          │   │ (Gitee Pages)   │
└────────┬────────┘   └────────┬────────┘   └────────┬────────┘
         │                     │                     │
         └─────────────────────┼─────────────────────┘
                               ▼
              https://cone.dujie.cc/api/blog/*
                    （Cloudflare Worker）
                               │
                    ┌──────────┴──────────┐
                    │  BLOG_DB (D1)       │
                    │  comments / likes   │
                    │  views / says       │
                    └─────────────────────┘
```

关键决定是三个静态站的前端调同一个 API 根地址（`API_BASE = 'https://cone.dujie.cc'`），数据天生就同步。Worker 已经按 zone 路由绑到主域了，不用额外域名。

**验证** 从任意一个入口发评论、点赞、浏览，另外两个入口直接刷新就能读到同一份数据。

## 评论树、点赞、浏览量和说说流的数据表怎么设计

**现象** 树形评论要支持楼中楼，点赞要能 toggle，浏览量要按 UV 统计，还要有独立于文章的说说流。

**原因** 这几种互动的去重和累加语义不同，不能塞进一张表硬凑。

**修复** 用 D1 分表存，关键点如下。

| 表 | 存啥关键点 |
| --- | --- |
| comments | slug + parent_id 树形结构、status 审核位、visitor 指纹 |
| likes | UNIQUE(visitor, comment_id) 保证一人一赞，重复提交即取消 |
| views | UNIQUE(slug, visitor) UPSERT 累加，UV 级浏览统计 |
| says | 说说流，独立于文章的轻内容 |

D1 的建表约束、批量写入和索引取舍，详见 [《D1 边缘 SQLite 的坑与优化》](d1-sqlite-edge.html)。

**验证** 重复点赞会取消，同一 visitor 对同一 slug 的浏览只累加一次，评论按 slug 和 parent_id 能组出树。

## 评论、点赞、浏览、统计和说说接口怎么统一

**现象** 前端要读写评论、点赞、浏览、批量统计和说说流，接口不能各写各的。

**原因** 三个静态站共用一套后端，返回格式和路由必须一致，前端才好复用。

**修复** 统一信封 `{code: 0, data}`，路由按下面这份契约来。

Shell

```
GET  /api/blog/comments?slug=xxx     # 树形列表 + total
POST /api/blog/comments              # {slug, nickname, email?, content, parent_id?}
POST /api/blog/like                  # {slug?} 或 {comment_id} — toggle 语义
POST /api/blog/view                  # {slug, visitor}
GET  /api/blog/stats?slugs=a,b,c     # 批量 views/likes/comments
GET  /api/blog/says                  # 说说流
```

**验证** 三端按同一份契约调 comments、like、view、stats、says，返回都走 `{code: 0, data}`。

## 不登录怎么防刷评论和重复点赞

**现象** 评论系统不要求登录，但匿名访客可能刷评论、重复点赞。

**原因** 没有账号体系，只能靠访客指纹和存储层约束做防滥用。

**修复** 用 `sha256(IP + User-Agent + salt)` 生成匿名指纹，评论限流 2 条/分钟（KV 桶），UV 去重靠 D1 UNIQUE 约束，前端再往 localStorage 里塞一个 `visitorId` 保持点赞状态。

**验证** 同一指纹评论超过 2 条/分钟会被限流挡住，同一 visitor 对同一对象重复点赞会取消，刷新后前端还能靠 `visitorId` 恢复点赞状态。

## 邮箱选填时怎么显示评论头像

**现象** 评论表单里邮箱是选填项，填了要显示 Gravatar 头像，不填也不能空白。

**原因** 没有邮箱就没有 Gravatar 哈希，需要兜底显示。

**修复** 邮箱（选填）走 MD5 取 Gravatar 哈希，没填就显示昵称首字。MD5 用公有领域实现，零依赖。

**验证** 填邮箱的评论显示对应 Gravatar 头像，不填的显示昵称首字。

## 楼中楼回复怎么防止跨文章串楼

**现象** 回复支持楼中楼，但 parent_id 如果随便传，可能把 A 文章的回复挂到 B 文章下面。

**原因** 只存 parent_id 不够，还要校验层级和归属。

**修复** 楼中楼只允许两层。回复必须挂在同一 slug 下已审核的评论上，防止跨文章串楼。

**验证** 验证时只测两层回复，跨 slug 或未审核的 parent_id 不应该通过。

## 亮暗主题和移动端导航怎么适配

**现象** 站点要支持亮暗双主题，窄屏下导航不能挤成一团。

**原因** 换肤和响应式都要在不引构建工具的前提下做。

**修复** 设计系统用 CSS 变量驱动，`[data-theme]` 一切就全站换肤，选择记在 localStorage。640px 以下导航折成抽屉菜单。

**验证** 改 `[data-theme]` 后全站颜色跟着变，刷新后 localStorage 里的选择还在，640px 以下导航折成抽屉菜单。

## 纯 HTML 静态站怎么塞下搜索、目录和互动展示

**现象** 博客本身还是纯 HTML，不引构建工具，但前端要搜索、阅读进度、TOC、代码复制、互动数展示、emoji、归档这些功能。

**原因** 零依赖静态站没有框架和构建流程，只能靠原生 JS 和 CSS 把交互补齐。

**修复** 前端按下面清单实现。

- Ctrl+K 搜索弹窗（标题/标签/摘要模糊匹配，键盘上下选择）
- 阅读进度条 + 返回顶部 + 滚动入场动画
- 文章页 TOC 目录（IntersectionObserver 滚动高亮）
- 代码块一键复制 + 轻量语法高亮
- 点赞 / 浏览 / 评论数实时展示
- emoji 选择器、昵称记忆、回复楼中楼
- 归档时间线、标签云、友链、说说页

**验证** 逐项在纯 HTML 页面里点一遍，Ctrl+K 能搜，TOC 能高亮，代码块能复制，点赞浏览评论数能实时展示，emoji 和楼中楼能正常用。

## 三端数据怎么验证真的同步

**现象** 从 Gitee Pages、GitHub Pages / blog.dujie.cc 任意入口发评论、点赞、浏览，另外两端要立马看见。

**原因** 三个静态站本来就读写同一套 D1，同步不是额外做的功能，而是共用存储的自然结果。

**修复** 不需要额外同步逻辑，保持三端前端调同一个 API 根地址、Worker 读写同一套 D1 即可。

**验证** 在三端任意入口发一条评论、点一次赞、刷一次浏览，切到另外两端刷新，数据一致。静态站的纯粹和动态互动的丰富，这回我全要了。

API 已经开源在 [gjsvip/dujiecode](https://github.com/gjsvip/dujiecode) 的 `worker/routes/blog.ts`，欢迎围观。Workers 侧的架构选型另见 [《Cloudflare Workers 全栈实践》](cf-workers-fullstack.html)。

## 速查

| 问题 | 解法 |
| --- | --- |
| 静态博客缺评论、点赞、浏览量 | Cloudflare D1 做存储，Worker 做 API，三个静态站共用一套后端 |
| 三端数据不同步 | 前端统一调 `API_BASE = 'https://cone.dujie.cc'`，Worker 按 zone 路由绑主域，读写同一套 D1 |
| 评论树、一人一赞、UV 浏览、说说流存储 | comments 用 slug + parent_id 树形结构，likes 用 UNIQUE(visitor, comment_id)，views 用 UNIQUE(slug, visitor) UPSERT，says 独立表 |
| API 返回格式不统一 | 统一信封 `{code: 0, data}`，按契约提供 comments、like、view、stats、says |
| 不登录防刷 | `sha256(IP + User-Agent + salt)` 指纹，评论限流 2 条/分钟（KV 桶），UV 靠 D1 UNIQUE，前端 localStorage 存 `visitorId` |
| 邮箱选填时头像 | 邮箱 MD5 取 Gravatar 哈希，没填显示昵称首字，MD5 用公有领域实现 |
| 楼中楼跨文章串楼 | 只允许两层，回复必须挂同一 slug 下已审核评论 |
| 亮暗主题和移动端导航 | CSS 变量驱动，`[data-theme]` 一切就全站换肤，选择记 localStorage，640px 以下导航折成抽屉菜单 |
| 纯 HTML 前端功能 | Ctrl+K 搜索、阅读进度条、TOC、代码复制、互动展示、emoji、归档时间线等 |
| 验证三端同步 | 任意入口发评论、点赞、浏览，另外两端立马可见 |

✿

感谢阅读，希望这篇记录对你有用。
