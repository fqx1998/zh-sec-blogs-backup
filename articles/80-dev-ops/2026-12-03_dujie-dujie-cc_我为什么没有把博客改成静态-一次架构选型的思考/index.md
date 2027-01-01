---
title: 我为什么没有把博客改成静态：一次架构选型的思考
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/69.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' SSR'
- ' 架构选型'
- ' 静态站'
summary: 博客要不要改成静态站，我的真实取舍。评论、搜索、友链、音乐、后台写作这些需求为什么不适合纯静态，SSR 32 秒和中文 slug 迁移两个坑怎么收的，以及砍掉 5 个项目之后给自己定的边界。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:a27b75d6951369c14a580102f61cacf38ee6069dd5371e0037fdb62f4fb1a4b8
---

> **原文标题**：我为什么没有把博客改成静态：一次架构选型的思考
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/69.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[复盘](/category/%25E5%25A4%258D%25E7%259B%2598)

![](./images/01.webp)

渡劫·2026年12月3日·5 分钟

博客要不要改成静态站，我的真实取舍。评论、搜索、友链、音乐、后台写作这些需求为什么不适合纯静态，SSR 32 秒和中文 slug 迁移两个坑怎么收的，以及砍掉 5 个项目之后给自己定的边界。

[![我为什么没有把博客改成静态：一次架构选型的思考](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-069.webp)

约 1,500 字5 分钟

隔三差五有人问我，博客这么纯内容的东西，干嘛不生成静态扔 Pages 上，又快又省心。我也动过这念头。真把自己的需求列了一遍，又想起前两次重构留下的坑，最后决定继续让 Worker 渲染。这篇记下当时的判断，顺带说两个差点让我改主意的坑。

## 静态能给我的，我心里有数

静态站的好处不用谁科普。构建完一堆 HTML，丢到 Pages 上，带宽和请求数都不限，改完 push 一下就上线，没服务器也没运维。我博客的三端静态站就是这么跑的。

我纠结的点在于，内容型站点的快，主要靠缓存分层。带内容哈希的 JS 和 CSS 让浏览器缓存一年，HTML 短缓存回源校验。这套东西放在 Worker 渲染的页面上照样能配，静态站那份优势，我这边没丢多少。

## 让我留下来的几个功能

评论区是第一个。博客的评论自带模块，文章页底下那块交互、写库、通知都跟着页面走。静态化之后这部分得另起一个服务或者挂第三方脚本，多一个域名多一套配置。

搜索和友链页也一样。友链状态靠抓取任务定时更新，状态会变；搜索读的是同一份文章数据。它们都是随数据变化的页面，生成静态就得等下一次构建。

音乐播放器更折腾。需求是打开首页就能听每日推荐。网易云直链在 Worker 里拿不到 302 的 location，iTunes 试听在 Cloudflare 共享出口上频繁 429。最后用网易云的推荐接口列清单，播放交给官方 outchain 播放器的 iframe，外加 iTunes 和 Audius 两层兜底。这么一套东西塞进纯静态站，等于把一半逻辑搬去浏览器里跑。

还有后台写作、说说、照片墙、时间线。这些页面读的是 D1 里的活数据。我把它们拆成静态产物加动态接口两套，维护量翻倍。

## 两个坑让我重新算账

换成清羽首页那次，首字节从 2 秒涨到 32 秒，还时快时慢。我第一反应是 D1 慢，翻慢查询日志，没有。问题出在首页新加的两个 useSuspenseQuery，分类和标签，没在 loader 里预取。TanStack Start 的 SSR 遇到没就绪的 Suspense 查询，先吐个空壳，等客户端 hydrate 再补。首页整个内容都在那个边界里，用户看到的就是白屏三十秒。

TypeScript

```
loader: async ({ context, deps }) => {
  const [posts, domain] = await Promise.all([
    context.queryClient.ensureQueryData(homePostsQuery(deps.page)),
    context.queryClient.ensureQueryData(siteDomainQuery),
    context.queryClient.prefetchQuery(categoriesQueryOptions),
    context.queryClient.prefetchQuery(tagsQueryOptions),
  ]);
}
```

补上 prefetchQuery 之后稳在 1.8 到 3.2 秒。这坑跟静态不静态没关系，是我 loader 写漏了。当时我确实动摇过，觉得 SSR 太难伺候。

另一个坑是 URL。原来的地址是 `/post/邮箱登录全链路resend-smtp-即插即用`，浏览器一编码变成一长串 %E9%82%AE，分享难看，收录也吃亏。改成 `/post/{id}.html` 之后，站内链接、301、sitemap、RSS、canonical 四处都得同步。我一开始在 loader 里用列表接口查 id 再查详情，SSR 返回 200，浏览器打开却是 404，客户端那次列表查询超时就 throw notFound。正确做法是在数据层按主键查。

TypeScript

```
const numeric = slug.match(/^(\d+)(?:\.html)?$/);
const row = await db.query.PostsTable.findFirst({
  where: numeric
    ? and(eq(PostsTable.id, Number(numeric[1])), isNotNull(PostsTable.publicSnapshotJson))
    : and(eq(PostsTable.publicSlug, slug), isNotNull(PostsTable.publicSnapshotJson)),
});
```

## 换肤那次跟渲染方式无关

三次重构的最后一次，不到两天就搞定。原因是前两次把 CSS 变量层拆干净了，所有组件只认 `--fuwari-*` 和一套语义变量，皮肤文件只负责重新赋值。

CSS

```
.qy-app {
  --qy-ink: #1e2a5a;
  --qy-card: rgba(255, 255, 255, 0.66);
  --fuwari-card-bg: var(--qy-card);
  --fuwari-primary: #4a63c8;
}
```

老组件一行不用动，颜色、圆角、阴影跟着换。这套东西静态站也能用，换肤快没法拿来当选静态的理由。

## 砍项目那次定的边界

我同时养过 9 个在线项目，博客、cone、图床、网关、评论、统计、短链、控制台、主页。今天这个 worker 报错，明天那个 D1 要迁移，文章一篇没多写。后来一口气砍到 4 个，博客、cone、图床桶、dash。删之前先把 D1 导成 SQL，配置和回滚手册推到 GitHub，确认能读才动手。

砍完发现我造了三个轮子。博客评论根本不用那个 comment 项目，图片读图走博客自己的路由，网关里那套东西 dash 里有一份更强的。这事之后我给边界画了一条线，功能能并进现有后端的，就别单开项目。静态化会让文章生成多一条产物流水线，动态数据那边还得再写一套接口。

所以博客留在 Worker 上，图快靠缓存，不靠把页面烧成静态。慢的那次是我 loader 漏了预取，难看的那次是 URL 没设计好，两件事都跟静态化没关系。这套架构现在仍然跑在 Cloudflare 上。想看看同一套边缘栈还能干点别的，渡劫code 打开网页就是个能写代码的 IDE。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# SSR](/tag/SSR)[# 架构选型](/tag/%25E6%259E%25B6%25E6%259E%2584%25E9%2580%2589%25E5%259E%258B)[# 静态站](/tag/%25E9%259D%2599%25E6%2580%2581%25E7%25AB%2599)
