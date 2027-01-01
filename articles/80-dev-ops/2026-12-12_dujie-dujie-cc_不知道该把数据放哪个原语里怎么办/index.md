---
title: 不知道该把数据放哪个原语里怎么办
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/123.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: Cloudflare Workers 从零到上线的完整记录，wrangler.toml 绑定声明、Hono 路由、本地调试、secret 与 OAuth 回调的坑，按真实项目顺序写。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:f9f12d9973c8a9b401525e5ab4c697d272d99527c3d734c92c963b87c59bcda2
---

> **原文标题**：不知道该把数据放哪个原语里怎么办
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/123.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·7 分钟

Cloudflare Workers 从零到上线的完整记录，wrangler.toml 绑定声明、Hono 路由、本地调试、secret 与 OAuth 回调的坑，按真实项目顺序写。

[![不知道该把数据放哪个原语里怎么办](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-123.webp)

约 2,100 字7 分钟

这篇讲的是把一个小 API 从零搬到 Cloudflare Workers 并真正发布上线时会碰到哪些坑，以及每个坑怎么修。如果你也在用 Workers、KV、D1、R2、Durable Objects 搭后端，尤其是卡在绑定声明、本地和线上行为不一致、权限、自定义域、secret、OAuth 回调这些环节，可以按下面的现象对号入座。读完你能拿到一套可抄的配置和命令，也知道每个报错该先查哪里。

## 不知道该把数据放哪个原语里怎么办

**现象** 关系数据、配置、文件、需要单实例的状态混在一起，不知道该往哪儿塞。

**原因** 五种原语各管一段，放错地方后面不是一致性问题就是并发问题。

**修复** 按数据模型对号入座。Workers 无状态，只做路由、鉴权、编排。KV 放配置和限流计数，最终一致，约 60 秒全球生效。D1 放关系数据，评论、点赞、浏览、账号。R2 放大文件和上传。Durable Objects 留给必须只有一个实例的有状态逻辑，比如 WebSocket 房间。

| 原语 | 数据模型 | 在渡劫code 里干啥 |
| --- | --- | --- |
| Workers | 无状态函数 | 全部 API 入口与鉴权中间件 |
| KV | Key-Value | 限流计数、特性开关、IndexNow key |
| D1 | SQLite 关系库 | 评论、点赞、浏览、账号 |
| R2 | 对象存储 | 用户上传的文件与项目快照 |
| Durable Objects | 单例有状态对象 | WebSocket 房间、Shell 会话 |

**验证** 关系数据进 D1，文件进 R2，配置和计数进 KV，需要单实例的有状态逻辑进 DO。个人项目最贵的从来不是机器钱，是运维时间。这套把上面那些运维活全换成绑定即用，请求在离用户最近的 PoP 执行，存储和计算同一家原生打通。

## Durable Objects 绑定写好了，运行时却报 No such class 怎么办

**现象** 本地跑得好好的，一上预览环境就炸，运行时直接报 `No such class`。

**原因** DO 的 class 必须写进 `[[migrations]]` 才会被实例化，只写 `[[durable_objects.bindings]]` 不够。我第一次就是漏了 migrations 那一段，回头翻文档才看见。

**修复** 在 `wrangler.toml` 里把所有原语声明一次，Worker 代码通过 `env` 访问，SDK 初始化那套完全省了。DO 的 class 一定记得加进 migrations。

TOML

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

**验证** 本地和预览环境都能正常实例化 DO，不再报 `No such class`。

## 接口一多就变慢，批量查询怎么写才不拖垮 Worker

**现象** 前端一页发十个请求，或者 Worker 里循环 await 查库，接口越加越慢。

**原因** 每次查询都是一次往返，循环 await 把 N 次往返串起来，延迟直接叠上去。

**修复** 用 Hono 组织路由，全项目统一返回 `{ code: 0, data }` 这种信封。查询走 prepared statement 加 `db.batch()`，单次往返把 N 个 slug 的查询打完，别在循环里 await。前端按 `?slugs=a,b,c` 一次请求把首页数据全拿回来，别一页发十个请求。

TypeScript

```
import { Hono } from 'hono';

const app = new Hono<{ Bindings: Env }>();

app.get('/api/blog/stats', async (c) => {
  const slugs = (c.req.query('slugs') || '').split(',').filter(Boolean);
  const db = c.env.BLOG_DB;
  const stmts = slugs.map((s) =>
    db.prepare('SELECT slug, views, likes FROM stats WHERE slug = ?').bind(s));
  const rows = await db.batch(stmts);
  return c.json({ code: 0, data: rows.map((r) => r.results).flat() });
});
```

**验证** 首页数据一次请求全拿回，单次往返打完 N 个 slug 的查询。这种约定一开始定下来，后面省很多事。

## 本地跑得通，线上行为却不一样怎么排查

**现象** 怀疑边缘上的行为跟本地不一样，本地复现不出来。

**原因** `wrangler dev` 在本地把绑定模拟一遍，KV 落本地存储，D1 起本地 SQLite，DO 起本地实例，断网也能写，但它毕竟不是真实边缘。

**修复** 加 `--remote` 直连真实环境复现。线上排错靠 `wrangler tail`，加 `--status error` 只留错误。发布一律走 GitHub Actions，别在本地 `wrangler deploy`，保证每次上线都有 commit、日志和回滚点能查。`compatibility_date` 也别老改，它决定运行时行为版本，要升级先在预览部署里跑一遍测试。

Shell

```
npx wrangler dev
npx wrangler dev --remote
npx wrangler tail --status error
npx wrangler deploy
```

**验证** 本地和 `--remote` 对比能定位差异，线上 `wrangler tail --status error` 只看错误，发布记录里有 commit 和回滚点。

## API Token 读数据正常，建 DNS 记录和 Worker 路由却返回 403 / 10405 怎么办

**现象** 手里几个 `cfat_` `cfut_` 开头的 API Token 之前读数据一直好好的，结果建 DNS 记录和 Worker 路由全返回 `403 / 10405`，清一色只读。

**原因** 这些 token 没有写权限，读数据够用，写操作直接被拒。

**修复** 翻出账号的 Global Key 才通。动手前先确认凭据有没有写权限，别像我建个测试 TXT 记录试三次才发现是 token 的问题。

**验证** 建个测试 TXT 记录试一次，能写再往下做。

## 用 API 把新域名加成自定义域，返回 10405 怎么办

**现象** 博客、预览、控制台走的是 Cloudflare 自定义域，不是普通路由。想用 API 把新域名加成自定义域，`workers/scripts/{name}/domains` 这个接口不管用 token 还是 Global Key，一律返回 10405 说没权限。

**原因** 查了一圈是接口本身的限制，跟 token 无关。

**修复** 用项目配套的 `cf deploy` 部署工具，部署时顺手就把域名注册成了自定义域，绕开 API 最省事。

**验证** 新域名作为自定义域正常挂上，不再走 `workers/scripts/{name}/domains` 接口。

## 换了域名，sitemap.xml 还是旧的怎么办

**现象** 换完域名 sitemap.xml 里还是旧的，构建产物 grep 一遍新域名好好的，线上就是吐旧的。

**原因** `DOMAIN` 和 `BETTER_AUTH_URL` 在 Worker 里是 `secret_text`，不是普通 var。这种 secret 得单独用 `wrangler secret put` 写进去，改 `.dev.vars`、改环境变量、重新构建部署，通通不生效，跟焊死了一样。

**修复** 用 `wrangler secret put` 写入，写完还得再部署一次才生效，secret 变更不会自动触发新版本。

Shell

```
echo "blog.dujie.cc" | npx wrangler secret put DOMAIN --name dujie-blog
echo "https://blog.dujie.cc" | npx wrangler secret put BETTER_AUTH_URL --name dujie-blog
```

**验证** 改了没生效先去 `wrangler secret list` 看看那个变量是不是 secret，是的话改配置文件就是白忙。写入后再部署一次，线上 sitemap.xml 才会吐新域名。

## 换域名后 OAuth 回调返回 400 怎么办

**现象** 博客和渡劫code 走统一登录，跳回来的 `redirect_uri` 在认证中心库里登记了白名单，必须一字不差，否则直接 400。

**原因** 白名单没更新。301 救不了，回调 URL 上带着一次性的 `code` 参数，跳转会把它弄丢。

**修复** 必须去 `oauth_clients` 表里把回调白名单改掉。

**验证** 新域名返回 302 正常跳登录页，旧域名返回 400 被拒，这才算真通。

## 速查

| 问题 | 现象或报错 | 解法 |
| --- | --- | --- |
| 不知道数据放哪个原语 | 关系数据、配置、文件、单例状态混在一起 | 按原语分工，Workers 无状态，KV 放配置和计数，D1 放关系数据，R2 放文件，DO 放单例有状态逻辑 |
| DO 绑定不生效 | 运行时 `No such class` | class 写进 `[[migrations]]` |
| 批量查询慢 | 循环 await 多次往返 | prepared statement 加 `db.batch()`，前端一次传 `?slugs=a,b,c` |
| 本地线上不一致 | 边缘行为复现不了 | `wrangler dev --remote`，线上 `wrangler tail --status error` |
| 建 DNS 和路由 403 / 10405 | token 只读 | 确认写权限，必要时用 Global Key，先建测试 TXT 记录验证 |
| 加自定义域 10405 | `workers/scripts/{name}/domains` 接口限制 | 用 `cf deploy` 部署时注册自定义域 |
| 换域名 sitemap 仍旧 | `DOMAIN` 是 `secret_text` | `wrangler secret put` 写入后再部署一次，`wrangler secret list` 确认 |
| OAuth 回调 400 | `redirect_uri` 不在白名单 | 改 `oauth_clients` 表，新域名 302 旧域名 400 验证 |

从零到上线真没什么魔法。绑定声明清楚，路由写薄，发布走 Actions，secret 单独管，回调白名单手动改。这几条踩下来，后面再加模块就是加个路由文件夹的事。渡劫code 自己就跑在这套边缘架构上，评论、登录、通知全在 Worker 里编排，我加新模块也照这个顺序来。

✿

感谢阅读，希望这篇记录对你有用。
