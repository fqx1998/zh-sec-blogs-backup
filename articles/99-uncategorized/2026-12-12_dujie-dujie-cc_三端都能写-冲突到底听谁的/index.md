---
title: 三端都能写，冲突到底听谁的
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/96.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: gh-pages 孤儿分支竞态、Gitee 隐式 refspec 拒绝、每端独立的回滚路径、git ls-remote 强制验证——把三端同步从「能跑」打磨到「敢睡」。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:cdbb6d43b9d02dab0c42370bea4435fe9439dbe940430777b9e4bf78ee67ee5a
---

> **原文标题**：三端都能写，冲突到底听谁的
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/96.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[架构](/category/%25E6%259E%25B6%25E6%259E%2584)

![](./images/01.webp)

渡劫·2026年12月12日·7 分钟

gh-pages 孤儿分支竞态、Gitee 隐式 refspec 拒绝、每端独立的回滚路径、git ls-remote 强制验证——把三端同步从「能跑」打磨到「敢睡」。

[![三端都能写，冲突到底听谁的](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-096.webp)

约 2,100 字7 分钟

三端同步最顺的情况在[上一篇](three-end-sync.html)里已经跑通了，一次 push，CF Pages、GitHub Pages、Gitee 全给更新。真发内容之后，麻烦的是另外两件事。几个地方同时能写的时候冲突听谁的，以及发出去发现坏了怎么退回来。如果你已经在用 GitHub Actions 往三端部署，迟早会碰上推送互相打架、Gitee 拒收、令牌被扫描拦下、推完页面没更新这些事。这篇把每种情况拆开，讲清楚原因、怎么修、修完怎么确认，以及真改坏了怎么回滚。

## 三端都能写，冲突到底听谁的

**现象** 同一次发布，Gitee 仓库能直接推，CF Pages 本地能 `wrangler pages deploy`，页面 HTML 也能手改。几个入口都能动线上内容，出事时说不清哪份算数。

**原因** 能写的地方太多，谁都能改，冲突就没有裁判。

**修复** 定几条死规矩，把写入点收窄。

- Gitee 那个仓库，谁都不许直接往上推、也不收 PR，它就老老实实当个 `--force` 镜像的目标，它的 gh-pages 就给 Gitee Pages 当源用
- CF Pages 和 GitHub Pages 都由 GitHub Actions 从 main 部署，本地那个 `wrangler pages deploy` 就调试时候用用，别拿它正经发
- 内容只往 `posts.json` 和 `posts/*.body.html` 里进，HTML 产物全靠 `gen_posts.py` 生成。手改了页面跟元数据对不上这类架，直接掐掉

**验证** 判断标准就一条，产物能不能重新生成。能重新生成，就不用吵留哪一份。

> 产物能重新生成，就不用吵留哪一份了。说真的，这是三端同步里最值钱的一个决定。

## gh-pages 还没生成，镜像 job 就失败了怎么办

**现象** 头一回推的时候，镜像 job 当场失败。

**原因** 部署 job 用 peaceiris/actions-gh-pages，靠 `force_orphan` 推 gh-pages。镜像 job 要的就是刚生成的那个 gh-pages，可第一次推的时候 gh-pages 压根还不存在。

**修复** 写个带退避的等待循环，最多等 2 分钟，超时就跳过、不报错。

Shell

```
for i in $(seq 1 12); do
  if git fetch origin '+refs/heads/gh-pages:refs/remotes/origin/gh-pages' 2>/dev/null; then
    echo "gh-pages 已就绪"; exit 0
  fi
  echo "等待 gh-pages 生成… ($i/12)"; sleep 10
done
echo "gh-pages 等待超时，跳过"
```

**验证** 日志里出现 `gh-pages 已就绪` 就继续往下走。镜像挂了不该把部署这条线给堵了。

## Gitee 报 deny updating a hidden ref 怎么办

**现象** 早期执行 `git push gitee main:gh-pages`，直接报 `deny updating a hidden ref`。

**原因** Gitee 对隐式的 refspec 有额外校验。

**修复** 显式写成 `refs/remotes/origin/gh-pages:refs/heads/gh-pages` 保活推就行。还有，镜像必须带 `--force`。orphan 分支跟 main 没有共同祖先，不强推永远被拒。

**验证** push 不再被拒，远端 gh-pages 跟着更新到刚推的提交。

## CF 令牌明文被 push protection 拦下怎么办

**现象** GitHub 的 secret scanning 会拦那种把 CF 令牌写明文的提交。

**原因** 令牌进了仓库历史，等于公开。

**修复** 文档和 workflow 里一律用占位符（`cfat_xxx`），真值只进 Secrets。本地手滑提交了，就用 `git filter-repo` 清历史，然后立马把令牌轮换掉。

**验证** 历史里搜不到明文令牌，Secrets 里放的是轮换后的新值。扫描拦你一下只是提醒，别等它拦。

## wrangler 报 AuthenticationError 怎么办

**现象** Pages 部署报 AuthenticationError。

**原因** 真凶是 `node_modules/.cache/wrangler/pages.json` 里缓存了上一个账号的 ID。CI 里每次都是全新 checkout，没这毛病。

**修复** 本地复现的话，把 `node_modules/.cache/wrangler/` 和 `~/.config/.wrangler/` 删了就好。

**验证** 重新跑一次 Pages 部署，认证通过。

## 改坏了怎么回滚，每一端分别怎么退

**现象** 上线发现坏了，要最快退回去。

**原因** 三端机制不同，没有统一的回滚按钮。

**修复** 每端用自己的后悔药。

| 端 | 咋回滚 | 多久 |
| --- | --- | --- |
| Cloudflare Pages | Dashboard → Deployments → 选旧版本 Rollback | 秒级，无需 git 操作 |
| Cloudflare Workers | `wrangler rollback --version-id <旧版本>` | 秒级 |
| GitHub Pages | 重新 push 旧 commit 到 main，Actions 重跑 | 分钟级 |
| Gitee Pages | 跟随 GitHub 重推，无需单独操作 | 分钟级 |

Git 层面要回滚，优先 `git revert`，别动不动 `reset --hard` 加 force push。revert 保留历史，对一起干活的人也安全，只有确认远端没别人依赖了才 force。D1 的 schema 变更也一样，迁移只加不改，回滚代码不回滚表结构，靠新代码兼容旧表保证随时能退（评论系统的表结构在[评论系统实战](blog-comment-system.html)）。

**验证** 回滚要的不是回到过去，是最快把服务救回来。先止损，再复盘，这顺序反过来就麻烦了。

## push 成功不等于部署成功，推完怎么验证

**现象** `git push` 返回成功，站点可能还是旧的，甚至根本没推上去。

**原因** 管道会吞退出码，`git ls-remote` 能发现那种以为推了其实没推的情况，github.com 还有间歇性超时。

**修复** 收尾检查当硬规矩执行。

Shell

```
git push origin main && git push gitee main:main
git ls-remote origin main   # 必须等于本地 HEAD
curl -sI https://blog.dujie.cc/ | head -1        # 200
curl -sI https://gjsvip.github.io/blog/ | head -1 # 200（可能 404：Pages 部署中）
```

- 千万别用 `git push | tail` 这种管道收尾。退出码被管道吞了，失败也显示成功
- `git ls-remote` 比对远端 SHA 和本地 HEAD，防那种以为推了其实根本没推的情况
- github.com 间歇性超时老毛病了，最多重试 6 次、间隔 15 秒，不搞无限重试
- 验证脚本本身也进仓库，新人第一次推就能照着跑，不用靠谁口头传

**验证** 远端 SHA 等于本地 HEAD，两个地址 `curl -sI` 返回 200。GitHub Pages 偶尔 404，那是 Pages 还在部署中。

### CF Pages 改了没生效，边缘缓存怎么查

**现象** 推完站点，刷新一看还是旧页面。

**原因** 九成是边缘缓存闹的。HTML 缓存短，但 `assets/` 底下的静态资源带长缓存头。你改完 CSS 不换文件名，用户就一直读旧的。

**修复** 资源文件名带内容哈希，或者部署完 `curl -sI` 核对一下 `cf-cache-status` 和 ETag。

**验证** 这类问题本地永远复现不了，它只发生在边缘。静态资源的缓存策略和 sitemap 部署的完整流程，在[静态博客 SEO 全流程](static-blog-seo.html)里。

## 上线前怎么先看效果，灰度怎么切

**现象** 合完 main 才发现样式炸了。

**原因** 没有预览，直接上生产。

**修复** CF Pages 会给每个分支、每次 PR 都生成一个独立的预览部署（`<hash>.gjsvip-blog.pages.dev`）。改样式、改模板，先用预览链接自己点点看，没问题再合 main。Workers 端没有分支这概念，灰度靠 `wrangler versions upload` 上传新版本，再按百分比一点点切流量，出问题一键退回旧版本，比直接 `deploy` 覆盖安全多了。Gitee Pages 没预览机制，也不需要，它只镜像已经验过的 gh-pages。

**验证** 三端各用各的灰度手段，放行的标准就一条，main 上的版本。每次部署完，Actions 把这次的 commit、三端地址和耗时写进 Step Summary。看不见的部署等于没部署。

## 回滚没演练过，等于没有

**现象** 真出事才第一次点回滚，手忙脚乱。

**原因** 回滚这玩意儿没演练过，就等于没有，文档也写不出来。

**修复** 隔段时间搞一次故障演习，故意往 main 合一个明显错误的提交，然后把三条回滚路径全走一遍，CF Pages Dashboard 回滚、`wrangler rollback`、`git revert`，记下每条花了多久、有啥副作用。早前有一次 rollback 之后 D1 迁移没跟着退，新旧代码短暂不兼容，从那以后就定下规矩，迁移只加不退、新代码兼容旧表。

**验证** 三条路径都走通，耗时和副作用有记录。回滚的底气是练出来的。

## 速查

| 问题 | 解法 |
| --- | --- |
| 三端都能写，冲突听谁的 | main 是唯一老大，Gitee 只做 `--force` 镜像，产物由 `gen_posts.py` 生成 |
| 首次推 gh-pages，镜像 job 失败 | 等待循环最多 2 分钟，超时跳过，不堵部署 |
| Gitee 报 `deny updating a hidden ref` | 显式 refspec，镜像加 `--force` |
| CF 令牌明文被 secret scanning 拦 | 用占位符 `cfat_xxx`，`git filter-repo` 清历史，轮换令牌 |
| wrangler 报 AuthenticationError | 删 `node_modules/.cache/wrangler/` 和 `~/.config/.wrangler/` |
| 改坏了要回滚 | CF Pages Dashboard Rollback、`wrangler rollback`、GitHub 重推旧 commit、Gitee 跟随 |
| push 成功但没部署 | `git ls-remote` 比对 SHA，`curl -sI` 查 200，别用管道收尾 |
| 改了没生效 | 资源文件名带内容哈希，查 `cf-cache-status` 和 ETag |
| 上线前想先看效果 | CF Pages 分支预览，Workers 用 `wrangler versions upload` 灰度 |
| 回滚没底 | 定期故障演习，三条路径都走一遍 |

✿

感谢阅读，希望这篇记录对你有用。
