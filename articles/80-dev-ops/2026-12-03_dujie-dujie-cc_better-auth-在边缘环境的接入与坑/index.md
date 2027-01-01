---
title: better-auth 在边缘环境的接入与坑
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/65.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' D1'
- ' Turnstile'
- ' Cloudflare Workers'
- ' better-auth'
- ' 邮件登录'
summary: better-auth 接进 Cloudflare Workers 的实战记录。drizzleAdapter 走 D1、secret 和 baseURL 从环境变量读、genericOAuth 接渡劫账号、cookieCache
  五分钟，外加邮件验证四分法排查和 Turnstile 灰度 fail-open 两个真实坑...
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:1a5d0bc61654dec3e1b33ae02542884d7eddd4e0786b5f26717b83bbeb1b721b
---

> **原文标题**：better-auth 在边缘环境的接入与坑
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/65.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月3日·5 分钟

better-auth 接进 Cloudflare Workers 的实战记录。drizzleAdapter 走 D1、secret 和 baseURL 从环境变量读、genericOAuth 接渡劫账号、cookieCache 五分钟，外加邮件验证四分法排查和 Turnstile 灰度 fail-open 两个真实坑。

[![better-auth 在边缘环境的接入与坑](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-065.webp)

约 1,500 字5 分钟

给博客开登录，我一开始想的是最省事的邮箱密码。真接进 Worker 才发现，费劲的是发信、验证码、会话缓存这几件事怎么跟无状态的 Worker 相处。这篇把 better-auth 的配置、邮件那条线，还有 Turnstile 的坑摊开记一下。

## 先把 better-auth 落在 D1 上

`getAuth` 每次从请求上下文拿 db 和 env。D1 在 better-auth 里就是 SQLite，用 drizzleAdapter 接上。

TypeScript

```
export function getAuth({ db, env }: { db: DB; env: Env }) {
  const { BETTER_AUTH_SECRET, BETTER_AUTH_URL } = serverEnv(env);
  const baseConfig = createAuthConfig();
  return betterAuth({
    ...baseConfig,
    socialProviders: {},
    plugins: [...baseConfig.plugins],
    database: drizzleAdapter(db, {
      provider: "sqlite",
      schema: authSchema,
    }),
    secret: BETTER_AUTH_SECRET,
    baseURL: BETTER_AUTH_URL,
  });
}
```

`secret` 和 `baseURL` 都从环境变量读，不写死在代码里。会话这块开了数据库存储，再加五分钟的 cookie 缓存。

TypeScript

```
session: {
  storeSessionInDatabase: true,
  cookieCache: { enabled: true, maxAge: 5 * 60 },
},
```

五分钟里同一个用户的请求直接读 cookie，不用每次都打 D1。过期了再回数据库换一次，个人站这个量级足够了。

## 邮箱那条线，SMTP 是通用协议

博客后台要填的就四个值。QQ 邮箱 SMTP 得登录网页版、短信验证、生成十六位授权码，要是管理员邮箱正好是 QQ，这一步只能本人来。我换成现成的 Resend 账号，五分钟打通。

纯文本

```
host:     smtp.resend.com
port:     465（SSL）
username: resend（固定值）
password: 你的 Resend API Key
```

发件地址用自己域名下验证过的发件人。它才不管对面是 QQ 还是谁，SMTP 是通用协议。配置走后台的正规流程，先点发送测试邮件，收件箱收到了才算验过连接参数。再走配置更新接口保存，密码用 secret 类型存，服务端不回明文。保存成功会触发缓存失效，前台登录页的邮箱表单立刻冒出来。

测试邮件和验证邮件走的不是一条道。前者同步直发，后者走消息队列异步投递。验证邮件没来的时候我按四步查，先看数据库里用户行和令牌建了没，分清是注册失败还是发信失败；再翻 Worker 实时日志看队列消费端报错；然后留意每邮箱每小时三封的频控，超了静默跳过，日志里都不带记的。最后发现是虚惊一场，管理员账号本来就是已验证状态，注册流程不会再给它发信。拿小号走了一遍，全流程通。

## Turnstile，校验挂了评论不能陪葬

评论上线第一周收了 47 条，全是博彩链接和英文药房广告，唯一一条真人评论还是我自己测试留的。选 Turnstile 的理由很实在，免费额度对个人站约等于无限，`challenges.cloudflare.com` 国内能稳定访问，用户也不用背着 Google 生态那包袱。

前端一个 script 加一个容器，提交时取 token 跟着表单 POST。后端在写 D1 之前调一次 siteverify，这是唯一必须在服务端做的环节，secret key 只待在 Worker 环境变量里。灰度用环境变量控制，按 IP 哈希分流。

建 widget 时有两个配置我调过。Mode 一开始用 Managed，后台统计里交互挑战出现得挺频繁，切到 Non-interactive 之后误伤率没感觉到变化。Domains 白名单得精确到具体域名，别图省事填顶级域，不然别人把 sitekey 抠走用到别的站，风控数据全乱。

TypeScript

```
const rollout = Number(env.TURNSTILE_ROLLOUT ?? "0");
const enabled = rollout >= 100 || (rollout > 0 && hash(request.ip) % 100 < rollout);
```

同一个用户多次访问结果一致，不会这次让填下次不让。节奏是三天一批，10% 看 widget 在不在干活，50% 盯失败率，第 7 天起全量。对照组别撤太早，我们原定第 7 天全量，实际拖到第 10 天，就因为数据还不够稳。

最要命的是 fail-open。siteverify 是外部依赖，它超时或者搞区域性故障，不该让评论整体瘫掉。

TypeScript

```
try {
  const verify = await siteverify(token, ip);
  if (!verify.success) return reject(verify["error-codes"]);
  status = "approved";
} catch (err) {
  status = "pending";
  metrics.incr("turnstile_fail_open");
  console.warn("turnstile unavailable, fail-open:", err.message);
}
```

验证接口三秒超时，拿 `AbortController` 硬切。超时就放行但把 status 设成 `pending`，进人工审核队列，不直接外显。fail-open 事件写日志加计数，超过阈值发邮件告警。八周里这封邮件响了两次，都是短时超时后自愈。全量后垃圾评论入库从 47 条降到 0，这结果连我自己都有点意外。关键词黑名单还在干活，博彩、casino 这类词直接拒，Turnstile 是主力但不是唯一防线。任何一层失效都不至于全盘崩。

## 踩坑记录

better-auth 配置里有一行特别容易漏。`baseConfig.plugins` 必须展开，否则 `admin()` 和 `apiKey()` 会被 `genericOAuth` 覆盖，表现是博客后台的 `x-api-key` 全部 401。这个坑查了半天才定位到插件数组。

Turnstile 的 token 五分钟过期，而且一次性。用户打开评论区去吃了顿饭，回来提交报 `timeout-or-duplicate`。解法是监听 `cf-turnstile` 的 expired 回调自动 reset，所有失败路径也都先 reset 再允许二次提交。`remoteip` 别忘传，不传也能验证成功，传了能让风控信号更准。错误码要翻成人话给用户看，`invalid-input-response` 显示成校验已过期请重试，别把原始码糊界面上。

后来账号体系改了，只保留渡劫账号 OAuth，不启用邮箱密码，发验证邮件和重置邮件那套也一并删了。genericOAuth 接的是渡劫账号，配了 `pkce`，`mapProfileToUser` 把邮箱直接标成已验证。

边缘上做登录，麻烦基本都落在外围，发信、验证码、会话缓存。核心的 better-auth 配置反倒没几行。渡劫code 的登录也走渡劫账号 OAuth，secret 一样只留在 Worker 侧，前端连密码框都没有。

✿

感谢阅读，希望这篇记录对你有用。

[# D1](/tag/D1)[# Turnstile](/tag/Turnstile)[# Cloudflare Workers](/tag/Cloudflare%2520Workers)[# better-auth](/tag/better-auth)[# 邮件登录](/tag/%25E9%2582%25AE%25E4%25BB%25B6%25E7%2599%25BB%25E5%25BD%2595)
