---
title: 迁移文件和命令怎么组织，才能让本地和线上不打架
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/125.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: D1 数据库迁移实录。迁移文件、journal 和 statement-breakpoint 怎么组织，加列回填再删列的三步走，Tiptap JSON 正文回填纯文本，FTS5 虚拟表和触发器，以及只追加不回滚、改了配置没生效、深分页烧额度这些真踩过的坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:42677d1d7106da2b6061e36adb3d664f9b691943ac0c4042da4a5a35c1e0ba1c
---

> **原文标题**：迁移文件和命令怎么组织，才能让本地和线上不打架
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/125.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·9 分钟

D1 数据库迁移实录。迁移文件、journal 和 statement-breakpoint 怎么组织，加列回填再删列的三步走，Tiptap JSON 正文回填纯文本，FTS5 虚拟表和触发器，以及只追加不回滚、改了配置没生效、深分页烧额度这些真踩过的坑。

[![迁移文件和命令怎么组织，才能让本地和线上不打架](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-125.webp)

约 2,700 字9 分钟

在 Cloudflare D1 上做数据库迁移，麻烦不在于写 SQL，而在于每一条推出去的语句都没有撤回按钮。本地改坏了删库重来，边缘上一条 SQL 发出去，各个 PoP 的库跟着就变。这篇把渡劫博客迁移目录里卡过人的几处问题拎出来，讲清楚现象、原因、修法和验证方式，读者遇到迁移顺序、回填、索引和 D1 限制相关的问题时，可以直接对照处理。

## 迁移文件和命令怎么组织，才能让本地和线上不打架

**现象** 迁移目录里是一串按序号排的 SQL，从 `0000_breezy_pretty_boy.sql` 到 `0032_friend_link_contact_email.sql`。名字后半截是迁移工具随机起的，别去改它，序号才是顺序。文件里会出现这种分隔标记。

SQL

```
--> statement-breakpoint
```

它是 drizzle-kit 切分语句用的，一条迁移里放多句时要靠它分开。Schema 定义在 `src/lib/db/schema` 下，导出配置长这样。

TypeScript

```
export default defineConfig({
  out: "./migrations",
  schema: "./src/lib/db/schema/index.ts",
  dialect: "sqlite",
  driver: "d1-http",
  dbCredentials: {
    accountId: process.env.CLOUDFLARE_ACCOUNT_ID!,
    databaseId: process.env.CLOUDFLARE_DATABASE_ID!,
    token: process.env.CLOUDFLARE_D1_TOKEN!,
  },
});
```

**原因** `migrations/meta/_journal.json` 记着每一条的 `idx`、`tag` 和 `breakpoints`，工具靠它判断哪些已经应用过。本地和线上跑的是两套命令，本地用一个固定 UUID 指到 `.wrangler/state` 里的 SQLite，线上走真实数据库 ID。命令混用或者顺序反了，本地和远端就会对不上。

**修复** 本地和线上分开跑下面三条命令。

Shell

```
npm run db:generate                      # 从 schema 差异生成迁移文件
npm run db:migrate:local                 # 本地库应用迁移
npm run db:migrate                       # 线上库应用迁移
```

部署脚本把迁移放在前面，`cf d1 migrations apply "$D1_DATABASE_ID" && cf deploy --prebuilt`。顺序不能反，先发代码后改表，中间那几分钟新代码会去读还不存在的列。

**验证** 推线上之前先跑 `npm run db:migrate:local`，确认 `migrations/meta/_journal.json` 里的 `idx` 和 `tag` 跟本地实际应用过的迁移对得上，再执行线上迁移和部署。

## 加列、回填、再删列怎么排顺序，才不会把线上锁死

**现象** 0011 这条改的是文章表。它没直接把旧列删掉，而是走了三步。

SQL

```
ALTER TABLE `posts` ADD `public_snapshot_json` text;
ALTER TABLE `posts` ADD `public_slug` text;
CREATE UNIQUE INDEX `posts_public_slug_unique` ON `posts` (`public_slug`);

UPDATE `posts`
SET
  `public_slug` = `slug`,
  `public_snapshot_json` = json_object(
    'title', `title`,
    'summary', `summary`,
    'slug', `slug`,
    'contentJson', json(COALESCE(`public_content_json`, `content_json`, 'null')),
    'tagIds', json(COALESCE((
      SELECT json_group_array(`tag_id`) FROM `post_tags` WHERE `post_id` = `posts`.`id`
    ), '[]')),
    'publishedAt', strftime('%Y-%m-%dT%H:%M:%S.000Z', COALESCE(`published_at`, `created_at`), 'unixepoch')
  )
WHERE `status` = 'published';

ALTER TABLE `posts` DROP COLUMN `public_content_json`;
ALTER TABLE `posts` DROP COLUMN `read_time_in_minutes`;
```

**原因** 先加列时新列全是空值，旧代码读原来的列，一点事没有。再回填，把已发布文章的标题、摘要、正文、标签打包成一个 JSON 快照，顺手把 tag 用子查询聚成数组。最后才删旧列。如果顺序反过来，旧代码会在中间那段时间读到不存在的列。

**修复** 按加列、回填、删列三步拆开写迁移。`public_slug` 的唯一索引建在回填之前还是之后也有讲究，先建的话回填里一旦有重复值，整条迁移就停在那儿，这反而是好事，能把脏数据当场揪出来。

**验证** 本地先跑一遍，确认回填影响的行数和 `WHERE status = 'published'` 对得上，再推线上。删列那一步要等确认没有任何在跑的版本还在读旧列。

## JSON 正文怎么拆成纯文本，才能让搜索用上

**现象** 0013 这条更折腾。评论正文存的是 Tiptap 的 JSON 文档，搜索要的是纯文本，于是用 SQL 把节点树走了一遍。

SQL

```
UPDATE `comments`
SET `content` = trim(COALESCE((
  SELECT group_concat(para_text, CHAR(10))
  FROM (
    SELECT
      CAST(para.key AS INTEGER) AS para_ord,
      (
        SELECT group_concat(piece, '')
        FROM (
          SELECT
            CAST(inline.key AS INTEGER) AS inline_ord,
            CASE json_extract(inline.value, '$.type')
              WHEN 'hardBreak' THEN CHAR(10)
              WHEN 'image' THEN (
```

**原因** 外层 `json_each` 遍历段落，内层再遍历段落里的 inline 节点。`text` 节点取 `$.text`，带 link mark 的把 `href` 拼在后面，`hardBreak` 换成换行。最后 `WHERE` 里用 `json_valid` 和 `json_extract(content, '$.type') = 'doc'` 限定只处理 Tiptap 文档，免得把以前存的纯文本评论也卷进去。

**修复** 写这种回填语句，先在本地库上跑一遍，拿 `SELECT count(*)` 对比前后的行数，再上线。SQL 里的 `json_each` 顺序靠 `CAST(key AS INTEGER)` 保证，这个细节漏了，段落顺序就乱了。

**验证** 本地跑完后检查两点，回填前后行数是否一致，抽几条评论确认段落顺序和换行没乱。两项都对再推线上。

## FTS 索引和触发器漏了，搜索会怎么坏

**现象** 0019 建了全文搜索。核心是这张虚拟表和三个触发器。

SQL

```
CREATE VIRTUAL TABLE `search_documents_fts` USING fts5(
	tokens,
	content='search_documents',
	content_rowid='post_id',
	tokenize='unicode61'
);
--> statement-breakpoint
CREATE TRIGGER `search_documents_ai` AFTER INSERT ON `search_documents` BEGIN
	INSERT INTO search_documents_fts(rowid, tokens) VALUES (NEW.post_id, NEW.tokens);
END;
--> statement-breakpoint
CREATE TRIGGER `search_documents_ad` AFTER DELETE ON `search_documents` BEGIN
	INSERT INTO search_documents_fts(search_documents_fts, rowid, tokens) VALUES('delete', OLD.post_id, OLD.tokens);
END;
```

**原因** `unicode61` 分词器对中文按字切，搜索够用。三个触发器分别管插入、删除、更新，少了哪个，那类操作的索引就跟正文对不上。更新那条用的是先删后插，写法跟删除触发器一样。

**修复** 建虚拟表时把插入、删除、更新三个触发器都补齐，更新触发器照删除触发器的写法写，先删旧行再插新行。索引这块还有个省事的做法。0024 给朋友圈动态建的是带条件的唯一索引。

SQL

```
CREATE UNIQUE INDEX `circle_posts_source_idx` ON `circle_posts` (`source_key`) WHERE `source_key` IS NOT NULL;
```

友链抓来的文章才有 `source_key`，本站动态没有。用部分索引，空值不参与唯一约束，省得给每条本站动态塞个占位值。0031 那张统计表则全用 `IF NOT EXISTS` 和 `INSERT OR IGNORE`，CI 里把迁移重复跑几遍也不炸。

**验证** 在本地对 `search_documents` 做一次插入、更新、删除，确认 `search_documents_fts` 里的行跟着变。CI 里重复跑迁移，确认 0031 那批语句不报错。

## 已经应用过的迁移写错了，能不能改旧文件

**现象** 迁移文件只追加，不删不改。已经应用过的那条哪怕写错了，也得再写一条新的去修。

**原因** 改旧文件看着干净，线上 journal 记的却是旧内容的执行结果，本地和远端从此对不上。回滚代码的时候也不回滚表结构。所以加列要能空着，删列要等到确认没有任何在跑的版本读它。

**修复** 接受新旧代码必须能在同一张表上共存一阵子这个约束，把每次结构变更都拆成两三次迁移。写错了就追加一条新迁移去修，不要动已经应用过的那条。

**验证** 检查本地和线上 journal 里的 `idx` 和 `tag` 是否对得上，再确认新旧两个版本的代码都能在同一张表上正常跑。

## 批量替换旧域名时，哪些字段绝对不能跟着改

**现象** 换域名那次我用 `replace()` 一列列改旧链接，友链 logo 那列就是这么清的。

SQL

```
UPDATE friend_links SET logo_url =
  replace(logo_url, 'media.520691.xyz', 'media.dujie.cc')
WHERE logo_url LIKE '%520691%';
```

**原因** `slug` 和 `public_slug` 这种 URL 标识绝对不能跟着替换，改了已发布文章的永久链接，SEO 就白做了。资源 URL、配置、正文能改，标识和验证码这类临时数据不能碰。

**修复** 只对资源 URL 类字段逐列写 `UPDATE`，每列都带 `WHERE ... LIKE` 限定范围，不要图省事全表替换。

**验证** 替换后抽查已发布文章的 `slug` 和 `public_slug` 是否原样，再确认 `logo_url` 里的旧域名已经清掉。

## D1 本身的限制怎么反过来影响表结构

**现象** D1 没有交互式事务，多语句要原子性就用 `batch()`，单批控制在几十条、几百 KB 以内。深分页 `OFFSET 4000` 会把前面的行全扫一遍再扔掉。

**原因** 这些限制跟迁移无关，但表结构一旦定错，后面天天还债。新库在陌生 PoP 第一次查询实测 20 到 80 毫秒，之后降到个位数，慢查询超过 200 毫秒我会在 `wrangler tail` 里看到警告。

**修复** 多语句原子性用 `batch()`，单批控制在几十条、几百 KB 以内。深分页换成 `created_at < ?` 的 keyset 写法，配合 `(slug, status, created_at)` 索引才是恒速。

**验证** 在 `wrangler tail` 里盯慢查询警告，超过 200 毫秒就回头检查索引和查询写法。新 PoP 首次查询 20 到 80 毫秒属于正常，之后应降到个位数。

边缘数据库的迁移没什么花活，就是把每一步都当成不可撤销来做。加列、回填、建索引、删列，中间留够退路，本地先跑一遍再推线上。渡劫博客的评论、点赞、浏览全靠这套库扛着，到现在还没因为迁移半夜把我叫醒过。想看这套库撑起来的产品，cone.dujie.cc 打开就能用同一套边缘后端写代码。

| 问题 | 解法 |
| --- | --- |
| 迁移文件和命令对不上 | 序号决定顺序，`_journal.json` 记应用状态，本地先跑 `db:migrate:local`，线上再跑 `db:migrate`，部署先迁移后发代码 |
| 加列回填删列顺序错 | 先加列让旧代码可读，再回填，最后删列，唯一索引可提前建用来揪重复 |
| JSON 正文拆不出纯文本 | 外层 `json_each` 遍历段落，内层遍历 inline，用 `WHERE json_valid` 限定 Tiptap 文档，本地用 `SELECT count(*)` 对比行数 |
| FTS 索引跟正文对不上 | 插入、删除、更新三个触发器缺一不可，更新用先删后插，部分索引让空值不参与唯一约束 |
| 旧迁移写错了 | 只追加不修改，回滚代码不回滚表结构，结构变更拆成两三次迁移 |
| 批量替换域名改坏链接 | 只改资源 URL，`slug` 和 `public_slug` 不能动，标识和验证码不碰 |
| D1 限制拖慢查询 | 用 `batch()` 保原子性，深分页换 keyset，`wrangler tail` 盯 200 毫秒以上慢查询 |

✿

感谢阅读，希望这篇记录对你有用。
