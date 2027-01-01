---
title: 朋友圈数据模型怎么拆，为什么单独建五张表
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/120.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 把「说说」改成朋友圈那套的经过，友链新文章自动抓进来，顺带唠唠抓取、去重、通知和半路踩的 SSR 空壳坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:151407dcd449f525754e3d4ba8abc4b6380e42c9c496fd42cc4c290325d2215c
---

> **原文标题**：朋友圈数据模型怎么拆，为什么单独建五张表
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/120.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[架构](/category/%25E6%259E%25B6%25E6%259E%2584)

![](./images/01.webp)

渡劫·2026年12月12日·5 分钟

把「说说」改成朋友圈那套的经过，友链新文章自动抓进来，顺带唠唠抓取、去重、通知和半路踩的 SSR 空壳坑。

[![朋友圈数据模型怎么拆，为什么单独建五张表](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-120.webp)

约 1,500 字5 分钟

这篇解决的是把「说说」改造成朋友圈后，友链文章自动抓取、动态展示和通知这套系统怎么稳定跑起来的问题。场景是注册用户能发动态，友链里别的博客一发新文章就自动抓进来，作者记成对方站长，还能关注、评论、点赞、收通知。读者能学到在 Worker 和 Queue 里做抓取调度、用 source_key 去重、把 loader 预取 key 和组件 query key 对齐、以及补索引让查询稳下来的做法。

## 朋友圈数据模型怎么拆，为什么单独建五张表

**现象**。朋友圈如果直接复用文章的 posts 表，动态和长文会挤在一块儿。**原因**。两种内容挤一块儿容易把查询计划搞乱。**修复**。朋友圈没蹭文章的 posts 表，单独建了五张，省得动态和长文挤一块儿把查询计划搞乱。

- friend_links 存友链站点，补了 feed_url、owner_name、last_fetched_at、fetch_error。
- circle_posts 存动态本体，分「用户发的」和「抓来的」，带 source_key 去重。
- circle_comments / circle_likes 存评论和点赞。
- user_follows 存关注关系。
- circle_notifications 存评论、点赞、关注三类通知。

抓来的动态也得能评论能点赞，所以 circle_posts 里 friend_link_id 和 user_id 至少有一个不为空。**验证**。查询统一按 published_at 倒着排，首页和关注流共用一套游标，省得写两遍。

## 抓取任务塞进 Cron 就超时怎么办

**现象**。友链一多，一次 Cron 里几十个 fetch 串着跑，Worker 很快就超时。**原因**。最容易写坏的地方，就是把网络请求直接怼进 Cron。**修复**。Cron 每 6 小时只往 Queue 里丢一条 CIRCLE_FETCH，真正抓的活在 Queue 消费者里干。

TypeScript

```
// cron: 每 6 小时只入队，不做网络请求
await env.QUEUE.send({ type: "CIRCLE_FETCH" });

// queue consumer: 3 并发，按「最久没抓」轮转
const sites = await listSitesByOldestFetch(env, 3);
await Promise.allSettled(sites.map((s) => syncOneSiteById(env, s.id)));
```

每个站点单独记 last_fetched_at 和 fetch_error，哪个站挂了也不拖垮整轮；下一轮它因为「最久没抓」被先抓。首轮每站只取 5 条，不然老文章一次性灌进来，时间线直接被刷屏。**验证**。看每个站点的 last_fetched_at 和 fetch_error 是否各自更新，某个站失败后下一轮是否因为最久没抓被优先取到。

## 同一篇文章反复入库和聚合站日报刷屏怎么防

**现象**。抓取最怕俩事，同一篇文章反复入库，还有聚合站的「今日日报」把时间线淹了。**原因**。前者缺唯一约束，后者是聚合路径被当成独立文章抓了。**修复**。头一个用 source_key 做唯一约束，后一个直接按路径过滤。

- source_key = 站点 id + 原文链接（或 guid），入库用 INSERT OR IGNORE。
- 过滤 /daily、/read、/digest 这类聚合路径，它们不算独立文章。
- 标题、摘要截断长度，正文只存摘要不存全文，版权和体积都省心。
- 作者名优先取 friend_links.owner_name，没有才退回站点名。

**验证**。这套规则一上，时间线里那种「某某的十年之约日报第 N 期」基本就没了，剩下的都是正经单篇。

## SSR 空壳只吐 loading 骨架，预取 key 对不上怎么办

**现象**。朋友圈第一版上线那会儿，HTML 里就一个 loading 骨架，数据得等客户端再请求一趟。**原因**。一开始以为是抓取慢，查下来不是，是 loader 预取的 query key 少了个 scope 字段，跟组件里的 queryOptions 对不上，缓存一直 miss。**修复**。把 loader 的 key 改成跟组件一模一样。

TypeScript

```
// loader 里少了 scope，组件里是 scope: "all"，两个 key 不相等
await queryClient.prefetchQuery(circleListOptions({ scope }));

// 组件
useSuspenseQuery(circleListOptions({ scope }));
```

把 loader 的 key 改成跟组件一模一样，SSR 当场吐出 4 条动态。HTML 从 37KB 涨到 48KB，可用户少跑一趟，首屏反而更快。**验证**。SSR 当场吐出 4 条动态，HTML 从 37KB 涨到 48KB，用户少跑一趟，首屏反而更快。这个坑记下来，以后加 scope 之类的字段，loader 和组件得对着抄。

## 通知、关注流和索引怎么设计才不卡

**现象**。朋友圈数据量一上来就明显卡。**原因**。查询缺索引，关注流如果拿到应用层再筛也会慢。**修复**。通知走独立表，评论、点赞、关注各写一条，读接口支持一键已读。关注流就是 scope=following，SQL 里 JOIN user_follows，别拿到应用层再筛。最后补三处索引，`circle_posts(friend_link_id, published_at)`、`circle_posts(user_id, published_at)`、`circle_likes(post_id)`。**验证**。补之前朋友圈数据量一上来就明显卡，补完就稳了。

朋友圈不是给「说说」改个名就完事，抓取、去重、通知、索引少哪一环都会变成噪音。把本文的问题和解法浓缩成一张表。

| 问题 | 解法 |
| --- | --- |
| 动态和长文挤在 posts 表，查询计划乱 | 单独建 friend_links、circle_posts、circle_comments / circle_likes、user_follows、circle_notifications 五张表，circle_posts 里 friend_link_id 和 user_id 至少一个不为空，统一按 published_at 倒排并共用游标 |
| Cron 里直接抓取导致 Worker 超时 | Cron 每 6 小时只入队 CIRCLE_FETCH，Queue 消费者 3 并发按最久没抓轮转，每站单独记 last_fetched_at 和 fetch_error，首轮每站取 5 条 |
| 同一篇文章反复入库、聚合站日报刷屏 | source_key 用站点 id + 原文链接（或 guid），INSERT OR IGNORE，过滤 /daily、/read、/digest，截断标题摘要，作者名优先 owner_name |
| SSR 只吐 loading 骨架 | loader 预取 key 和组件 queryOptions 对齐，scope 字段抄一致，改完 SSR 吐出 4 条动态，HTML 37KB 涨到 48KB |
| 数据量上来查询卡 | 通知走独立表，关注流 scope=following 用 SQL JOIN user_follows，补 circle_posts(friend_link_id, published_at)、circle_posts(user_id, published_at)、circle_likes(post_id) 三处索引 |

✿

感谢阅读，希望这篇记录对你有用。
