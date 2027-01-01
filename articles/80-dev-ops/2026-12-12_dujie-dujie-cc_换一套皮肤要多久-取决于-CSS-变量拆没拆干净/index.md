---
title: 换一套皮肤要多久，取决于 CSS 变量拆没拆干净
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/119.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 三个月换了三套设计系统，从 Kanade 的樱粉、Xinghui 的深空到清羽的云光。皮肤层怎么隔离、SSR 为什么突然要 32 秒、中文 slug 怎么迁到 15.html、音乐播放器换了三种音源才跑通，都在这篇里。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:8de47f374dc32f421ce2199c70ae0ad104eb24976f2a2dafaaa23184f4e1a96a
---

> **原文标题**：换一套皮肤要多久，取决于 CSS 变量拆没拆干净
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/119.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)

![](./images/01.webp)

渡劫·2026年12月12日·6 分钟

三个月换了三套设计系统，从 Kanade 的樱粉、Xinghui 的深空到清羽的云光。皮肤层怎么隔离、SSR 为什么突然要 32 秒、中文 slug 怎么迁到 15.html、音乐播放器换了三种音源才跑通，都在这篇里。

[![换一套皮肤要多久，取决于 CSS 变量拆没拆干净](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-119.webp)

约 1,800 字6 分钟

这套博客前端前后推翻过三次，从 Fuwari 原生到樱粉玻璃卡，再到深空 Bento，最后定在 blog.liushen.fun 的清羽云光。如果你也在 Cloudflare 上用 TanStack Start 这套东西搭全栈博客，换过皮、迁过 URL、接过第三方音源，下面这些坑大概会挨个碰上。这里记的是换肤、SSR 首字节、URL 迁移、音频代理、移动端布局这几件事上具体卡在哪、为什么卡、怎么改、改完怎么确认。整套东西跑在 Worker 渲染、D1 存文章、R2 放图和音频、Queue 处理发布任务的组合上，没有服务器，也没有运维。

## 换一套皮肤要多久，取决于 CSS 变量拆没拆干净

**现象** 三次重构里最后一次不到两天就跑完了，前两次各拖了很久。

**原因** 第一版把颜色散在几十个 Tailwind 类里，改一次皮肤基本等于全站重写。后面把 CSS 变量层拆干净，所有组件只认 `--fuwari-*` 和一套语义变量（背景、卡片、文字、主色、边框），皮肤文件只干一件事，给这些变量重新赋值。

**修复** 皮肤文件就是一层变量覆盖。

CSS

```
.qy-app {
  --qy-ink: #1e2a5a;
  --qy-card: rgba(255, 255, 255, 0.66);
  --fuwari-card-bg: var(--qy-card);
  --fuwari-primary: #4a63c8;
}
```

**验证** 老组件一行都不用动，颜色、圆角、阴影全跟着换。所以皮肤不是一份「主题文件」，而是一层变量的约定。约定先定死，再谈风格。

## 首页首字节从 2 秒涨到 32 秒怎么办

**现象** 换成清羽首页之后，首字节从 2 秒涨到 32 秒，还时快时慢，浏览器里看着就是白屏 30 秒。

**原因** 第一反应是 D1 慢，翻了慢查询日志，没有异常。真正的原因在首页新加的两个 `useSuspenseQuery`，分类和标签，它们的结果没在 loader 里预取。TanStack Start 的 SSR 碰到还没就绪的 Suspense 查询不会卡住输出，而是把这段留到客户端 hydrate 之后再补。坏就坏在首页整个内容都包在这个边界里，HTML 先吐一个空壳，浏览器再发请求、再等 D1、再渲染。

**修复** 在 loader 里把这几个查询预取掉。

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

**验证** 首字节稳在 1.8 到 3.2 秒。判断标准就一条，首屏会渲染的 `useSuspenseQuery` 必须在 loader 里预取，否则你拿到的是一个「看着能跑、其实在等客户端」的假 SSR。

## 中文 slug 被浏览器编码成一长串 %E9 怎么办

**现象** 原来的文章地址是 `/post/邮箱登录全链路resend-smtp-即插即用`，浏览器一编码就成一长串 `%E9%82%AE`，分享出去难看，收录也吃亏。

**原因** 对外地址直接用中文标题生成，没有稳定又短的标识。

**修复** 改成 `/post/{id}.html`。迁移要一次干完四件事，漏掉任何一件都会留下 404 或者重复收录。

- 所有站内链接改数字，卡片、轮播、归档、说说、照片墙、搜索、上下篇、后台「查看线上」
- 旧地址 301 到新地址，保住已有收录
- `sitemap.xml` 和 RSS 里的 `loc`/`link` 同步换成数字地址
- canonical 指向新地址，避免重复内容

**验证** 抽查几条旧链接能 301 到新地址，sitemap 和 RSS 里不再出现编码后的中文路径，页面源码里的 canonical 已经是新地址。

## 改完 URL 后 SSR 返回 200、浏览器里却是 404 怎么办

**现象** SSR 返回的是 200，可浏览器里打开同一篇文章是 404。

**原因** 一开始我在 loader 里用「列表接口查 id，拿 slug，再查详情」的方式解析参数。客户端那次列表查询失败或者超时，`find` 不到就 `throw notFound`，同一篇文章在服务端和客户端得到两个结果。

**修复** 把解析挪到数据层，`findPostBySlug` 收到 `15.html` 这种参数，直接按主键查，别再多绕一次列表接口。

TypeScript

```
const numeric = slug.match(/^(\d+)(?:\.html)?$/);
const row = await db.query.PostsTable.findFirst({
  where: numeric
    ? and(eq(PostsTable.id, Number(numeric[1])), isNotNull(PostsTable.publicSnapshotJson))
    : and(eq(PostsTable.publicSlug, slug), isNotNull(PostsTable.publicSnapshotJson)),
});
```

**验证** 数字地址和旧 slug 都能直接命中，不再依赖第二次接口请求的结果。原则是能在数据层解析的参数，不要绕接口。

## 首页音乐播放器接不上第三方音源怎么办

**现象** 需求是打开首页就能听每日推荐，结果几种音源接连失败。

**原因与修复** 挨个试出来的。

**网易云直链** 在 Worker 里请求 `music.163.com/song/media/outer/url`，拿不到 302 的 location，直接 404，数据中心出口被限制了。换成 `api/song/enhance/player/url` 也一样。

**iTunes 试听** Apple 的 Search API 完全合法、有 30 秒试听、https 直链。但在 Cloudflare 共享出口上频繁 429，报错是 `Rate limit has been exceeded for: itunes-apple-com|general`。

**最终方案是列表加官方外链播放器** 列表继续用网易云的「推荐新音乐」接口，这个接口在 Worker 里是通的，播放交给官方 `outchain/player` 的 iframe。iframe 是 https，不受混合内容限制，用户点播放也算一次手势，能出声。

**兜底** 另外留了两层，iTunes 30 秒试听、Audius 热门曲目。真要自己传歌，走站内音乐库更省事，后台把 mp3 传到 R2，前台优先读库里的完整曲目。

**验证** 首页点播放能出声，控制台没有混合内容拦截。经验是第三方 API 先在 Worker 出口实测一次，沙箱能通不代表 Worker 能通。

## 移动端封面被压成一条竖线怎么办

**现象** 横版卡片在桌面上挺好看，到了手机上封面被压成一条竖线，就剩半个字母。

**原因** 封面容器高度等于卡片高度，宽度只有 32%，比例跟着内容变。

**修复** 分两层。桌面给封面固定 `aspect-ratio: 4/3` 再居中，手机干脆把卡片改成竖版，封面 `16:9` 在上、文字在下。

**验证** 图片本身用 `object-fit: cover` 兜底，永远不拉伸，来回拖动窗口宽度封面都不变形。

## 速查

| 问题 | 解法 |
| --- | --- |
| 换一次皮肤等于全站重写 | 抽出 CSS 变量层，组件只认 `--fuwari-*` 和一套语义变量 |
| 首字节 32 秒、白屏 30 秒 | 首屏会渲染的 `useSuspenseQuery` 全部在 loader 里 `prefetchQuery` |
| 中文 slug 编码成一长串 %E9 | 改 `/post/{id}.html`，同步 301、sitemap、RSS、canonical 四处 |
| SSR 200 但浏览器 404 | 参数在数据层按主键解析，不绕列表接口 |
| 网易云直链 404 | 数据中心出口被限制，列表接口加官方 `outchain` iframe |
| iTunes 试听频繁 429 | 共享出口限流，只能当兜底，不能当主音源 |
| 移动端封面压成竖线 | 桌面 `aspect-ratio: 4/3`，手机改竖版 `16:9` 加 `object-fit: cover` |

下次重构八成还会来。只要变量约定和 loader 预取这两件事守住，换皮就是换个 CSS 文件的事。

✿

感谢阅读，希望这篇记录对你有用。
