---
title: 建 DNS 记录和 Worker 路由一直返回 403 / 10405 怎么办
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/122.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 13-network-system
tags: []
summary: 域名换完不等于完事，OAuth 回调没改登录直接废、发件域名没验证验证码发不出、DOMAIN 是 secret 改了没用、KV 缓存让前台一直显示旧链接、89 个友链的 logo 全是旧地址。这篇把我这一周真碰到的坑和填法一个个记下来。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:7e3aa0f9fd9772cd369100124a55e2bccf6f1b18e84c59db81d013d8881587d6
---

> **原文标题**：建 DNS 记录和 Worker 路由一直返回 403 / 10405 怎么办
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/122.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·8 分钟

域名换完不等于完事，OAuth 回调没改登录直接废、发件域名没验证验证码发不出、DOMAIN 是 secret 改了没用、KV 缓存让前台一直显示旧链接、89 个友链的 logo 全是旧地址。这篇把我这一周真碰到的坑和填法一个个记下来。

[![建 DNS 记录和 Worker 路由一直返回 403 / 10405 怎么办](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-122.webp)

约 2,400 字8 分钟

换域名真正麻烦的地方不在 DNS 记录本身，那玩意儿五分钟就建好了。麻烦在于旧域名会以各种形式藏在权限、路由、secret、OAuth 白名单、发件域名、KV 缓存和数据库字段里，哪一处漏了都不行。这篇把一次完整迁移里踩到的坑整理成可执行的排查步骤，适合正在把站点从一个域名搬到另一个域名、并且用 Cloudflare Workers + Wrangler + Resend + OAuth 统一登录这套组合的人。照着做能少熬几个通宵，也能知道每一步改完怎么验证是不是真的生效。

## 建 DNS 记录和 Worker 路由一直返回 403 / 10405 怎么办

**现象** 手里好几个 `cfat_` `cfut_` 开头的 Cloudflare API Token，读数据一直好好的，一到建 DNS 记录和 Worker 路由就全返回 `403 / 10405`。

**原因** 这些 token 全是只读的。新建 token 时权限勾选又是一堆名堂，`Zone:DNS Edit`、Workers Routes Edit 得一个一个配对，漏一个就白搭。Global Key 是账号的最高权限，等于账号密码，DNS 建记录、删记录、建路由都能干。

**修复** 动手之前先确认凭据有没有写权限。别像我建个测试 TXT 记录试了三次才发现是 token 的问题。权限实在配不明白，就翻出账号的 Global Key。

**验证** 用测试 TXT 记录建一条、删一条，确认写权限通了，再去动正式记录和路由。

## 用 API 把新域名加成自定义域，返回 10405 怎么办

**现象** 博客、预览、控制台这几个服务，老域名走的是 Cloudflare 的自定义域（custom domain），不是普通路由。想用 API 把新域名加成自定义域，调 `workers/scripts/{name}/domains` 这个接口，不管用 token 还是 Global Key，一律返回 `10405` 说没权限。

**原因** 这是接口本身的限制，跟 token 无关。

**修复** 项目配套的 `cf deploy` 部署工具有另一套接口，部署的时候顺手就把 `blog.dujie.cc` 注册成了自定义域。绕开 API，用部署工具建，最省事。

**验证** 部署完成后在 Cloudflare 后台确认自定义域已经挂到对应的 Worker 上。

## 改了配置也重新部署了，线上还是旧域名怎么办

**现象** 换完域名打开 sitemap.xml，里面全是旧域名。构建产物里 grep 一遍，新域名好好的，线上就是吐旧的。改 `.dev.vars`、改环境变量、重新构建部署，通通不生效。

**原因** `DOMAIN` 和 `BETTER_AUTH_URL` 这两个，在 Worker 里是 `secret_text`，不是普通 var。secret 是单独用 `wrangler secret put` 写进去的，跟配置文件里的值不是一回事，改配置文件等于白忙。

**修复** 用 `wrangler secret put` 重新写这两个值。

Shell

```
echo "blog.dujie.cc" | npx wrangler secret put DOMAIN --name dujie-blog
echo "https://blog.dujie.cc" | npx wrangler secret put BETTER_AUTH_URL --name dujie-blog
```

写完还得再部署一次才生效，secret 变更不会自动触发新版本。

**验证** 先跑 `wrangler secret list`，看看那个变量是不是 secret，是的话改配置文件就是白忙。再打开 sitemap.xml 确认已经换成新域名。

## 换域名后 OAuth 回调返回 400、用户登不进去怎么办

**现象** 博客和渡劫code 都走统一登录，原理是 OAuth2，在 A 站点点登录，跳到认证中心，认证完再跳回来。换域名之后登录直接 400，用户密码对了也进不去。

**原因** 跳回来的地址 `redirect_uri` 是在认证中心的数据库里登记过白名单的，必须一字不差，否则直接 400 拒绝。换域名之后，`oauth_clients` 表里登记的还是旧的。

纯文本

```
渡劫博客 → https://www.520691.xyz/api/auth/oauth2/callback/...
渡劫code → https://dujiecone.520691.xyz/api/auth/sso/callback
```

旧域名虽然会 301，但 OAuth 回调的 URL 上带着一次性的 `code` 参数，301 跳转会把它弄丢，跳过去登录照样失败。光靠 301 救不了。

**修复** 去认证中心的数据库里把回调白名单改成新域名。只要有统一登录或第三方登录，换域名第一件事就是改认证服务端的回调白名单，不然用户就是密码对了但登不进去，你还以为是验证码的毛病。

**验证** 实测新域名的回调返回 302，正常跳登录页；旧域名的返回 400，被拒。两个都对上才算真通了。

## 换发件域名后 Resend 报 domain is not verified 怎么办

**现象** 把发件人从 `noreply@520691.xyz` 改成 `noreply@dujie.cc`，发测试邮件时 Resend 直接报错，`dujie.cc domain is not verified`。邮箱登录注册全废，用户填了邮箱、点了发送验证码，后台发不出去，用户等半天收不到，还以为系统坏了。

**原因** 新域名没验证，邮件发不出去。Resend 验证一个域名要加 MX、SPF、DKIM、DMARC 一组 DNS 记录，其中 DKIM 的公钥是每个域名独有的，得去后台点 Add Domain 才给你。偏偏这个 Resend 的 API key 是仅发信的受限 key，查不了域名、加不了域名。用账号密码登网页去加，网络又不稳定，折腾好几回没成。

**修复** 换个思路，直接走 QQ 邮箱 SMTP，授权码方式，验证过能发，绕开了 Resend 这道坎。

**验证** 发件人换域名等于必须重新验证域名，这一步比想起来的麻烦。换域后一定要亲自发一封测试邮件确认收得到。

## 数据库里的旧域名清干净了，前台还显示旧链接怎么办

**现象** 把所有表里的旧域名都改了，一查残留 0，结果打开前台，友链的 logo、文章封面还是 `media.520691.xyz`。CDN 缓存清了没用，换 UA 也没用。

**原因** 服务端的 KV 缓存。这个博客有一层 KV，页面数据被缓存着，`system` 这个 key 存着站点配置和导航链接，`posts:list:*` 缓存着文章列表，含封面。数据库改了，KV 里还是旧数据，TTL 没过期就一直吐旧的。

**修复** 把相关缓存 key 全删掉，让系统下次请求重新生成。

Python

```
for k in keys:
    if k == 'system' or ':posts:list:' in k:
        requests.delete(f".../storage/kv/namespaces/{KV}/values/{k}")
```

**验证** 删完再看，前台立刻干净。数据库和缓存是两套数据，改完数据库必须同步清 CDN 和 KV，不然你以为改好了，用户看到的还是旧的。

## 全库还有旧域名，哪些字段能改哪些不能改

**现象** 一开始只改了文章正文，`content_markdown` 和 `content_json`，以为齐活了，结果好多文章用的还是旧项目地址。全库一查，旧域名藏在这些地方。

| 表.字段 | 行数 | 是啥 |
| --- | --- | --- |
| `circle_posts.author_avatar` | 358 | 朋友圈头像 |
| `friend_links.logo_url` | 88 | 友链 logo |
| `posts.public_snapshot_json` | 37 | 文章发布快照 |
| `media.url` | 30 | 媒体库文件地址 |
| `search_documents.*` | 一堆 | 搜索索引 |
| `system_config.config_json` | 1 | 站点配置，导航里的渡劫code |

**原因** 正文只是其中一处，资源地址、头像、发布快照、搜索索引、站点配置里都可能留着旧域名。

**修复** 用 SQL 的 `replace()` 一整列一整列改，十几条语句就搞定，比如友链那列。

SQL

```
UPDATE friend_links SET logo_url =
  replace(logo_url, 'media.520691.xyz', 'media.dujie.cc')
WHERE logo_url LIKE '%520691%';
```

但这里得留个心眼，`slug` / `public_slug` 这类文章 URL 标识绝对不能动。它是文章的永久链接，改了已发布的 URL 全断，SEO 直接归零。替换的时候要挑字段，资源 URL、配置、正文能改，URL 标识和临时数据、验证码记录不能碰。

**验证** 全库 LIKE 再查一遍旧域名，残留为 0 才算完。

## 旧域名全站 301，www 子域死活超时怎么办

**现象** 旧域名得全站 301 到新域保权重，建了个 301 Worker，把旧 zone 所有路由都指向它。大部分子域都对了，但 `www.520691.xyz` 死活超时。

**原因** `www` 之前绑在博客 Worker 上当自定义域，优先级比路由高，路由接管不了。

**修复** 先解绑这个自定义域。解绑的时候 Cloudflare 把对应的 DNS 记录一起删了，域名直接解析不了，HTTP 000，再手动补一条 `AAAA 100::` 占位记录。

**验证** 11 个子域全部 301 到新域，路径保留，权重能传过去。

## 速查

回头再看，整件事就是把所有指着旧资产的东西平平稳稳改个道。难就难在“所有”这两个字，DNS、路由、证书、OAuth 回调、发件域名、缓存、数据库每个表、友链、搜索引擎，哪一处漏了都不行。笨办法就一条，换完之后全站 grep、全库 LIKE 查一遍旧域名，一个不留，再清 CDN 和 KV，再亲自走一遍登录、发邮件、看前台这三件事。三样都过了，才算真换干净。

| 问题 | 关键原因 | 解法 |
| --- | --- | --- |
| 建 DNS 记录或路由返回 403 / 10405 | token 只有读权限 | 换有写权限的 token 或 Global Key，先用测试 TXT 记录验证 |
| 自定义域接口返回 10405 | 接口本身不支持 | 用 `cf deploy` 部署时注册自定义域 |
| 改了配置线上还是旧值 | `DOMAIN`、`BETTER_AUTH_URL` 是 `secret_text` | `wrangler secret put` 重写，再部署一次 |
| OAuth 回调 400 | 白名单里还是旧域名，301 会丢 `code` | 改 `oauth_clients` 里的回调地址，以新域名 302、旧域名 400 为准 |
| Resend 报 domain is not verified | 新域名没做 MX、SPF、DKIM、DMARC 验证 | 换 QQ 邮箱 SMTP 授权码，或后台 Add Domain 后补 DNS 记录 |
| 前台还显示旧链接 | KV 里缓存了 `system` 和 `posts:list:*` | 删对应 KV key，同时清 CDN |
| 全库残留旧域名 | 只改了正文，头像、logo、快照、搜索索引没动 | 按字段 `replace()`，别碰 `slug` / `public_slug` |
| www 子域 301 超时 | 自定义域优先级高于路由 | 解绑自定义域，补 `AAAA 100::` 占位记录 |

✿

感谢阅读，希望这篇记录对你有用。
