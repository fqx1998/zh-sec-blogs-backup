---
title: D1 数据库在真实产品里怎么用：建表、迁移、查询优化
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/58.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' D1'
- ' SQLite'
- ' 数据库'
summary: D1 数据库实战，建表约束、migrations 迁移、batch 事务、批量读写、keyset 分页与冷启动优化，全部来自线上评论系统。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:11d5b1b6332d1b2e56821a642d23fc55bb9f1b00e9ac7f725122707b0de5d772
---

> **原文标题**：D1 数据库在真实产品里怎么用：建表、迁移、查询优化
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/58.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月3日·6 分钟

D1 数据库实战，建表约束、migrations 迁移、batch 事务、批量读写、keyset 分页与冷启动优化，全部来自线上评论系统。

[![D1 数据库在真实产品里怎么用：建表、迁移、查询优化](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-058.webp)

约 1,800 字6 分钟

渡劫博客的评论、点赞、浏览统计全跑在 Cloudflare D1 上。它是 SQLite 没错，可跟你在本地随便造的那种不是一回事。`PRAGMA` 不能随便使，文件系统摸不着，单库单写点，热点行更新要排队。边缘环境的这些约束，会逼着你把写 SQL 的习惯改掉。这篇把建表、迁移、查询优化这条线上的经验一次摆出来。

先把边界说清楚。D1 是托管在边缘的 SQLite，支持标准 SQL 子集和 SQLite 方言，迁移用 `wrangler d1` 管。它跟完整 Postgres 也有差距，窗口函数支持有限，外键默认不强制，虽然能开。搞清楚这些边界，才不会把本地那套 PG 习惯直接搬过来撞墙。

## 先把表的约束定死

评论系统这几张表，每处 UNIQUE 其实都在替一段应用层逻辑干活。一人一赞靠 `PRIMARY KEY (visitor, comment_id)` 让数据库直接拦重复提交，UV 级浏览去重靠 `PRIMARY KEY (slug, visitor)`，楼中楼靠 `parent_id` 自关联。

SQL

```
CREATE TABLE IF NOT EXISTS comments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  slug TEXT NOT NULL,
  parent_id INTEGER DEFAULT NULL,
  nickname TEXT NOT NULL,
  email TEXT DEFAULT NULL,
  content TEXT NOT NULL,
  visitor TEXT NOT NULL,
  status INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_comments_slug ON comments(slug, status, created_at);

CREATE TABLE IF NOT EXISTS likes (
  visitor TEXT NOT NULL,
  comment_id INTEGER NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY (visitor, comment_id)
);

CREATE TABLE IF NOT EXISTS views (
  slug TEXT NOT NULL,
  visitor TEXT NOT NULL,
  n INTEGER NOT NULL DEFAULT 1,
  PRIMARY KEY (slug, visitor)
);
```

所有迁移语句带 `IF NOT EXISTS`，CI 里重复跑也不炸。部署流程会把 migrations apply 执行好几遍，少了这个前缀，第二次就是一堆 already exists。

## 迁移怎么管

迁移文件按时间戳命名，只追加不删除，这就是 D1 世界的表结构版本控制。本地用 `--local`，wrangler 起一个本地 SQLite，数据不落远端。生产用 `--remote`，幂等可重复。临时查数用 `wrangler d1 execute`，不写文件。

Shell

```
npx wrangler d1 migrations apply blog --local
npm run dev

npx wrangler d1 migrations apply blog --remote

npx wrangler d1 execute blog --remote --command "SELECT count(*) FROM comments"
```

有个纪律得守。回滚代码的时候不回滚表结构，新旧代码必须能在同一张表上共存，能退也能进。字段宁可先加后删，别一上来把旧列 drop 掉。

## batch 就是你的事务

D1 没有交互式事务，`BEGIN` 加 `COMMIT` 那种跨往返的玩法用不了。多条语句要原子性，靠 `db.batch([...])`，要么全成，要么全回滚。发一条评论同时把文章评论数加一，这两步必须同生共死。

TypeScript

```
const [comment] = await db.batch([
  db.prepare(
    'INSERT INTO comments (slug, nickname, email, content, visitor) VALUES (?, ?, ?, ?, ?)'
  ).bind(slug, nickname, email, content, visitor),
  db.prepare(
    `INSERT INTO stats (slug, comments) VALUES (?, 1)
     ON CONFLICT(slug) DO UPDATE SET comments = comments + 1`
  ).bind(slug),
]);
return comment.results[0].last_row_id;
```

batch 的代价是所有语句共享一次往返，但总大小和语句数都有上限，超了直接返回 400。我的经验值，单批控制在几十条、几百 KB 以内，超长内容先截断再入库。

## 查询优化，把往返次数按下去

最常见的性能事故是在循环里 await 单条语句。十条评论就往返十回，每回都是一次边缘跳跃。预编译好，一次 batch 搞定。

TypeScript

```
// 错误：N 次往返
for (const s of slugs) { await db.prepare('SELECT * FROM views WHERE slug = ?').bind(s).first(); }

// 正确：1 次往返
const rows = await db.batch(slugs.map((s) =>
  db.prepare('SELECT * FROM views WHERE slug = ?').bind(s)
)).then((r) => r.map((x) => x.results).flat());
```

评论列表用 `OFFSET 4000` 能把页面拖死，它干的事就是扫过前四千行然后扔掉。换成 keyset 分页，索引直接定位。

SQL

```
-- 深分页，越翻越慢
SELECT * FROM comments WHERE slug = ? AND status = 1
ORDER BY created_at DESC LIMIT 20 OFFSET 4000;

-- keyset，恒速，配合 (slug, status, created_at) 索引
SELECT * FROM comments WHERE slug = ? AND status = 1 AND created_at < ?
ORDER BY created_at DESC LIMIT 20;
```

索引这块我吃过亏。`idx_comments_slug` 是 `(slug, status, created_at)` 的复合索引，顺序不能乱。把 status 放前面，按 slug 过滤再加时间排序就用不上索引前缀。建完索引用 `EXPLAIN QUERY PLAN` 看一眼输出里是 SEARCH 还是 SCAN，这比猜靠谱。

时间统一存 ISO-8601 文本，`datetime('now')` 输出 UTC，字符串比较就等于时间比较，跨语言不用转。楼中楼一个道理，先取顶层 20 条，再按 `parent_id IN (...)` 一次捞回来，省得递归往返。

## 冷启动和计数，哪些数字是真的

实测一个新库在新 PoP 第一次查询大概 20 到 80 毫秒，SQLite 文件打开加索引预热。同一个 PoP 后面的查询降到个位数。优化手段按收益从大到小排，减少往返次数最管用，Schema 保持精简，列越少行越小打开越快，读路径全走索引，前端把十个轮询合成一个 `/stats?slugs=a,b,c`。这几条做完，冷启动就只剩第一次开库的固定成本。

每篇文章多少评论多少赞这种仪表盘数字，别查出来再在内存里加，用 SQL 聚合一次算完。更稳的做法是物化，写评论时顺手 UPSERT 一下 stats 表，读路径零计算。我们的批量接口 `/api/blog/stats?slugs=a,b,c` 就是这么干的，一次请求把首页全部互动数据拿回来。

SQL

```
SELECT slug, COUNT(*) AS c FROM comments WHERE status = 1 GROUP BY slug;
```

## 真实产品里踩过的

两个坑。一个是热点写。某个 key 的写入成了全站热点，比如全局计数器，别硬扛，挪进 Durable Objects，用它的串行内存累加，定时落库，D1 的写瓶颈就这么绕过去。另一个是备份。D1 支持快照导出，定时把数据落到 R2 里，个人项目也算有真备份了。

Shell

```
npx wrangler d1 export blog --remote --output=backup-$(date +%F).sql
```

还有个迁移上的细节。生产环境的 migrations apply 是幂等的，本地 `--local` 的数据不落远端，两边库是分开的。我习惯先在 local 跑一遍确认 SQL 没写错，再往 remote 推。线上 `wrangler d1 execute` 临时查数很快，但别拿它改数据，改数据必须走迁移文件，留痕才能回滚。

Cloudflare 后台能看到读写次数和延迟曲线。我们还在 Worker 里加了耗时打点，超过 200ms 的查询记一条警告日志，`wrangler tail` 实时能看见。数据量级心里有数，流量真来的时候头一个晚上才睡得着。

D1 的思路，拿 SQLite 的简单换边缘的延迟。batch 顶交互事务，UNIQUE 顶应用层校验，keyset 顶深分页，聚合下推顶内存计算。这几条练成肌肉记忆，边缘数据库就成不了瓶颈。渡劫code 的互动数据也压在这几张表上，到现在还没因为数据库半夜把我叫醒过。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# D1](/tag/D1)[# SQLite](/tag/SQLite)[# 数据库](/tag/%25E6%2595%25B0%25E6%258D%25AE%25E5%25BA%2593)
