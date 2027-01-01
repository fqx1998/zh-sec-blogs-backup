---
title: 一次 push 要让三端同步，整体架构怎么摆
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/94.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 一次 push，三端自动更新：GitHub Actions 同时部署 Cloudflare Workers/Pages、GitHub Pages 并镜像 Gitee，dujie.cc 域名体系全可达实录。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:a1a1c4fdc28825f5e7ea98f3e459c0a2dd815d6a3c41826496c3092b3a838ff4
---

> **原文标题**：一次 push 要让三端同步，整体架构怎么摆
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/94.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[架构](/category/%25E6%259E%25B6%25E6%259E%2584)

![](./images/01.webp)

渡劫·2026年12月12日·7 分钟

一次 push，三端自动更新：GitHub Actions 同时部署 Cloudflare Workers/Pages、GitHub Pages 并镜像 Gitee，dujie.cc 域名体系全可达实录。

[![一次 push 要让三端同步，整体架构怎么摆](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-094.webp)

约 2,100 字7 分钟

这篇处理的是同一个项目要同时供给 GitHub、Gitee、Cloudflare 三端的问题。目标很朴素，一次 `git push`，三端全部自动更新，国内用户走 Gitee、海外用户走 GitHub / Cloudflare，谁都能打开官网。实际落地时会碰到 Workers 域名绑定 10405、Pages 部署 AuthenticationError、Actions 推 gh-pages 403、Gitee 拒绝 mirror 推送、令牌被 push protection 拦截这些具体故障。读者可以照着搭一套职责分离的三端同步流程，也能在报错时直接定位到对应配置，少在令牌权限和缓存上绕路。

## 一次 push 要让三端同步，整体架构怎么摆

**现象** 官网、博客、API 和代码仓库要同时从国内和海外访问，单靠一个托管点会顾此失彼。

**原因** 静态资源、边缘运行时、代码镜像的职责不同，混在一个平台里既不好做国内镜像，也不好做备用入口。

**修复** 把端拆开，按下面的表分工。Cloudflare Workers 承担主站完整版，Cloudflare Pages 做静态镜像和备用入口，个人官网和博客由 CF Pages 承载，代码仓库用 GitHub + Gitee 双库。

| 端 | 地址 | 干啥的 |
| --- | --- | --- |
| Cloudflare Workers | cone.dujie.cc | 主站完整版，API + 静态资源，边缘直服，不做跳转 |
| Cloudflare Pages | dujiecode-9ka.pages.dev | 静态镜像 + 备用入口 |
| 个人官网 | blog.dujie.cc | CF Pages 承载，国内可达 |
| 博客 | blog.dujie.cc | CF Pages + Gitee Pages 双镜像 |
| 代码仓库 | GitHub + Gitee 双库 | 双向可访问，Issue 集中 |

**验证** 后面会逐项验证域名、工作流和 9 个 URL 的可达性，最终一次 push 能触发完整流程。

## 域名都在 dujie.cc 下，三条 CNAME 怎么配才不让严格 TLS 客户端握手失败

**现象** 早期主机名 `dujie_cone` 带下划线，Python/Go 这类严格 TLS 客户端会因为通配证书不匹配下划线而握手失败。

**原因** 证书通配规则不匹配带下划线的主机名。

**修复** 所有域名都收在 `dujie.cc` 下面，三条 CNAME 记录全走 Cloudflare 代理，也就是小云朵，自动签 TLS。主机名改成无下划线的 `cone.dujie.cc`。

Shell

```
www         CNAME   gjsvip-homepage.pages.dev   ✅ proxied
blog        CNAME   gjsvip-blog.pages.dev      ✅ proxied
dujiecone   CNAME   dujiecode.dujie.workers.dev ✅ proxied
```

**验证** 改完后严格 TLS 客户端握手失败的问题彻底没了。三条记录都走 Cloudflare 代理并自动签 TLS。

## deploy.yml 和 mirror-to-gitee.yml 怎么拆才互不挡道

**现象** 一次 push 到 main 既要部署 Cloudflare，又要同步 Gitee，如果塞进一个工作流容易互相卡住。

**原因** 部署和镜像的目标不同，失败条件也不同。

**修复** 把 `deploy.yml` 和 `mirror-to-gitee.yml` 拆开，前者管部署，后者管镜像。流程如下。

Shell

```
push to main
 ├─ deploy.yml
 │   ├─ build & test（tsc + vitest）
 │   ├─ D1 幂等初始化
 │   ├─ wrangler deploy → Cloudflare Workers
 │   ├─ wrangler pages deploy → Cloudflare Pages
 │   └─ peaceiris/actions-gh-pages → gh-pages 分支
 └─ mirror-to-gitee.yml
     ├─ git push --force gitee main:main
     └─ git push origin/gh-pages → gitee gh-pages（Gitee Pages 源）
```

**验证** 两个工作流各跑各的，push to main 后部署与镜像都能继续，互不挡道。Gitee Pages 源来自 gh-pages，后面需要在 Gitee 网页端开 Pages 服务并选这个分支。

## Workers 域名绑定一直返回 10405 怎么办

**现象** 对所有令牌类型 POST `/accounts/{id}/workers/domains`，一律返回 `10405 Method not allowed for this authentication scheme`。

**原因** 这个账号端点不接受当前认证方案，换令牌类型也过不去。

**修复** 改走 zone 级 routes API，`POST /zones/{zone_id}/workers/routes`，body 给 `{pattern, script}`，配上 Global API Key。

**验证** 一次就过。域名绑定改用 zone 级 routes 后不再卡在 10405。

## 令牌权限怎么选，为什么写 DNS 总被拒

**现象** 用 Account API Token 或 User API Token 写 DNS、绑 Workers 域名时会被拒。User API Token 能读 DNS，POST 写仍返回 `10000`。

**原因** 凭证类型和权限范围不同，权限只选到 Read 时只能读。三级体系如下。

| 凭证类型 | 能干啥 |
| --- | --- |
| Account API Token（cfat_） | 账号端点可用，Zone DNS / Workers domains 全部拒绝 |
| User API Token（cfut_） | DNS 可读，POST 写仍 10000（权限只选到 Read） |
| Global API Key | 全端点通吃，唯一能写 DNS 的凭证 |

**修复** 需要写 DNS 时用 Global API Key，它是唯一能写 DNS 的凭证。Account API Token 只用在账号端点，Zone DNS / Workers domains 会被拒绝。

**验证** 按这张表选凭证，账号端点、DNS 读、DNS 写各自走对应的令牌，不会再拿 Read 权限去硬写。

## wrangler Pages 部署报 AuthenticationError 怎么办

**现象** Pages 部署报 `AuthenticationError`。

**原因** 不是全局配置写错，是 `node_modules/.cache/wrangler/pages.json` 缓存了旧账号 ID，`getCacheFolder` 会往上找 `node_modules`。

**修复** 把 `node_modules/.cache/wrangler/pages.json` 和 `~/.config/.wrangler/wrangler-account.json` 删掉，再重新部署。

**验证** 删完缓存后 Pages 部署恢复。

## gh-pages 推送 403 怎么办

**现象** GitHub Actions 往 `gh-pages` 分支推送时返回 403。

**原因** GitHub Actions 默认 `permissions: contents: read`，`GITHUB_TOKEN` 没有权限推分支。

**修复** 把权限改成 `contents: write`。

**验证** 改完后 `peaceiris/actions-gh-pages` 一次通过。

## Gitee 拒绝 mirror 推送并提示 deny updating a hidden ref 怎么办

**现象** mirror 到 Gitee 时被拒绝，报 `deny updating a hidden ref`。

**原因** 推送 refspec 写得太泛，推到隐藏 ref 上会被 Gitee 拒。

**修复** 改成显式 refspec 保活推送。`git push --force gitee main:main`，再加上 `refs/remotes/origin/gh-pages:refs/heads/gh-pages`。

**验证** 用显式 refspec 后，main 和 gh-pages 分别推送到 Gitee 对应分支，Gitee Pages 用 gh-pages 分支做源。

## 令牌明文进 Git 被 push protection 拦截怎么办

**现象** 文档里带 CF 令牌明文提交时，被 GitHub 的 secret scanning 拦截，报 `GH013`。

**原因** GitHub push protection 会扫描并阻止明文令牌进入仓库。

**修复** 文档里的令牌一律写成占位符 `cfat_xxx...`，真值只进 Secrets。

**验证** 提交里只保留占位符，真值留在 Secrets，push protection 不再因为令牌明文拦截。

## 国内和海外都要能打开，可达性怎么验证

**现象** 国内用户走 Gitee，海外用户走 GitHub / Cloudflare，需要确认每条路径都能打开。

**原因** 不同地区到 GitHub、Cloudflare、Gitee 的网络情况不同，必须有国内镜像和边缘直服。

**修复** `cone.dujie.cc` 由 Workers 承载，边缘直服，不做地域跳转。Gitee Pages 当国内加速镜像，需要在 Gitee 网页端开 Pages 服务，选 `gh-pages` 分支。

**验证** 全站 9 个 URL 实测 200，Cloudflare 自动 TLS，不用手动签证书。

## 收录怎么配，robots、sitemap、IndexNow 和 JSON-LD 怎么落地

**现象** 多域名、多文章上线后，搜索引擎不一定及时知道新 URL。

**原因** 只靠被动抓取，覆盖不全，更新也慢。

**修复** `robots.txt` 加 `sitemap.xml` 覆盖全部域名和文章。通过 IndexNow 协议主动推送，key 文件托管在各站根路径。结构化数据用 JSON-LD Blog / SoftwareApplication，已经嵌进页面。

**验证** IndexNow 7/7 主机验证通过。完整方案见 [《静态博客 SEO 全流程》](static-blog-seo.html)。

## 三端同步最后靠什么稳住

**现象** 一次 push 后，部署、镜像、运行时都要自动跑完。

**原因** 把部署、镜像、运行时混在一起，任何一端出问题都会拖住其他端。

**修复** 职责分离。GitHub Actions 管部署，Gitee 只做代码和 Pages 镜像，Cloudflare 管边缘运行时。

**验证** 一次推送，整条流程生效。Workers 侧完整的选型逻辑另见 [《Cloudflare Workers 全栈实践》](cf-workers-fullstack.html)，剩下的交给自动化。

## 速查

| 问题 | 解法 |
| --- | --- |
| Workers 域名绑定返回 10405 | 改走 zone 级 routes API，`POST /zones/{zone_id}/workers/routes`，body 给 `{pattern, script}`，配 Global API Key |
| 写 DNS 被拒或 POST 返回 10000 | 用 Global API Key，Account/User Token 按权限范围使用 |
| Pages 部署 AuthenticationError | 删 `node_modules/.cache/wrangler/pages.json` 和 `~/.config/.wrangler/wrangler-account.json` |
| gh-pages 推送 403 | 把 Actions 的 `permissions` 改成 `contents: write` |
| Gitee 报 deny updating a hidden ref | 用显式 refspec，`git push --force gitee main:main` 加 `refs/remotes/origin/gh-pages:refs/heads/gh-pages` |
| 令牌明文被 GH013 拦截 | 文档写占位符 `cfat_xxx...`，真值只进 Secrets |
| 严格 TLS 客户端握手失败 | 主机名去掉下划线，改用 `cone.dujie.cc`，CNAME 全走 Cloudflare 代理 |
| 国内访问慢或打不开 | Gitee Pages 做国内镜像，网页端开 Pages 服务并选 `gh-pages` 分支 |
| 多域名收录不全 | `robots.txt` + `sitemap.xml`，IndexNow 推送，JSON-LD 结构化数据 |

✿

感谢阅读，希望这篇记录对你有用。
