---
title: D1 和本地 SQLite 到底差在哪，哪些写法要先改
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/99.html
published_at: '2026-12-12'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: batch 即事务、UNIQUE 替代应用层校验、keyset 分页代替深分页、冷启动 20–80ms 的优化排序——边缘 SQLite 的正确写法全部来自线上评论系统。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:c631dc0080e5e07f2fdbb741cdbfd68b58abf83bed8d90951fe4979f9c173640
---

> **原文标题**：D1 和本地 SQLite 到底差在哪，哪些写法要先改
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/99.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·9 分钟

batch 即事务、UNIQUE 替代应用层校验、keyset 分页代替深分页、冷启动 20–80ms 的优化排序——边缘 SQLite 的正确写法全部来自线上评论系统。

[![D1 和本地 SQLite 到底差在哪，哪些写法要先改](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-099.webp)

约 2,700 字9 分钟

这篇解决的是 Cloudflare D1 在边缘环境里写 SQL 容易踩的坑，场景是评论、点赞、浏览量这类读多写少的业务，代码跑在 Workers 里，数据库放在 D1。读者能学到一套能直接照搬的写法，把本地 SQLite 的习惯改成边缘写法，处理原子写入、批量往返、分页、冷启动和迁移这些具体问题。

## D1 和本地 SQLite 到底差在哪，哪些写法要先改

**现象。** 把本地 SQLite 的 SQL 直接搬到 D1，`PRAGMA` 可能不生效，文件系统也摸不着，热点行更新还会排队。原来那套本地随便造的习惯会撞墙。

**原因。** D1 是托管在 Cloudflare 边缘的 SQLite，支持标准 SQL 子集和 SQLite 方言，迁移用 `wrangler d1` 管。但它不是本地 SQLite，`PRAGMA` 不能随便使，文件系统也摸不着。也不是高并发写库，单库单写点，写吞吐有硬上限，热点行更新得排队。还不是啥都齐的 PG，窗口函数支持有限，外键默认不强制（能开）。

**修复。** 正确的姿势就三条，读走索引、写走 batch、Schema 一次想清楚。在 D1 上先把这三条当默认规则，再谈微优化。

**验证。** 写查询前用 `EXPLAIN QUERY PLAN` 看有没有全表扫描，写路径尽量收进 batch，Schema 改动一次想清楚再上迁移。

## 建表时怎么把应用层校验交给 UNIQUE 和索引

**现象。** 评论系统这几张表，每处 UNIQUE 其实都在替一段应用层逻辑干活。重复提交、一人一赞、UV 级去重，都可以让 DB 拦。

**原因。** 应用层先查再写有竞态，边缘环境还多一次往返。把唯一性约束建在表上，逻辑更稳。

**修复。** 建表语句保持下面这样，所有迁移语句一律带 `IF NOT EXISTS`，保证 CI 里重复跑也不炸。我们部署流程会把 `wrangler d1 migrations apply` 执行好几遍，见[三端同步架构记](three-end-sync.html)。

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
  status INTEGER NOT NULL DEFAULT 1,   -- 0 待审核 / 1 通过
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_comments_slug ON comments(slug, status, created_at);

CREATE TABLE IF NOT EXISTS likes (
  visitor TEXT NOT NULL,
  comment_id INTEGER NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY (visitor, comment_id)      -- 一人一赞，重复提交由 DB 拦截
);

CREATE TABLE IF NOT EXISTS views (
  slug TEXT NOT NULL,
  visitor TEXT NOT NULL,
  n INTEGER NOT NULL DEFAULT 1,
  PRIMARY KEY (slug, visitor)            -- UV 级去重
);
```

**验证。** 重复执行迁移不报错，重复提交由 DB 拦截，一人一赞和 UV 去重不依赖应用层先查。

## 多条语句要原子性，D1 没有交互式事务怎么办

**现象。** 发一条评论，同时得把文章评论数 +1，这两步必须同生共死。D1 没有交互式事务（BEGIN…COMMIT 那种跨往返的），不能按本地 SQLite 的写法开事务。

**原因。** 多条语句要原子性，靠 `db.batch([...])`，要么全成功，要么全回滚。

**修复。** 用 batch 把评论插入和计数 UPSERT 包在一起。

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

> batch 的代价是所有语句共享一次往返，但总大小和语句数都有上限（超了返回 400）。经验值，单批控制在几十条、几百 KB 以内，超长内容先截断再入库。

**验证。** 看返回的 `last_row_id` 和 stats 计数是否一起变化，失败时两边都不落库。

## 循环里 await 单条语句把往返次数打爆怎么修

**现象。** 最常见的性能事故，就是在循环里 await 单条语句。每来一条都是一次边缘往返，十条评论就往返十回。

**原因。** 边缘环境下往返延迟是主要成本，N+1 查询会把延迟乘上去。

**修复。** 预编译好，一次 batch 搞定。

TypeScript

```
// 错误：N 次往返
for (const s of slugs) { await db.prepare('SELECT * FROM views WHERE slug = ?').bind(s).first(); }

// 正确：1 次往返
const rows = await db.batch(slugs.map((s) =>
  db.prepare('SELECT * FROM views WHERE slug = ?').bind(s)
)).then((r) => r.map((x) => x.results).flat());
```

**验证。** 同一批 slugs 的查询从 N 次往返变成 1 次往返，返回结果用 `r.map((x) => x.results).flat()` 摊平。

## 深分页 OFFSET 越翻越慢怎么改成 keyset

**现象。** 评论列表用 `ORDER BY created_at DESC LIMIT 20 OFFSET 4000` 能把页面拖死，越翻越慢。

**原因。** OFFSET 干的事就是扫过前 4000 行然后扔掉。数据越多，扔掉越多。

**修复。** 换成 keyset 分页，配合 `(slug, status, created_at)` 索引，索引直接给你定位到。

SQL

```
-- 深分页：越翻越慢
SELECT * FROM comments WHERE slug = ? AND status = 1
ORDER BY created_at DESC LIMIT 20 OFFSET 4000;

-- keyset：恒速，配合 (slug, status, created_at) 索引
SELECT * FROM comments WHERE slug = ? AND status = 1 AND created_at < ?
ORDER BY created_at DESC LIMIT 20;
```

时间统一存 ISO-8601 文本（`datetime('now')` 输出 UTC），字符串比较就等于时间比较，跨语言不用转。楼中楼查询一个道理，先取顶层 20 条，再按 `parent_id IN (...)` 一次捞回来，省得递归往返。

**验证。** 用 `EXPLAIN QUERY PLAN` 确认走 `idx_comments_slug`，翻到后面页也不随 OFFSET 增长变慢。

## 冷启动第一次查询 20–80ms 怎么压下去

**现象。** 实测，一个新库在新 PoP 第一次查询大概 `20–80ms`（SQLite 文件打开加索引预热），同一个 PoP 后面的查询就降到个位数 ms。跨国场景还得看就近 PoP 和库副本同步。

**原因。** 第一次查询要打开 SQLite 文件并预热索引，边缘 PoP 越远、副本同步越慢，冷启动越明显。

**修复。** 优化手段按收益从大到小排。

- 减少往返次数，batch 一次搞定，比啥微优化都管用
- Schema 保持精简，列越少、行越小，打开越快
- 读路径全走索引，用 `EXPLAIN QUERY PLAN` 验一下没有全表扫描
- 合并轮询，前端用 `/stats?slugs=a,b,c` 批量拉，别一页发十个请求

**验证。** 同一个 PoP 连续查询的延迟应该从 20–80ms 降到个位数 ms，前端请求数合并后明显下降。

## 迁移在 CI 里重复执行会炸吗，本地和生产怎么跑

**现象。** 部署流程会把 `wrangler d1 migrations apply` 执行好几遍，如果迁移语句不幂等，CI 里就会炸。

**原因。** D1 世界的 schema 版本控制靠迁移文件，按时间戳命名、只追加不删除。回滚代码的时候不回滚表结构，新旧代码必须能在同一张表上共存，能退也能进。

**修复。** 迁移语句带 `IF NOT EXISTS`，本地和生产分开跑。

Shell

```
# 本地：wrangler 会起一个本地 SQLite，数据不落远端
npx wrangler d1 migrations apply blog --local
npm run dev

# 生产：幂等，可重复执行
npx wrangler d1 migrations apply blog --remote

# 临时查询（不写文件）
npx wrangler d1 execute blog --remote --command "SELECT count(*) FROM comments"
```

**验证。** 本地 `--local` 起本地 SQLite，数据不落远端。生产 `--remote` 幂等，可重复执行。临时查询用 `--command`，不写文件。

## 评论数点赞数怎么算，聚合和物化该选哪个

**现象。** 每篇文章多少评论、多少赞这种仪表盘数字，如果查出来再搁内存里加，读路径就白算了。

**原因。** 边缘场景读多写少，能把计算下推到 SQL 就别放到上层。

**修复。** 用 SQL 聚合一次算完，索引覆盖下就算十万行也是毫秒级。

SQL

```
SELECT slug, COUNT(*) AS c FROM comments WHERE status = 1 GROUP BY slug;
```

更稳的做法是物化，写评论的时候顺手 UPSERT 一下 stats 表的计数字段，读路径直接零计算。空间换时间，在读多写少的边缘场景永远划算。我们的批量接口 `/api/blog/stats?slugs=a,b,c` 就是这么搞的，一次请求把首页全部文章的互动数据都拿回来。要是某个 key 的写入成了全站热点（比如全局计数器），下一步别硬扛，把它挪进 Durable Objects。拿 DO 的串行内存去累加，定时落库，D1 的写瓶颈就这么绕过去了。选型逻辑见 [Workers 全栈实践](cf-workers-fullstack.html)。

**验证。** 聚合查询在索引覆盖下保持毫秒级，stats 读路径零计算，批量接口一次拿回首页全部文章互动数据。

## D1 怎么做备份导出，慢查询怎么监控

**现象。** 个人项目也得有真备份，D1 的延迟和读写次数也需要心里有数。

**原因。** D1 支持快照导出，定时把数据落到 R2 里，个人项目这也算有真备份了。监控能看到读写次数和延迟曲线。

**修复。** 用 `wrangler d1 export` 导出，生产用 Workers Cron Trigger 每天触发一次导出，写入 R2 桶。

Shell

```
npx wrangler d1 export blog --remote --output=backup-$(date +%F).sql
# 生产方案：Workers Cron Trigger 每天触发一次导出，写入 R2 桶
```

监控这块，Cloudflare 后台能看到 D1 的读写次数和延迟曲线。我们还在 Worker 里加了层耗时打点，超过 200ms 的查询记一条警告日志，`wrangler tail` 实时能看见。

**验证。** 导出文件按日期落盘或进 R2，`wrangler tail` 能看到超过 200ms 的警告日志。

## 速查

渡劫博客的评论、点赞、浏览全靠 D1 扛着，到现在还没因为数据库半夜把我叫醒过。D1 的思路是拿 SQLite 的简单换边缘的延迟，下面这些约束把写法定好，练成肌肉记忆，边缘数据库就成不了瓶颈。

| 问题 | 解法 |
| --- | --- |
| D1 和本地 SQLite 约束不同 | 读走索引、写走 batch、Schema 一次想清楚，`PRAGMA` 别乱用 |
| 应用层校验有竞态 | 用 UNIQUE 和索引让 DB 拦重复提交、一人一赞、UV 去重 |
| 多条语句要原子性 | 用 `db.batch([...])` 包住，全成功或全回滚 |
| batch 超限 | 单批控制在几十条、几百 KB 以内，超长内容先截断再入库 |
| 循环里 await 单条语句 | 预编译后一次 batch，把 N 次往返压成 1 次 |
| 深分页越翻越慢 | 用 keyset 分页配合 `(slug, status, created_at)` 索引 |
| 时间比较要跨语言 | 统一存 ISO-8601 文本，`datetime('now')` 输出 UTC |
| 冷启动 20–80ms | 减少往返、精简 Schema、读路径全走索引、合并轮询 |
| 迁移在 CI 重复跑 | 迁移语句带 `IF NOT EXISTS`，本地 `--local`，生产 `--remote` |
| 仪表盘计数 | SQL 聚合下推，或用 stats 表物化，热点 key 挪 Durable Objects |
| 备份和监控 | `wrangler d1 export` 落 R2，Cron Trigger 每天导出，`wrangler tail` 看慢查询 |

✿

感谢阅读，希望这篇记录对你有用。
