---
title: Worker 入口越写越厚怎么办
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/86.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 渡劫code 的 Worker 端一万多行代码是咋撑住的，全拿线上真代码说，哪些能直接抄，哪些是咬牙定下来的规矩。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:4661a666333ad303ee857abb7d0d730d282d30b35aa2d013ad660ca8fdf440b8
---

> **原文标题**：Worker 入口越写越厚怎么办
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/86.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·8 分钟

渡劫code 的 Worker 端一万多行代码是咋撑住的，全拿线上真代码说，哪些能直接抄，哪些是咬牙定下来的规矩。

[![Worker 入口越写越厚怎么办](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-086.webp)

约 2,400 字8 分钟

这篇讲的是 Cloudflare Workers 上跑 Hono 应用时，代码从几百行膨胀到一万多行后怎么管住。如果你也遇到入口函数越写越厚、中间件顺序一错就出玄学 401、路由全堆一个文件、c.env 上全是 any、错误格式各写各的、本地跑通上线就炸，下面这些线上验证过的规矩可以直接抄。

## Worker 入口越写越厚怎么办

**现象** 裸写 Worker 时，默认导出的 fetch 里开始堆业务逻辑，路由判断、鉴权、错误处理全挤在一起。五百行还能靠脑子记，上了五千行就开始到处打架。

**原因** 入口没有边界，什么都往里塞。配置能解决的事也写成了代码。

**修复** 入口只做分流。`/api/*` 交给 Hono，剩下的走静态资源绑定。静态资源取不到时返回 JSON 错误。

TypeScript

```
const worker: ExportedHandler<Env> = {
  async fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(request.url)
    if (url.pathname.startsWith('/api/')) {
      return app.fetch(request, env, ctx)
    }
    try {
      return await env.ASSETS.fetch(request)
    } catch {
      return jsonError('NOT_FOUND', '资源不存在', 404)
    }
  },
}
```

SPA 的前端路由回退不写在代码里，交给 wrangler.toml 一行 `not_found_handling = "single-page-application"`。省掉一整个 fallback 中间件。

**验证** 入口函数压在十行以内。配置的事归配置，不往代码里堆。

## 中间件顺序写错为什么会出现 OPTIONS 401

**现象** 没登录的预检请求（OPTIONS）返回 401，查逻辑查不出问题。

**原因** 三个全局中间件的顺序排错了。全局就三个，requestId → CORS → JWT 鉴权加限流。requestId 必须打头，不然后面哪一步崩了都拿不到追溯号。CORS 排第二，预检请求得在鉴权之前用 204 放掉。鉴权垫底，它前面的环节本来就不该看见用户是谁。

**修复** 按 requestId → CORS → JWT 鉴权加限流的顺序注册。这顺序写错了它不报错，就给你整出个「OPTIONS 请求 401」的玄学现象，查半天查不到。

**验证** 中间件出问题，先怀疑顺序，再怀疑逻辑。预检请求在鉴权之前返回 204，不再撞 401。

## 路由全堆一个文件怎么拆

**现象** 所有端点写在一个路由文件里，过三百行就难维护。

**原因** 没有按资源域拆分。

**修复** 用 Hono 的 `app.route()` 把路由模块挂到不同前缀，一个文件管一个资源域。

TypeScript

```
app.route('/api/auth', authRoutes)            // 注册/登录/登出/me
app.route('/api/providers', providerRoutes)    // 供应商 CRUD + test + models
app.route('/api/workspaces', workspaceRoutes)  // 工作区 + 文件树/读写/搜索
app.route('/api/workspaces', shellRoutes)      // 终端执行（同前缀，路径不冲突）
app.route('/api', conversationRoutes)          // 会话/消息/审批/审计
app.route('/api', backendRoutes)               // 执行后端/agent token/WS 升级
app.route('/api/blog', blogRoutes)             // 博客互动
```

`workspaceRoutes` 和 `shellRoutes` 挂在同一个前缀下，路径不打架的时候 Hono 按注册顺序匹配，这是官方支持的说法。判断标准很简单。一个路由文件过了三百行，就拆。

免鉴权的端点用一张显式的白名单表管着，另外配两个小动作。先把尾斜杠去了再精确匹配，容忍 `/api/auth/login/` 这种写法。HEAD 归一成 GET，Hono 的 GET 路由按 HTTP 规范自动兼容 HEAD，豁免判断不同步就会漏掉一类请求。

TypeScript

```
function isAuthExempt(c: Context<AppEnv>): boolean {
  if (c.req.method === 'OPTIONS') return true
  const method = c.req.method === 'HEAD' ? 'GET' : c.req.method
  const path = c.req.path.replace(/\/+$/, '') || '/'
  return AUTH_EXEMPTIONS.some((r) => r.method === method && r.path === path)
}
```

**验证** 每个路由文件保持在一个资源域内，超过三百行就拆。白名单按 method + path 精确匹配，`/api/auth/login/` 和 HEAD 请求都不会漏。

## Cloudflare 绑定类型全是 any 怎么办

**现象** KV、D1、R2、DO、secret 这些绑定裸写的时候全是 `any` 的重灾区。`c.env.KV` 没有补全，绑定名拼错要到运行时才报。

**原因** 没有给 Env 接口定规矩。

**修复** Env 接口就当文档写，每个字段都带注释，说清楚存的啥、谁能改。

TypeScript

```
export interface Env {
  DB: D1Database        // 用户/供应商/工作区/消息/审批/审计
  BLOG_DB: D1Database   // 博客互动（三端静态站共用）
  KV: KVNamespace       // 会话/限流/中止/放行名单
  R2: R2Bucket          // 工作区文件 ws/{id}/{path}
  TERMINAL_ROOM: DurableObjectNamespace
  ASSETS: Fetcher       // dist/ 静态资源
  ENCRYPTION_KEY: string // 信封加密主密钥（wrangler secret）
  JWT_SECRET: string     // HS256 签名密钥
}
```

再定义 `AppEnv = { Bindings: Env; Variables: AppVariables }`，全项目 `new Hono<AppEnv>()` 只在声明那处写一次。中间件塞进上下文的变量（userId、email、jti）也走 Variables 类型。

**验证** `c.env.KV` 有补全，绑定名手滑拼错编译期就飘红，`c.set('userId', ...)` 跟 `c.get('userId')` 全程受检。请求上下文是个有类型的袋子，不是一坨 any。

## 错误格式各写各的怎么归一

**现象** 每个 handler 自己 try/catch，返回的 JSON 格式不统一，前端错误处理要解好几种格式。

**原因** 没有统一错误出口。

**修复** 业务代码抛 `httpError(code, message, status)`，`app.onError` 统一渲染成 `{code, message, details?}` 的 JSON 信封。没料到的异常一律 500 INTERNAL，细节只写进日志，不往外漏。

TypeScript

```
app.onError((err, c) => {
  const requestId = requestIdByRequest.get(c.req.raw) ?? 'unknown'
  if (isHttpError(err)) {
    console.log(JSON.stringify({ level: 'warn', requestId, path: c.req.path, code: err.code }))
    return jsonError(err.code, err.message, err.status, err.details)
  }
  console.error(JSON.stringify({ level: 'error', requestId, message: String(err) }))
  return jsonError('INTERNAL', '服务器内部错误', 500)
})
```

配套两个细节。requestId 用 WeakMap 挂在原始 Request 上，不放上下文变量。onError 拿到的上下文经常不全，SSE 流式响应也得能取到同一个 ID。WeakMap 键是弱引用，不用担心泄漏。没匹配上的路由走 `app.notFound` 返回 JSON 404，不用 Hono 默认的纯文本，前端错误处理只解一种格式，联调时能少一类「时灵时不灵」。

SSE 是这条链路里的特例。Agent 事件流一建立就是分钟级的长连接，中间件里的访问日志在响应头返回时就能记，不用等流式 body 结束。keepalive 心跳交给 wrangler.toml 的 `SSE_KEEPALIVE_SEC` 控制，赶在网关超时前把连接续上。error 信封这东西，流一旦开始就不好使了。传输过程中的失败得靠事件协议里的 error 事件来表达。所以才有两套错误通道，握手前用信封，握手中用事件。

**验证** 前端只解一种 JSON 错误格式。未捕获异常统一 500，日志里能按 requestId 检索到具体请求。

## wrangler dev 本地跑通上线就炸怎么办

**现象** 本地开发一切正常，部署到线上就报错。或者本地死活复现不了线上问题。还有报 AuthenticationError 的时候。

**原因** 几个常见来源。本地 D1 跟线上 schema 得手动同步，忘了就出「本地跑通、上线就炸」。本地 `node_modules/.cache/wrangler/` 会缓存旧账号 ID。CI 里 fresh checkout 没缓存，所以本地能跑 CI 不能跑，或者反过来。

**修复** 按问题选段位。

- **本地模式（默认）**。KV、D1 走 `.wrangler/state` 本地模拟，秒级热重载。记得手动同步本地 D1 跟线上 schema。
- `--remote`。连真实线上绑定调，数据是真的，冷启动也是真的。只用在本地死活复现不了的问题上。改错一行，炸的就是生产库。
- `wrangler tail`。结构化日志按 requestId 检索，配上前面那套 JSON 日志格式，线上的问题从「用户说打不开」到定位到具体请求，平均一分钟。
- **清缓存**。报 AuthenticationError 的时候别先怀疑令牌，把 `node_modules/.cache/wrangler/` 删了再说。

**验证** 本地能跑 CI 不能跑、或者反过来，先查缓存差异。线上问题用 `wrangler tail` 按 requestId 定位。

## 速查

| 问题 | 原因 | 解法 |
| --- | --- | --- |
| 入口函数越写越厚 | 业务逻辑混进分流 | 入口只分流，`/api/*` 给 Hono，其余给 `env.ASSETS.fetch`，SPA 回退交给 `not_found_handling` |
| OPTIONS 请求 401 | 中间件顺序错，CORS 排在鉴权后 | 按 requestId → CORS → JWT 鉴权加限流注册 |
| 路由全堆一个文件 | 没按资源域拆 | 用 `app.route()` 挂不同前缀，一个文件管一个资源域，过三百行就拆 |
| 绑定类型全是 any | 没有 Env 接口约束 | `Env` 接口当文档写，`AppEnv` 统一 `new Hono<AppEnv>()`，变量走 `Variables` |
| 错误格式各写各的 | 没有统一出口 | `httpError` 抛错，`app.onError` 渲染 `{code, message, details?}`，未捕获一律 500 |
| 本地跑通上线炸 | 本地 D1 schema 没同步或缓存旧账号 ID | 手动同步 schema，删 `node_modules/.cache/wrangler/` |
| 线上问题难定位 | 日志没有 requestId | `wrangler tail` 按 requestId 检索，用 JSON 日志格式 |

工程化光上框架还差得远，得给自己定死几条规矩。入口只分流、路由按域拆、Bindings 全上类型、错误就一个信封。四条都不新鲜，但每一行都有渡劫code 的真代码兜着。下一篇讲这些规矩怎么跑在多仓库 CI 里，见 [Git 组织方案](git-multi-repo-sync.html)。

✿

感谢阅读，希望这篇记录对你有用。
