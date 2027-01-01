---
title: 评论表只有五列时，垃圾评论为什么防不住
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/113.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 评论系统数据模型三版演化复盘，从自用裸表到反垃圾状态字段，再到开源多租户改造，最后收敛成 approved、pending、hidden 三级状态机与四条合法流转边。约束下沉数据库，语义上浮应用层。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:81920d4caa310cb730fc9e7ae13355ba3b9ba1234b4eeb549fdc6e0e15c80290
---

> **原文标题**：评论表只有五列时，垃圾评论为什么防不住
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/113.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[Cloudflare](/category/Cloudflare)

![](./images/01.webp)

渡劫·2026年12月12日·9 分钟

评论系统数据模型三版演化复盘，从自用裸表到反垃圾状态字段，再到开源多租户改造，最后收敛成 approved、pending、hidden 三级状态机与四条合法流转边。约束下沉数据库，语义上浮应用层。

[![评论表只有五列时，垃圾评论为什么防不住](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-113.webp)

约 2,700 字9 分钟

这篇讲评论系统从自用走向开源时，数据模型和审核状态机怎么一步步改到稳定。你如果正遇到裸表没有审核、垃圾评论涌入、多站数据混表、状态流转越改越乱、迁移脚本二次部署出问题，这篇可以按问题对照。下面用一套跑在 Cloudflare D1（SQLite）上的评论系统做例子，讲清每次改动的原因、修法和验证方式。

## 评论表只有五列时，垃圾评论为什么防不住

**现象** 第一版的目标特别朴素，博客能收评论，完事。表结构就五列。

SQL

```
CREATE TABLE comments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  post_slug TEXT NOT NULL,
  nickname TEXT NOT NULL,
  content TEXT NOT NULL,
  created_at INTEGER NOT NULL
);
```

提交即入库，查询即全量返回，压根没有审核这概念，反正博客没人看，垃圾评论的成本约等于零。这版本活了大概两周，直到某个周三早上，我在新评论通知邮件里连着收到六条俄文博彩链接。自用优先的裸表，问题暴露得比我想的快多了。

**原因** 这裸表最大的毛病是它把评论内容和展示逻辑耦一块儿了，缺 status 只是小问题。查询侧全量返回，意味着以后任何审核、过滤、分页需求都得改同一处 SQL。

**修复** 方向是给评论加审核态，并把哪些状态对前台可见收敛成查询层的一个常量条件。具体落地在 v2。

**验证** 检查前台查询是否还全量返回，审核、过滤、分页是否还挤在同一处 SQL。如果还是，说明耦合没拆开。

## 反垃圾需要审核态时，先审后发怎么落地

**现象** v1 之后，没有审核态的评论系统，等于把内容主权拱手让人。垃圾评论会直接入库，也会直接出现在前台。

**原因** 评论提交和展示之间没有审核环节，内容一旦入库就默认公开。

**修复** v2 加了三样东西。

- status 字段，最早就两档，pending 和 approved，新评论一律 pending，我在 admin 后台点通过。
- admin 后台，挂在 Worker 后面的一个简单页面，Basic Auth 保护，列表加通过、驳回按钮。
- Turnstile 校验，后端验证通过、风险又低的评论直接 approved，失败的进 pending 人工兜底。

这出现了第一个设计争议，为啥不「先发后审」，把 pending 的也展示出来。答案是博客场景下，先发后审的代价是垃圾内容公开露过脸，先审后发的代价只是正常评论晚几小时可见。对日评论量个位数的站，后者代价小得多，想都不想就选了先审后发。

**验证** 新评论一律进 pending，admin 后台能点通过。Turnstile 后端验证通过且风险低的评论直接 approved，失败的进 pending 人工兜底。

## 开源后多个站点评论混在一张表里怎么办

**现象** 决定开源这套系统的时候，v2 的模型立马不够用了。别的站接进来，评论数据全混一张表里。查询带个 WHERE post_slug 还能凑合，站点 A 的后台看到站点 B 的评论，只是早晚的事。

**原因** v2 没有租户隔离，comments 表只按 post_slug 区分文章，没有站点边界。

**修复** v3 的核心改造就是租户隔离。

SQL

```
CREATE TABLE sites (
  id TEXT PRIMARY KEY,
  origin TEXT NOT NULL UNIQUE,
  api_key_hash TEXT NOT NULL,
  created_at INTEGER NOT NULL
);

CREATE TABLE comments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  site_id TEXT NOT NULL REFERENCES sites(id),
  post_slug TEXT NOT NULL,
  nickname TEXT NOT NULL,
  content TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK (status IN ('pending','approved','hidden')),
  ip_hash TEXT,
  created_at INTEGER NOT NULL DEFAULT (unixepoch()),
  reviewed_at INTEGER
);
```

两个关键决策。api_key 只存 hash，数据库泄露不等于调用凭证泄露。status 用 CHECK 约束，把状态机约束下沉到数据库层，应用层的 bug 写不进非法状态。后面这个在开源项目里尤其重要，你管不了别人怎么写应用代码，但数据库 schema 是大家共享的底线。

迁移本身分三步走，先建 sites 表、插入本站记录，再给 comments 加 site_id 列（默认填本站 id），最后建索引。三步全包进一个事务，D1 的 batch 接口正好支持。

**验证** 整个迁移在生产数据上跑完花了不到两秒，评论功能完全没感觉。这也是选 D1 的隐性好处，单库事务在边缘场景下是靠得住的。

## approved、pending、hidden 的流转怎么定才不混乱

**现象** 评论有了审核、下架、恢复这些动作后，状态如果随便流转，后台按钮和应用代码很容易写出互相矛盾的数据。

**原因** 状态机没有收口，合法流转和非法流转没有明确边界。

**修复** 最后稳定下来的状态机是三个状态、四条边。pending 经 approve 到 approved，pending 经 reject 到 hidden，hidden 经 restore 到 pending，approved 经 hide 到 hidden，四个动作全由 admin 后台触发。四条边覆盖了所有合法流转，其余组合一律拒绝。

为啥没有 approved 到 pending 这条边。因为「已公开的内容退回待审」在语义上是把公开内容变没了、再让人重新等，不如走 hide（先下架）再 restore（重新送审），路径长一格，但每一步的语义都干净。我的经验法则是边越少越好维护，每加一条边，先问自己这条边服务的真实场景是啥，答不上来就别加。

查询侧也一样被状态机塑造。

SQL

```
-- 前台只认 approved
SELECT id, nickname, content, created_at FROM comments
WHERE site_id = ? AND post_slug = ? AND status = 'approved'
ORDER BY created_at DESC LIMIT ? OFFSET ?;

-- 后台按状态过滤，pending 优先处理
SELECT * FROM comments
WHERE site_id = ? AND status = ? ORDER BY created_at DESC;
```

**验证** 索引跟着查询走，一条复合索引搞定俩场景。

SQL

```
CREATE INDEX idx_comments_lookup
  ON comments(site_id, post_slug, status, created_at DESC);
```

列顺序有讲究。等值查询的列（site_id、post_slug、status）在前，排序的列（created_at）在后，而且跟 ORDER BY 方向一致。D1 能用 EXPLAIN QUERY PLAN 验证，我们第一次建索引把 created_at 放到了 status 前面，排序走了文件排序，数据量上千之后延迟涨得肉眼可见。

## 想用 deleted_at 做软删除时，该不该加这一列

**现象** 曾考虑加 deleted_at 做软删除，看起来能保留数据，也能支持恢复。

**原因** hidden 状态已经覆盖了「下架」这语义，再加一列纯属状态重叠。

**修复** 不加 deleted_at，下架动作继续走 hidden。删代码比重构状态机便宜。

**验证** 检查状态机里是否已经有下架语义，admin 后台的下架按钮是否能明确对到 hidden。如果能对上，就不需要再引入 deleted_at。

## Turnstile 故障后 pending 队列暴涨怎么办

**现象** Turnstile 故障 fail-open 那阵，pending 队列半小时涌进来 200 多条，admin 列表翻页直接卡死。

**原因** 失败请求都进了 pending，后台列表查询没有强制走索引加分页，数据一多就顶不住。

**修复** 后台查询强制走索引加分页，每页上限 50 条。

**验证** 重点看 pending 数量很大时，后台列表还能不能按页返回，每页不超过 50 条。

## 本地 sqlite3 不认 unixepoch() 怎么办

**现象** D1 的 SQLite 版本支持 DEFAULT (unixepoch())，但本地老版本 sqlite3 命令行不认，开发脚本报错。

**原因** 本地开发环境和 D1 的 SQLite 版本能力不一致。

**修复** 开发环境统一用 Wrangler 本地模式，别用系统 sqlite。

**验证** 在 Wrangler 本地模式里跑开发脚本，确认建表和默认时间戳不再被本地 sqlite3 版本卡住。

## ip_hash 误伤同一出口用户怎么办

**现象** 为风控存了 IP 哈希，但灰度期间发现有些出口网段哈希撞库，把同一网络出口的好几个人给误伤了。

**原因** 单靠 ip_hash 做拦截依据，会把同一出口网络下的正常用户一起打中。

**修复** 后来风控降级成辅助信号，不再单独拿来当拦截依据。

**验证** 灰度期间重点看同一出口网络下多个用户的命中情况，确认 ip_hash 只参与辅助判断，不单独触发拦截。

## 迁移脚本二次部署出错怎么办

**现象** v2 到 v3 的迁移最早没写 IF NOT EXISTS，二次部署直接炸。

**原因** 迁移脚本不是幂等的，重复执行会重复建表或重复加列。

**修复** 现在所有迁移脚本都按「可重复执行」的标准来写，建表、加列、建索引都考虑重复执行。

**验证** 对同一套迁移脚本做二次部署，确认不会因为重复执行而失败。

三版演化下来，就一条，约束下沉，语义上浮。数据库用 CHECK 和外键守住底线，应用层只描述业务语义，谁在什么场景下看到什么状态。三级状态机看着比一个 deleted 标记复杂，但它让公开、待审、下架这三个业务概念各有各的名分，admin 后台每个按钮也都能对上一个明确的动作。更完整的落地细节在[评论系统从零到一](blog-comment-system.html)和[Turnstile 反垃圾实战](turnstile-spam-defense.html)两篇里。

**速查**

| 问题 | 解法 |
| --- | --- |
| 裸表无审核，垃圾评论直接入库 | 加 status，前台查询收敛到 approved 常量条件 |
| 先发后审还是先审后发 | 博客日评论量个位数，选先审后发 |
| 多站数据混表 | 建 sites，comments 加 site_id 外键 |
| 调用凭证泄露风险 | api_key 只存 hash |
| 应用层写入非法状态 | status 加 CHECK 约束 |
| 状态流转混乱 | 三状态四边，其余组合拒绝 |
| 查询慢 | 复合索引按等值列在前、排序列在后，EXPLAIN QUERY PLAN 验证 |
| 软删除状态重叠 | 不加 deleted_at，用 hidden |
| pending 洪水卡死后台 | 查询强制走索引加分页，每页上限 50 |
| 本地 sqlite3 不认 unixepoch() | 开发环境统一 Wrangler 本地模式 |
| ip_hash 误伤 | 风控降级为辅助信号，不单独拦截 |
| 迁移重复执行失败 | 脚本加 IF NOT EXISTS，按可重复执行写 |

✿

感谢阅读，希望这篇记录对你有用。
