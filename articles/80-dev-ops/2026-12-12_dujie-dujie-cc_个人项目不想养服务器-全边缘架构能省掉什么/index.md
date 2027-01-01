---
title: 个人项目不想养服务器，全边缘架构能省掉什么
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/100.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 无状态走 Worker、配置限流走 KV、关系数据走 D1、大文件走 R2、单点协调走 DO——渡劫code 五种边缘原语的分工、绑定方式与决策速查表。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:e992072772aaaf6316fb0d7f8eb0650a1deb80208bc0d77358c45c3a49d28527
---

> **原文标题**：个人项目不想养服务器，全边缘架构能省掉什么
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/100.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[架构](/category/%25E6%259E%25B6%25E6%259E%2584)

![](./images/01.webp)

渡劫·2026年12月12日·8 分钟

无状态走 Worker、配置限流走 KV、关系数据走 D1、大文件走 R2、单点协调走 DO——渡劫code 五种边缘原语的分工、绑定方式与决策速查表。

[![个人项目不想养服务器，全边缘架构能省掉什么](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-100.webp)

约 2,400 字8 分钟

个人项目最贵的不是机器钱，是运维时间。传统 VPS 那套你得操心系统更新、备份、证书续期、数据库主从，还得防着国内访问绕路。把整个后端搬到 Cloudflare 边缘网络之后，这些事换成绑定即用，但新的问题也跟着来，某份数据到底该放 KV、D1 还是 R2，DO 为什么部署后报 No such class，本地怎么把五种绑定都模拟出来。这篇记录的就是这些具体问题的处理方式，适合正在用 Workers 搭 API、不想养服务器又不想在选型和排错上反复试错的人。

## 个人项目不想养服务器，全边缘架构能省掉什么

**现象** 传统 VPS 要自己管系统更新、备份、证书续期、数据库主从，还要考虑国内访问绕路。

**原因** 个人项目最贵的不是机器钱，是运维时间。

**修复** Cloudflare 这套把上面全换成绑定即用。请求在离用户最近的 PoP 执行，存储和计算同一家原生打通，免费额度够单人项目跑到上市。

**国内访问** 靠 [三端同步架构](three-end-sync.html) 兜底。静态镜像走 Gitee Pages，边缘 API 由 Workers 直服，不做地域跳转。

**验证** 后端没有一台需要登录维护的机器，部署和回滚都在 CI 里完成。

## 一份数据该放 KV、D1 还是 R2，先看五种原语的分工

**现象** 刚上 Workers 时很容易把所有东西往一个存储里塞，结果要么一致性不够，要么白付延迟。

**原因** 五种原语的数据模型和一致性完全不同。

**分工** 无状态走 Worker，配置和限流走 KV，关系数据走 D1，大文件走 R2，需要单点协调的有状态逻辑走 DO。

| 原语 | 数据模型 | 一致性 | 在渡劫code 里干啥 |
| --- | --- | --- | --- |
| Workers | 无状态函数 | 不适用 | 全部 API 入口（Hono 路由）、鉴权中间件 |
| KV | Key-Value | 最终一致（约 60s 全球生效） | 限流计数、特性开关、IndexNow key |
| D1 | SQLite 关系库 | 强一致（单库单写点） | 评论、点赞、浏览、账号数据 |
| R2 | 对象存储 | 强一致 | 用户上传的文件与项目快照 |
| Durable Objects | 单例有状态对象 | 强一致（串行） | WebSocket 房间、Shell 会话 |

**验证** 按这张表把每类数据归位，后面写代码时基本不会出现“这个该放哪”的反复。

## wrangler.toml 里绑定都写好了，DO 却报 No such class 怎么办

**现象** 部署后访问用到 DO 的接口，运行时报 `No such class`。

**原因** DO 的 class 必须写进 `[[migrations]]` 才会被实例化。只在 `[[durable_objects.bindings]]` 里声明不够。

**修复** 在 wrangler.toml 里把绑定和迁移一起写全。

Shell

```
name = "dujiecone"
main = "worker/index.ts"
compatibility_date = "2026-10-01"

[[kv_namespaces]]
binding = "CACHE"
id = "<kv_namespace_id>"

[[d1_databases]]
binding = "BLOG_DB"
database_name = "blog"
database_id = "<d1_database_id>"

[[r2_buckets]]
binding = "ASSETS"
bucket_name = "dujiecode-assets"

[[durable_objects.bindings]]
name = "SHELL_ROOM"
class_name = "ShellRoom"

[[migrations]]
tag = "v1"
new_classes = ["ShellRoom"]
```

**验证** 重新部署后 DO 能正常实例化，本地 `wrangler dev` 也不会再报这个错。

## Worker 里要不要存状态，API 入口层只做路由和编排行不行

**现象** 所有请求都先进 Worker，很容易顺手把状态也塞进来，后面多实例之间对不上。

**原因** Worker 是无状态函数，自己不存任何数据，就干路由、鉴权、编排这几样。

**修复** 用 Hono 组织路由，统一用 `{code: 0, data}` 这种信封返回。契约细节见[评论系统实战](blog-comment-system.html)。

TypeScript

```
import { Hono } from 'hono';

const app = new Hono<{ Bindings: Env }>();

app.get('/api/blog/stats', async (c) => {
  const slugs = (c.req.query('slugs') || '').split(',').filter(Boolean);
  const db = c.env.BLOG_DB;
  // D1 prepared statement + batch，单次往返
  const stmts = slugs.map((s) =>
    db.prepare('SELECT slug, views, likes FROM stats WHERE slug = ?').bind(s));
  const rows = await db.batch(stmts);
  return c.json({ code: 0, data: rows.map((r) => r.results).flat() });
});
```

**验证** 接口返回统一是 `{code: 0, data}`，D1 查询用 batch 一次往返。

## 限流计数器放 KV 行不行，60 秒一致性和并发覆盖怎么处理

**现象** 用 KV 做限流，写完最长约 60 秒才全球生效，同一个 key 并发写还可能互相覆盖。

**原因** KV 是最终一致，只适合读多写少、秒级延迟能忍的数据。

**修复** 限流计数器用 KV，`expirationTtl` 到点自动清零，过期逻辑自己不用写。

TypeScript

```
async function rateLimit(env: Env, key: string, limit = 2, windowSec = 60) {
  const k = `rl:${key}`;
  const used = Number((await env.CACHE.get(k)) || '0');
  if (used >= limit) return false;
  await env.CACHE.put(k, String(used + 1), { expirationTtl: windowSec });
  return true;
}
```

**边界** 精确计数（浏览量、点赞数）必须放 D1，KV 只配做粗略限流这种丢几次也无所谓的场景。

**验证** 评论接口按访客指纹计数，超过 limit 直接拒绝，窗口到期自动恢复。

## 评论、点赞、浏览这些关系数据，怎么保证不重复计数

**现象** 浏览量、点赞如果写不好，同一访客反复刷新就会重复计数。

**原因** 这类数据需要事务、唯一约束和复杂查询。

**修复** 都进 D1。评论系统里 `UNIQUE(slug, visitor)` 保证 UV 级浏览统计不重复，`UNIQUE(visitor, comment_id)` 保证一人一赞，楼中楼靠 `parent_id` 自关联。写入走 `batch()` 把多条语句合成一次往返，任一条失败就整体回滚，相当于隐式事务。更全的 Schema 和坑位见 [D1 边缘 SQLite 实战](d1-sqlite-edge.html)。

**验证** 重复的 visitor 写不进去，点赞不会出现一人多条。

## 用户上传的大文件放哪，R2 绑定后连签名都省了

**现象** 文件上传如果走 Worker 中转再存到别处，出站流量费和签名逻辑都是负担。

**原因** R2 对个人项目最大的吸引力是零出站流量费，而且 API 跟 S3 兼容，老代码改个 endpoint 就能迁。

**修复** 在 Worker 里直接走绑定，连签名都不用。

TypeScript

```
// 上传：POST /api/files  body: multipart/form-data
app.post('/api/files', async (c) => {
  const key = `uploads/${crypto.randomUUID()}`;
  await c.env.ASSETS.put(key, c.req.body(), {
    httpMetadata: { contentType: c.req.header('content-type') || 'application/octet-stream' },
  });
  return c.json({ code: 0, data: { key } }, 201);
});
```

**验证** `POST /api/files` 返回 201 和生成的 key，文件落在 `uploads/` 下。

## WebSocket 房间和 Shell 会话，为什么必须用 Durable Objects

**现象** 实时通道需要单点协调，普通 Worker 是无状态的，多个请求可能落到不同实例。

**原因** DO 每个对象是全局唯一的单例，有自己的存储，请求被串行化执行，天生就是个分布式锁。

**修复** 每个房间一个对象实例，WebSocket 房间和 Shell 会话都交给 DO。

TypeScript

```
export class ShellRoom {
  private sessions: Map<WebSocket, string> = new Map();

  async fetch(req: Request) {
    const [client, server] = Object.values(new WebSocketPair());
    this.sessions.set(server, crypto.randomUUID());
    server.accept();
    return new Response(null, { status: 101, webSocket: client });
  }
}
```

**省资源** 配上 hibernation API，空闲房间不烧 CPU 时间。连接恢复时从 `storage` 把状态重建出来。这套设计完整的取舍见 [AI 编程工作台架构](ai-coding-agent.html)。

**验证** 同一个房间的请求都落到同一个 DO 实例，连接断开重连后状态还在。

## 本地模拟和线上排错，wrangler 命令怎么用才不踩坑

**现象** 本地开发时绑定行为跟线上不一致，线上出错又不知道去哪看日志。

**原因** 本地和边缘的绑定实现不同，需要分别模拟和直连。

**修复** 本地开发用 `wrangler dev`，它在本地把全部绑定都模拟一遍，KV 落本地存储、D1 起本地 SQLite、DO 起本地实例，断网也能写代码。怀疑绑定在边缘上行为不对，加 `--remote` 直连真实环境复现。线上排错靠 `wrangler tail` 实时看日志，加 `--status error` 只留错误。

Shell

```
npx wrangler dev                    # 本地全绑定模拟
npx wrangler dev --remote           # 本地代码 + 真实边缘绑定
npx wrangler tail --status error    # 实时错误日志
npx wrangler deploy                 # 发布（生产由 Actions 执行）
```

**发布纪律** 发布一律走 GitHub Actions，别在本地 `wrangler deploy`，保证每次上线都有 commit、日志和回滚点能查。部署纪律见[三端同步进阶](three-end-sync-advanced.html)。还有 `compatibility_date` 别老改，它决定运行时行为版本，升级前先在预览部署里跑一遍测试。

**验证** 预览部署里测试通过再合并，线上用 tail 确认没有 error 日志。

## 速查

把状态按一致性和延迟要求分层。越强一致、越靠近数据库的层越贵，也就越该少用。Workers 管编排，KV/D1/R2 各管一段，DO 专门收拾那些必须只有一个的场景。这五件套用对了，个人项目也能搞出生产级的全球架构，关键是月账单还是 0。

| 遇到的问题 | 对应解法 |
| --- | --- |
| 用户会话放哪 | 短周期 JWT + DO/KV 存储，不放 D1 |
| 浏览量精确统计 | D1 UPSERT，KV 会丢写 |
| 接口限流 | KV 计数器 + expirationTtl |
| 大文件上传 | R2，Worker 只做预签名/中转 |
| 多人实时协作 | DO WebSocket，单房间单实例 |
| DO 部署后报 No such class | 把 class 写进 `[[migrations]]`，用 `new_classes` 列出 |
| 本地要模拟全部绑定 | `wrangler dev`，断网也能写代码 |
| 怀疑绑定在边缘行为不对 | `wrangler dev --remote` 直连真实环境复现 |
| 线上排错 | `wrangler tail --status error` |
| 发布上线 | 走 GitHub Actions，别在本地 `wrangler deploy` |
| `compatibility_date` 要不要升级 | 别老改，升级前先在预览部署里跑测试 |

✿

感谢阅读，希望这篇记录对你有用。
