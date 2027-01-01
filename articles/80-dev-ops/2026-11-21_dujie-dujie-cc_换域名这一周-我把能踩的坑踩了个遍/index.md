---
title: 换域名这一周，我把能踩的坑踩了个遍
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/51.html
published_at: '2026-11-21'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' 调试'
summary: 域名换完不等于完事，OAuth 回调没改登录直接废、发件域名没验证验证码发不出、DOMAIN 是 secret 改了没用、KV 缓存让前台一直显示旧链接、89 个友链的 logo 全是旧地址。这篇把我这一周真碰到的坑和填法一个个记下来。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:994fc317b4d39d506ff257e69f74a31ff3182c11ee898ff818ece1f9bff338aa
---

> **原文标题**：换域名这一周，我把能踩的坑踩了个遍
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/51.html>
> **发布日期**：2026-11-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年11月21日·7 分钟

域名换完不等于完事，OAuth 回调没改登录直接废、发件域名没验证验证码发不出、DOMAIN 是 secret 改了没用、KV 缓存让前台一直显示旧链接、89 个友链的 logo 全是旧地址。这篇把我这一周真碰到的坑和填法一个个记下来。

[![换域名这一周，我把能踩的坑踩了个遍](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-051.webp)

约 2,100 字7 分钟

换域名难的地方，从来不是改 DNS。那玩意儿五分钟就建好了。要命的是那些你根本想不到的地方，也藏着旧域名。这一周我碰到的几个坑，顺手记下来，你要是也打算换，照着排查能少熬几个通宵。

第一脚就踩空在权限上。我手里有好几个 Cloudflare 的 API Token，`cfat_` `cfut_` 开头的一串，之前读数据一直好好的。结果要建 DNS 记录和 Worker 路由，全给我返回 `403 / 10405`，这帮 token 全是只读的。新建一个 token 吧，权限勾选又是一堆名堂，`Zone:DNS Edit`、Workers Routes Edit 得一个一个配对。折腾半天，最后翻出账号的 Global Key 才彻底通，这是最高权限，等于账号密码，DNS 建记录、删记录、建路由，一把梭。动手之前先确认你的凭据有没有写权限，别像我建个测试 TXT 记录试了三次才发现是 token 的问题。

还有个自定义域的坑。博客、预览、控制台这几个服务，老域名走的是 Cloudflare 的自定义域，custom domain，不是普通路由。我想用 API 把新域名加成自定义域，`workers/scripts/{name}/domains` 这个接口，不管用 token 还是 Global Key，一律返回 `10405` 说没权限。查了一圈，这是接口本身的限制，跟 token 无关。最后发现项目配套的 `cf deploy` 部署工具有另一套接口，部署的时候顺手就把 `blog.dujie.cc` 注册成了自定义域。绕开 API，用部署工具建，最省事。

最阴的一个坑，是 `DOMAIN` 这个变量。换完域名我打开 sitemap.xml 一看，里面全是旧域名。构建产物里 grep 一遍，新域名好好的，怎么线上就吐旧的？排查半天才发现，`DOMAIN` 和 `BETTER_AUTH_URL` 这两个，在 Worker 里是 `secret_text`，不是普通 var。这种 secret 是单独用 `wrangler secret put` 写进去的，改 `.dev.vars`、改环境变量、重新构建部署，通通不生效，跟焊死了一样。最后只能这么干。

Shell

```
echo "blog.dujie.cc" | npx wrangler secret put DOMAIN --name dujie-blog
echo "https://blog.dujie.cc" | npx wrangler secret put BETTER_AUTH_URL --name dujie-blog
```

写完还得再部署一次才生效，secret 变更不会自动触发新版本。这一来一回，半天没了。以后排查改了没生效，先去 `wrangler secret list` 看看那个变量是不是 secret，是的话改配置文件就是白忙。

最吓人的坑是 OAuth 回调，差点让全站登录瘫痪。博客和渡劫code 都走统一登录，原理是 OAuth2，在 A 站点点登录，跳到认证中心，认证完再跳回来。跳回来的那个地址，`redirect_uri`，是在认证中心的数据库里登记过白名单的，必须一字不差，否则直接 400 拒绝。我换域名之后，`oauth_clients` 表里登记的还是旧的。

纯文本

```
渡劫博客 → https://www.520691.xyz/api/auth/oauth2/callback/...
渡劫code → https://dujiecone.520691.xyz/api/auth/sso/callback
```

你可能会想，旧域名不是会 301 吗，跳过去不就行了？想多了。OAuth 回调的 URL 上带着一次性的 `code` 参数，301 跳转会把它弄丢，跳过去登录就失败了。光靠 301 救不了，必须去数据库里把回调白名单改成新域名。改完我实测过，新域名的回调返回 302，正常跳登录页，旧域名的返回 400，被拒，这才算真通了。只要有统一登录或第三方登录，换域名第一件事就是改认证服务端的回调白名单，不然用户就是密码对了但登不进去，你还以为是验证码的毛病。

发件域名也栽了一回。我把发件人从 `noreply@520691.xyz` 改成 `noreply@dujie.cc`，想着顺理成章，结果发测试邮件，Resend 直接报错，`dujie.cc domain is not verified`。新域名没验证，邮件发不出去。这意味着邮箱登录注册全废，用户填了邮箱、点了发送验证码，后台发不出去，用户等半天收不到，还以为系统坏了。Resend 验证一个域名，要加 MX、SPF、DKIM、DMARC 一组 DNS 记录，其中 DKIM 的公钥是每个域名独有的，得去后台点 Add Domain 才给你。偏偏我这个 Resend 的 API key 是仅发信的受限 key，查不了域名、加不了域名。用账号密码登网页去加，网络又不稳定，折腾好几回没成。最后换了个思路，直接走 QQ 邮箱 SMTP，授权码方式，验证过能发，绕开了 Resend 这道坎。发件人换域名等于必须重新验证域名，这一步比想起来的麻烦，换域后一定要亲自发一封测试邮件确认。

还有个让我有点怀疑人生的，数据库全清干净了，前台还显示旧链接。我把所有表里的旧域名都改了，一查残留 0，结果打开前台，友链的 logo、文章封面还是 `media.520691.xyz`。CDN 缓存清了没用，换 UA 也没用。最后发现是服务端的 KV 缓存，这个博客有一层 KV，页面数据被缓存着，`system` 这个 key 存着站点配置，导航链接，`posts:list:*` 缓存着文章列表，含封面。数据库改了，KV 里还是旧数据，TTL 没过期就一直吐旧的。解法是把相关缓存 key 全删掉，让系统下次请求重新生成。

Python

```
for k in keys:
    if k == 'system' or ':posts:list:' in k:
        requests.delete(f".../storage/kv/namespaces/{KV}/values/{k}")
```

删完再看，前台立刻干净。数据库和缓存是两套数据，改完数据库必须同步清 CDN 和 KV，不然你以为改好了，用户看到的还是旧的。

旧域名藏得最深的，是那些犄角旮旯的字段。我一开始只改了文章正文，`content_markdown` 和 `content_json`，以为齐活了，结果有人提醒我好多文章用的还是旧项目地址，一查全库，旧域名藏在这些地方。

| 表.字段 | 行数 | 是啥 |
| --- | --- | --- |
| `circle_posts.author_avatar` | 358 | 朋友圈头像 |
| `friend_links.logo_url` | 88 | 友链 logo |
| `posts.public_snapshot_json` | 37 | 文章发布快照 |
| `media.url` | 30 | 媒体库文件地址 |
| `search_documents.*` | 一堆 | 搜索索引 |
| `system_config.config_json` | 1 | 站点配置，导航里的渡劫code |

用 SQL 的 `replace()` 一整列一整列改，十几条语句就搞定，比如友链那列。

SQL

```
UPDATE friend_links SET logo_url =
  replace(logo_url, 'media.520691.xyz', 'media.dujie.cc')
WHERE logo_url LIKE '%520691%';
```

但这里得留个心眼，`slug` / `public_slug` 这类文章 URL 标识绝对不能动。它是文章的永久链接，改了已发布的 URL 全断，SEO 直接归零。替换的时候要挑字段，资源 URL、配置、正文能改，URL 标识和临时数据，验证码记录，不能碰。

最后一个，旧域名的 301 被一个自定义域挡住了。旧域名得全站 301 到新域保权重，我建了个 301 Worker，把旧 zone 所有路由都指向它。大部分子域都对了，但 `www.520691.xyz` 死活超时。原因是 `www` 之前绑在博客 Worker 上当自定义域，优先级比路由高，路由接管不了。得先解绑这个自定义域，结果解绑的时候 Cloudflare 把对应的 DNS 记录一起删了，域名直接解析不了，HTTP 000，又得手动补一条 `AAAA 100::` 占位记录。一顿操作下来，11 个子域终于全部 301 到新域，路径保留，权重能传过去。

回头看这一周，其实干的就是一件事，把所有指着旧资产的东西，平平稳稳改个道。难就难在所有这两个字，DNS、路由、证书、OAuth 回调、发件域名、缓存、数据库每个表、友链、搜索引擎，哪一处漏了都不行。我的笨办法就一条，换完之后全站 grep、全库 LIKE 查一遍旧域名，一个不留，再清 CDN 和 KV，最后亲自走一遍登录、发邮件、看前台这三件事。三样都过了，才算真换干净。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# 调试](/tag/%25E8%25B0%2583%25E8%25AF%2595)
