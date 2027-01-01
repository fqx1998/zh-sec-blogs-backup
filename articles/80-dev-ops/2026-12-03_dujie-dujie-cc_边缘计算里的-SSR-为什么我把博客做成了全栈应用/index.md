---
title: 边缘计算里的 SSR：为什么我把博客做成了全栈应用
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/63.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' D1'
- ' 全栈'
- ' Cloudflare Workers'
- ' SSR'
- ' 边缘计算'
summary: 边缘计算里的 SSR 到底值不值得做。一个博客从三端静态同步迁到 Cloudflare Workers 全栈渲染的动因，D1 存文章、R2 放图音、Queue 处理发布任务，换来了哪些新麻烦。附真实的等待循环、回滚路径和缓存配置。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:33466aa0baf87a481421eab5bb6e598b5a44800587ffbc9a14224836d255bdbc
---

> **原文标题**：边缘计算里的 SSR：为什么我把博客做成了全栈应用
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/63.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[架构](/category/%25E6%259E%25B6%25E6%259E%2584)

![](./images/01.webp)

渡劫·2026年12月3日·5 分钟

边缘计算里的 SSR 到底值不值得做。一个博客从三端静态同步迁到 Cloudflare Workers 全栈渲染的动因，D1 存文章、R2 放图音、Queue 处理发布任务，换来了哪些新麻烦。附真实的等待循环、回滚路径和缓存配置。

[![边缘计算里的 SSR：为什么我把博客做成了全栈应用](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-063.webp)

约 1,500 字5 分钟

早先这博客是纯静态的，一次 push 同步到 CF Pages、GitHub Pages、Gitee 三个地方。听着挺稳，真跑起来我天天惦记的是两边打架和怎么退回去。后来干脆把它做成跑在边缘的全栈应用，Worker 渲染、D1 存文章、R2 放图和音频。这篇唠唠我为啥改，以及换来了哪些新麻烦。

## 静态三端同步，能跑和敢睡是两回事

三端同步最顺的时候，一次 push 全给更新。搭起来不算事，难的是打架的时候听谁的，搞坏了咋退回去。

我们给自己定了几条死规矩。Gitee 那个仓库谁都不许直接推，也不收 PR，它就老老实实当个 force 镜像的目标。CF Pages 和 GitHub Pages 都由 GitHub Actions 从 main 部署，本地的 `wrangler pages deploy` 只调试用。内容只往 `posts.json` 和 `posts/*.body.html` 里进，HTML 产物全靠 `gen_posts.py` 生成。产物能重新生成，就不用吵留哪一份了。

第一个真出问题的地方是 gh-pages 孤儿分支抢跑。部署 job 用 force_orphan 推 gh-pages，镜像 job 要的就是刚生成的那个分支。头一回推的时候它压根不存在，镜像当场失败。后来写了个带退避的等待循环，最多等两分钟。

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

镜像挂了不该把部署这条线给堵了，所以超时就跳过、不报错。Gitee 那边还有个坑，`git push gitee main:gh-pages` 会报 `deny updating a hidden ref`，对隐式 refspec 有额外校验。显式写成 `refs/remotes/origin/gh-pages:refs/heads/gh-pages` 并且带 `--force` 才行，orphan 分支跟 main 没有共同祖先，不强推永远被拒。

回滚这一块，每端都得有自己的后悔药。CF Pages 在 Dashboard 的 Deployments 里选旧版本 Rollback，秒级；Workers 用 `wrangler rollback --version-id <旧版本>`，也是秒级；GitHub Pages 重推旧 commit 让 Actions 跑一遍，分钟级。Git 层面优先 `git revert`，别动不动 reset 加 force push。

回滚没演练过就等于没有。我们隔段时间故意往 main 合一个明显错误的提交，把三条路径全走一遍，记下每条花了多久、有啥副作用。看不见的部署等于没部署，Actions 每次把 commit、三端地址和耗时写进 Step Summary，推完扫一眼就知道出了什么事。

## 全栈的理由，是静态站给不了写操作

评论区、登录、后台编辑、每日推荐音乐，这些都要写状态。静态站能生成 HTML，但没地方放这些。所以我把它搬到了边缘，D1 存文章和评论，R2 放图和音频，Queue 处理发布任务，Durable Objects 撑限流桶。

换皮肤那次倒是验证了件事。三次重构里最后一次不到两天，前面把 CSS 变量层拆干净了。所有组件只认 `--fuwari-*` 和一套语义变量，皮肤文件只干一件事，把这些变量重新赋个值。

CSS

```
.qy-app {
  --qy-ink: #1e2a5a;
  --qy-card: rgba(255, 255, 255, 0.66);
  --fuwari-card-bg: var(--qy-card);
  --fuwari-primary: #4a63c8;
}
```

老组件一行不用动，颜色、圆角、阴影全跟着换。第一版的颜色散在几十个 Tailwind 类里，改一次皮肤等于全站重写。约定先定死，再谈风格。

## 代价，边缘上的缓存和回滚都得重学

CF Pages 会给每个分支、每次 PR 生成独立预览部署，改样式先在预览链接里点点看。Workers 没有分支这概念，灰度靠 `wrangler versions upload` 传新版本，再按百分比一点点切流量，出问题一键退回旧版本。

推完必须验证，这条我当硬规矩执行。

Shell

```
git push origin main && git push gitee main:main
git ls-remote origin main   # 必须等于本地 HEAD
curl -sI https://blog.dujie.cc/ | head -1        # 200
```

千万别用 `git push | tail` 这种管道收尾，退出码被管道吞了，失败也显示成功。`git ls-remote` 比对远端 SHA 和本地 HEAD，防那种以为推了其实根本没推的情况。

改了没生效这类问题本地永远复现不了，它只发生在边缘。HTML 缓存短，`assets/` 底下的静态资源带长缓存头。改完 CSS 不换文件名，用户就一直读旧的。办法是资源文件名带内容哈希，或者部署完 `curl -sI` 核对一下 `cf-cache-status` 和 ETag。

## 踩坑记录

wrangler 报 AuthenticationError，真凶是 `node_modules/.cache/wrangler/pages.json` 里缓存了上一个账号的 ID。CI 每次全新 checkout 没这毛病，本地把 `node_modules/.cache/wrangler/` 和 `~/.config/.wrangler/` 删了就好。

中文 slug 迁到 `15.html` 那次要同时改四处，站内链接、旧地址 301、sitemap 和 RSS、canonical。少改一处，收录就出重复内容。音乐播放器换了三种音源才跑通，网易云直链在 Worker 里拿到的是 404，数据中心出口被限制；iTunes 试听在共享出口上频繁 429；最后列表继续用网易云的推荐接口，播放交给官方 outchain/player 的 iframe，再加 iTunes 和 Audius 两层兜底。

还有一次 rollback 之后 D1 迁移没跟着退，新旧代码短暂不兼容。从那以后定下规矩，迁移只加不改，回滚代码不回滚表结构，靠新代码兼容旧表。回滚要的是最快把服务救回来，复盘往后放。

现在这套玩意儿全跑在 Cloudflare 上，没有服务器也没有运维，改完 push 一下就上线。三端同步那套我还留着给镜像用，主要内容早就搬到了边缘。渡劫code 也是这个思路长出来的，浏览器里的 AI 编程工作台，后端整套住在 Workers 上，编辑器归编辑器，状态归边缘。

✿

感谢阅读，希望这篇记录对你有用。

[# D1](/tag/D1)[# 全栈](/tag/%25E5%2585%25A8%25E6%25A0%2588)[# Cloudflare Workers](/tag/Cloudflare%2520Workers)[# SSR](/tag/SSR)[# 边缘计算](/tag/%25E8%25BE%25B9%25E7%25BC%2598%25E8%25AE%25A1%25E7%25AE%2597)
