---
title: 边缘安全实践：JWT 会话、限流、XSS 转义与 CORS 白名单
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/8.html
published_at: '2026-10-20'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- ' Workers'
- ' 安全'
- ' JWT'
- ' CORS'
summary: 渡劫code 边缘上那套安全四件套是咋整的，JWT、限流、XSS 转义、CORS 白名单，全是线上跑着的代码，能直接抄。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:52d74065741b5a265c2e8c315957db1ee377807e9f851ab041efa66f1cd80f0d
---

> **原文标题**：边缘安全实践：JWT 会话、限流、XSS 转义与 CORS 白名单
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/8.html>
> **发布日期**：2026-10-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年10月20日·6 分钟

渡劫code 边缘上那套安全四件套是咋整的，JWT、限流、XSS 转义、CORS 白名单，全是线上跑着的代码，能直接抄。

[![边缘安全实践：JWT 会话、限流、XSS 转义与 CORS 白名单](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-008.webp)

约 1,800 字6 分钟

跟你说，边缘这玩意儿跟传统服务器真不是一回事。没有内网，没有防火墙，每个请求都裸奔在公网上，谁都能来戳一下。但有个好处，每个请求也都得从你的 Worker 过一遍，躲不掉。渡劫code 当时靠的就是四件套，**JWT 会话、KV 限流、XSS 转义、CORS 白名单**，全是线上正跑着的代码。

## JWT 会话：令牌短命点，不存状态

用户登录完就签一个 JWT（HS256），载荷里就塞必要的 `sub`、`exp`、`role`，别的啥也不放。验签这活儿在 Worker 里用 Web Crypto 搞定，零依赖：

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

三条规矩：**密钥只进 Cloudflare Secrets，不进代码**（GitHub push protection 会拦明文，见[三端同步进阶](three-end-sync-advanced.html)）；**access token 短有效期（小时级）**，敏感操作得重新验一遍；**载荷里不放敏感数据**——JWT 就是个 Base64，不是加密，谁都能拆开看。

## 限流：拿 KV 当计数桶

匿名接口（评论、登录尝试）按访客指纹限流，指纹 = `sha256(IP + User-Agent + salt)`，KV 桶挂上 `expirationTtl` 就自动过期：

TypeScript

```
app.use('/api/blog/*', async (c, next) => {
  const fp = await fingerprint(c.req.raw, c.env);
  const allowed = await rateLimit(c.env, `comment:${fp}`, 2, 60); // 2 条/分钟
  if (!allowed) return c.json({ code: 429, message: '操作太频繁，缓一缓' }, 429);
  await next();
});
```

KV 是最终一致的，想卡得准点就再叠一层 D1 的 UNIQUE 约束，双保险——评论的 UV 去重就是靠 `UNIQUE(slug, visitor)` 在数据库层兜底的，见 [D1 实战](d1-sqlite-edge.html)。

## XSS：转义就是默认动作

我们定的规矩是**能 textContent 就别 innerHTML，必须拼 HTML 时强制过 esc()**。博客前端渲染评论、搜索结果这些用户内容，统一走这一个函数：

JavaScript

```
function esc(s) {
  return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
  });
}
// 用法：el.innerHTML = '<b>' + esc(userInput) + '</b>';
```

五个字符一个不能漏——漏了单引号，`onclick=` 就能从属性里逃出去。富文本场景（将来要是支持 Markdown 评论）再上白名单净化，黑名单过滤这套坚决不用。

## CORS：白名单加预检缓存

博客跑在三个域名下（CF Pages、GitHub Pages、Gitee Pages），全都调同一个 API 根。CORS 就按 Origin 白名单放行，没命中的一律不回 CORS 头，让浏览器自己拦去：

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

注意 `Vary: Origin`——CDN 缓存响应的时候不带 vary，A 站的 CORS 头就会被缓存下来给 B 站用。还有，**别把 Allow-Origin 设成 `*` 又允许带凭证**，浏览器直接拒这种组合。

刷新用的是「双令牌」：access token 两小时过期，refresh token 七天、只用来换新、还能被服务端吊销（D1 记 jti 黑名单）。这么搞，就算 access token 被截了，攻击窗口也就两小时；用户那边没啥感觉，前端收到 401 会自动拿 refresh token 续上。

## 输入校验：头一道闸门

所有写接口都得先过一遍 Schema 校验，才准碰数据库：字段类型、长度上限、必填项、白名单枚举。评论接口的规矩是——昵称 1–24 字、正文 1–1000 字、邮箱选填但格式必须对、parent_id 得是同一篇文章下已审核的评论。校验不过直接 400，脏数据连 D1 的边都摸不着。SQL 注入在 D1 上基本没戏（预编译参数绑定是唯一写法），但**长度炸弹和编码攻击**还得靠这一层挡着。

## 日志和审计

安全设施到底在不在干活，得靠日志说话。Worker 对这几种事件打点：登录成功和失败、限流触发、JWT 验签失败、CORS 拒绝。日志只记指纹和路径，**绝不记令牌和敏感表单内容**——日志本身就是个攻击面。用 `wrangler tail --format pretty` 实时盯着，异常模式（同一指纹连着失败、陌生 Origin 突然爆发）一眼就能瞧出来。

泄露了怎么响应，就一句话：**怀疑泄露，立刻轮换**。JWT_SECRET 一换，所有旧令牌自然作废，代价是所有人重新登录一遍——跟被盗号比，这点代价便宜得跟白捡似的。密钥只进 Cloudflare Secrets，本地 `.dev.vars` 加进 `.gitignore`，提交前的预检钩子再兜一层。

## 纵深：其他该配的件

- **CSP**：`default-src 'self'`；我们用了内联 style 属性，所以 `style-src` 得带 `'unsafe-inline'`——这是功能和安全之间明着做的取舍，脚本那边必须严格 `'self'`
- **HSTS**：Cloudflare 面板上开启，全站强制 HTTPS（友链申请也要求对方 HTTPS，见[友链页](../friends.html)）
- **安全响应头**：`X-Content-Type-Options: nosniff`、`Referrer-Policy: strict-origin-when-cross-origin`
- **密钥卫生**：所有令牌走 Secrets；本地日志打印前脱敏；泄露就轮换，不赌「没人看」

## Worker 层的硬杠杠

安全策略整得再严，也架不住一个慢查询把整个 Worker 拖超时。Cloudflare 对 Worker 有明确的资源红线：请求体大小上限、单请求 CPU 时间（超了直接 502）、子请求数量。我们定下的准则是：**给每个下游调用设超时和兜底值**，重计算（比如慢哈希）要么挪进 Durable Objects，要么直接用 Web Crypto 原生的；数据库查询全走索引，批量接口的 slugs 数量截住。可用性也算安全的一部分——一个动不动就 502 的破接口，不用人攻击它，自己就先跪了。

## 唠到这儿

边缘安全有个好处，流量都得过一个关卡。JWT 在入口验，限流在中间件拦，输入在闸门查，输出在渲染层转，跨域在响应头管，这五层各管各的，谁也不靠谁，哪层被绕过去了，别的还在。四件套没用啥商业产品，全是 Cloudflare 原生的东西加一个 Worker 中间件。就这么些。

✿

感谢阅读，希望这篇记录对你有用。

[# Workers](/tag/Workers)[# 安全](/tag/%25E5%25AE%2589%25E5%2585%25A8)[# JWT](/tag/JWT)[# CORS](/tag/CORS)
