---
title: JWT 验签总是返回 null 怎么办
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/91.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 01-web-security
tags: []
summary: 渡劫code 边缘上那套安全四件套是咋整的，JWT、限流、XSS 转义、CORS 白名单，全是线上跑着的代码，能直接抄。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:f0795f8fa5d97c7fe21f7c1defeba649e8c39f1f7e10f9185be3f7c5f33d99da
---

> **原文标题**：JWT 验签总是返回 null 怎么办
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/91.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·9 分钟

渡劫code 边缘上那套安全四件套是咋整的，JWT、限流、XSS 转义、CORS 白名单，全是线上跑着的代码，能直接抄。

[![JWT 验签总是返回 null 怎么办](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-091.webp)

约 2,700 字9 分钟

边缘环境没有内网可退，每个请求都直接暴露在公网。这篇讲的是在 Cloudflare Worker 上用原生能力把 JWT 会话、KV 限流、XSS 转义、CORS 白名单这四件事做扎实，以及登录验签失败、限流不准、富文本被注入、跨域头串站、密钥疑似泄露、Worker 502 这些具体故障怎么定位和修。读者能拿到一套可直接对照的代码和排查顺序。

## JWT 验签总是返回 null 怎么办

**现象**。请求带了 `Authorization: Bearer xxx`，接口仍然返回 401，`verifyJwt` 静默返回 `null`，日志里只有一条验签失败。

**原因**。这段函数把所有异常都吞进 `catch` 里返回 `null`，所以签名不匹配、`JWT_SECRET` 不一致、token 格式不对、`exp` 已过期，看起来都是同一个结果。常见根因有三个。密钥没进 Cloudflare Secrets 导致 `env.JWT_SECRET` 为 undefined；本地 `.dev.vars` 和生产 Secrets 用了两套值；token 里 `payload` 段不是合法 JSON 或被截断。

**修复**。验签逻辑本身零依赖，用 Web Crypto 完成，关键是密钥来源必须固定。

TypeScript

```
async function verifyJwt(req: Request, env: Env): Promise<Payload | null> {
  const auth = req.headers.get('Authorization') || '';
  const token = auth.replace(/^Bearer /, '');
  try {
    const [header, payload, sig] = token.split('.');
    const key = await crypto.subtle.importKey(
      'raw', new TextEncoder().encode(env.JWT_SECRET),
      { name: 'HMAC', hash: 'SHA-256' }, false, ['verify']);
    const ok = await crypto.subtle.verify(
      'HMAC', key, b64urlDecode(sig),
      new TextEncoder().encode(`${header}.${payload}`));
    if (!ok) return null;
    const claims = JSON.parse(atob(payload));
    return claims.exp * 1000 > Date.now() ? claims : null;
  } catch { return null; }
}
```

配套三条规矩。**密钥只进 Cloudflare Secrets，不进代码**，GitHub push protection 会拦明文，见[三端同步进阶](three-end-sync-advanced.html)。**access token 短有效期（小时级）**，敏感操作得重新验一遍。**载荷里不放敏感数据**，JWT 就是个 Base64，不是加密，谁都能拆开看。

**验证**。先用 `wrangler tail` 看验签失败是否集中在某一台环境，再拿一个已知有效的 token 在本地跑一遍，确认 `env.JWT_SECRET` 有值。密钥对齐后旧 token 会全部失效，这是预期行为。

## access token 过期后用户被踢下线怎么办

**现象**。access token 到期，前端所有请求 401，用户被迫重新登录。

**原因**。只签了单个长有效期令牌，或者前端没有续期逻辑。

**修复**。用双令牌。access token 两小时过期，refresh token 七天、只用来换新、还能被服务端吊销（D1 记 jti 黑名单）。前端收到 401 自动拿 refresh token 续上。

**验证**。把 access token 有效期临时调短，观察 401 之后是否自动换新并重放原请求。确认吊销后 refresh token 立刻失效。

## 匿名接口被刷，KV 限流卡不准怎么办

**现象**。评论和登录尝试被脚本连点，限流偶尔放过超额请求。

**原因**。KV 是最终一致的，跨边缘节点的计数存在短暂窗口，短时间内多个请求可能都读到旧值。

**修复**。按访客指纹限流，指纹 = `sha256(IP + User-Agent + salt)`，KV 桶挂上 `expirationTtl` 自动过期。想卡得准一点，再叠一层 D1 的 UNIQUE 约束做双保险。

TypeScript

```
app.use('/api/blog/*', async (c, next) => {
  const fp = await fingerprint(c.req.raw, c.env);
  const allowed = await rateLimit(c.env, `comment:${fp}`, 2, 60); // 2 条/分钟
  if (!allowed) return c.json({ code: 429, message: '操作太频繁，缓一缓' }, 429);
  await next();
});
```

评论的 UV 去重就是靠 `UNIQUE(slug, visitor)` 在数据库层兜底的，见 [D1 实战](d1-sqlite-edge.html)。

**验证**。用同一指纹在一分钟内连发三条，第三条必须拿到 429。再换指纹确认不误伤。

## 用户内容渲染出来被执行了脚本怎么办

**现象**。评论区或搜索结果里出现可执行的 `onclick`、`<script>`，页面被注入。

**原因**。用 `innerHTML` 直接拼用户输入。注意转义漏掉单引号时，`onclick=` 就能从属性里逃出去。

**修复**。能 `textContent` 就别 `innerHTML`，必须拼 HTML 时强制过 `esc()`，五个字符一个不能漏，统一走这一个函数。

JavaScript

```
function esc(s) {
  return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
  });
}
// 用法：el.innerHTML = '<b>' + esc(userInput) + '</b>';
```

富文本场景（将来要是支持 Markdown 评论）再上白名单净化，黑名单过滤这套坚决不用。

**验证**。往评论里提交 `<img src=x onerror=alert(1)>` 和带单引号的属性注入串，确认渲染后是文本而不是可执行节点。

## 三个域名调同一 API，CORS 头被缓存串到别的站怎么办

**现象**。A 站能正常跨域，B 站报 CORS 错误，或者反过来，清缓存后时好时坏。

**原因**。CDN 缓存响应时没带 `Vary: Origin`，A 站的 CORS 头被缓存下来发给了 B 站。另一个坑是把 `Access-Control-Allow-Origin` 设成 `*` 又允许带凭证，浏览器直接拒这种组合。

**修复**。按 Origin 白名单放行，没命中的一律不回 CORS 头，让浏览器自己拦。博客跑在三个域名下（CF Pages、GitHub Pages、Gitee Pages），全都调同一个 API 根。

TypeScript

```
const ALLOWED_ORIGINS = [
  'https://blog.dujie.cc',
  'https://gjsvip.github.io',
  'https://gitee.com',
];

app.use('/api/*', async (c, next) => {
  const origin = c.req.header('Origin') || '';
  if (ALLOWED_ORIGINS.some((o) => origin === o || origin.startsWith(o + '/'))) {
    c.res.headers.set('Access-Control-Allow-Origin', origin);
    c.res.headers.set('Vary', 'Origin');              // 防缓存串站
    c.res.headers.set('Access-Control-Allow-Methods', 'GET,POST,OPTIONS');
    c.res.headers.set('Access-Control-Allow-Headers', 'Content-Type,Authorization');
    c.res.headers.set('Access-Control-Max-Age', '86400'); // 预检缓存一天
  }
  if (c.req.method === 'OPTIONS') return c.body(null, 204);
  await next();
});
```

`Access-Control-Max-Age` 给到 86400，预检缓存一天，减少 OPTIONS 往返。

**验证**。分别从三个域名发请求，看响应头里的 `Access-Control-Allow-Origin` 是否回显各自 Origin，并确认 `Vary` 存在。用不在白名单里的 Origin 请求，应当拿不到任何 CORS 头。

## 脏数据进了数据库怎么在入口拦住

**现象**。评论表出现超长正文、格式错乱的邮箱、指向别的文章的 `parent_id`。

**原因**。写接口直接落库，没有统一的 Schema 校验。

**修复**。所有写接口先过一遍 Schema 校验，才准碰数据库，校验字段类型、长度上限、必填项、白名单枚举。评论接口的规矩是昵称 1–24 字、正文 1–1000 字、邮箱选填但格式必须对、`parent_id` 得是同一篇文章下已审核的评论。校验不过直接 400，脏数据连 D1 的边都摸不着。

SQL 注入在 D1 上基本没戏，预编译参数绑定是唯一写法，但长度炸弹和编码攻击还得靠这一层挡着。

**验证**。构造超长正文、非法邮箱、跨文章 `parent_id` 三种请求，都应返回 400 且数据库无新增记录。

## 出了事不知道谁在打，日志该怎么打

**现象**。限流频繁触发或出现陌生 Origin，却查不到来源和频率。

**原因**。关键安全事件没有打点，或者打点里塞了令牌和表单内容，日志本身成了攻击面。

**修复**。Worker 对这几种事件打点，登录成功和失败、限流触发、JWT 验签失败、CORS 拒绝。日志只记指纹和路径，**绝不记令牌和敏感表单内容**。

**验证**。用 `wrangler tail --format pretty` 实时盯着，异常模式（同一指纹连着失败、陌生 Origin 突然爆发）一眼就能瞧出来。

## 怀疑密钥泄露怎么响应

**现象**。`JWT_SECRET` 可能进过日志、提交记录或本地文件。

**原因**。密钥管理松散，本地 `.dev.vars` 没进 `.gitignore`，或者提交前没做预检。

**修复**。一句话，**怀疑泄露，立刻轮换**。JWT_SECRET 一换，所有旧令牌自然作废，代价是所有人重新登录一遍，跟被盗号比，这点代价便宜得跟白捡似的。密钥只进 Cloudflare Secrets，本地 `.dev.vars` 加进 `.gitignore`，提交前的预检钩子再兜一层。

**验证**。轮换后拿旧 token 请求，必须全部 401；新登录签发的 token 正常通过。

## 浏览器侧的安全响应头怎么配

**现象**。页面能跑，但缺 CSP、HSTS 和基础安全头，扫描器一片红。

**原因**。只做了服务端鉴权，没管响应头。

**修复**。逐项补齐。

- **CSP**。`default-src 'self'`。用了内联 style 属性，所以 `style-src` 得带 `'unsafe-inline'`，这是功能和安全之间明着做的取舍，脚本那边必须严格 `'self'`。
- **HSTS**。Cloudflare 面板上开启，全站强制 HTTPS（友链申请也要求对方 HTTPS，见[友链页](../friends.html)）。
- **安全响应头**。`X-Content-Type-Options: nosniff`、`Referrer-Policy: strict-origin-when-cross-origin`。
- **密钥卫生**。所有令牌走 Secrets，本地日志打印前脱敏，泄露就轮换，不赌「没人看」。

**验证**。用浏览器开发者工具看响应头是否齐全，确认 CSP 生效后内联脚本被拦、内联样式仍可用。

## Worker 动不动 502 怎么办

**现象**。接口偶发 502，安全策略没问题，但请求就是超时。

**原因**。一个慢查询把整个 Worker 拖超时。Cloudflare 对 Worker 有明确的资源红线，请求体大小上限、单请求 CPU 时间（超了直接 502）、子请求数量。

**修复**。给每个下游调用设超时和兜底值。重计算（比如慢哈希）要么挪进 Durable Objects，要么直接用 Web Crypto 原生的。数据库查询全走索引，批量接口的 slugs 数量截住。可用性也算安全的一部分，一个动不动就 502 的破接口，不用人攻击它，自己就先跪了。

**验证**。`wrangler tail` 观察 CPU 时间和子请求数，压测批量接口确认 slugs 截断生效、不再 502。

## 速查

| 问题 | 解法 |
| --- | --- |
| JWT 验签总返回 null | 密钥进 Cloudflare Secrets，本地 `.dev.vars` 与生产对齐，检查 token 是否截断 |
| access token 过期踢人 | 双令牌，access 两小时、refresh 七天，D1 记 jti 黑名单可吊销 |
| KV 限流卡不准 | 指纹 `sha256(IP + User-Agent + salt)`，叠 D1 `UNIQUE(slug, visitor)` 兜底 |
| 用户内容被执行 | 能 `textContent` 就别 `innerHTML`，必须拼 HTML 时过 `esc()`，五个字符不漏 |
| CORS 头串站 | 按 Origin 白名单回显，加 `Vary: Origin`，不用 `*` 加凭证 |
| 脏数据落库 | 写接口先过 Schema 校验，类型、长度、必填、枚举，不过直接 400 |
| 安全事件查不到 | 登录成败、限流、验签失败、CORS 拒绝打点，只记指纹和路径 |
| 疑似密钥泄露 | 立刻轮换 JWT_SECRET，旧令牌自然作废，重新登录 |
| 缺安全响应头 | CSP `default-src 'self'`、HSTS、`nosniff`、`strict-origin-when-cross-origin` |
| Worker 502 | 下游调用设超时和兜底，重计算挪 Durable Objects，查询走索引，slugs 截断 |

五层各管各的，JWT 在入口验，限流在中间件拦，输入在闸门查，输出在渲染层转，跨域在响应头管，谁也不靠谁，哪层被绕过去了，别的还在。

✿

感谢阅读，希望这篇记录对你有用。
