---
title: 边缘环境下的数据库迁移：D1 踩坑实录
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/73.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' Cloudflare'
- ' D1'
- ' SQLite'
- ' 数据库迁移'
summary: D1 数据库迁移实录。迁移文件、journal 和 statement-breakpoint 怎么组织，加列回填再删列的三步走，Tiptap JSON 正文回填纯文本，FTS5 虚拟表和触发器，以及只追加不回滚、改了配置没生效、深分页烧额度这些真踩过的坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:e083bed5dc62fcb2c6efc90a2ed40c76d9008171a8384016168890dbc905b51d
---

> **原文标题**：边缘环境下的数据库迁移：D1 踩坑实录
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/73.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月3日·6 分钟

D1 数据库迁移实录。迁移文件、journal 和 statement-breakpoint 怎么组织，加列回填再删列的三步走，Tiptap JSON 正文回填纯文本，FTS5 虚拟表和触发器，以及只追加不回滚、改了配置没生效、深分页烧额度这些真踩过的坑。

[![边缘环境下的数据库迁移：D1 踩坑实录](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-073.webp)

约 1,800 字6 分钟

D1 跑的是 SQLite，可迁移这件事跟本地敲 `ALTER TABLE` 完全是两回事。本地改坏了删库重来，边缘上一条 SQL 推出去，各个 PoP 的库跟着就变了，没有撤回按钮。渡劫博客的迁移目录攒到 0032，我把这里面卡过我的几处拎出来，连文件带命令一起摆上。

## 迁移文件长什么样

目录里是一串按序号排的 SQL，从 `0000_breezy_pretty_boy.sql` 到 `0032_friend_link_contact_email.sql`。名字后半截是迁移工具随机起的，别去改它，序号才是顺序。`migrations/meta/_journal.json` 记着每一条的 `idx`、`tag` 和 `breakpoints`，工具靠它判断哪些已经应用过。

文件里会出现这种分隔标记。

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

命令在本地和线上是两套。本地用一个固定 UUID 指到 `.wrangler/state` 里的 SQLite，线上走真实数据库 ID。

Shell

```
npm run db:generate                      # 从 schema 差异生成迁移文件
npm run db:migrate:local                 # 本地库应用迁移
npm run db:migrate                       # 线上库应用迁移
```

部署脚本把迁移放在前面，`cf d1 migrations apply "$D1_DATABASE_ID" && cf deploy --prebuilt`。顺序不能反，先发代码后改表，中间那几分钟新代码会去读还不存在的列。

## 加列、回填、再删列

0011 这条改的是文章表。它没直接把旧列删掉，而是走了三步。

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

先加列，此时新列全是空值，旧代码读原来的列，一点事没有。再回填，把已发布文章的标题、摘要、正文、标签打包成一个 JSON 快照，顺手把 tag 用子查询聚成数组。最后才删旧列。`public_slug` 的唯一索引建在回填之前还是之后也有讲究，先建的话回填里一旦有重复值，整条迁移就停在那儿，这反而是好事，能把脏数据当场揪出来。

## 把 JSON 正文拆成纯文本

0013 这条更折腾。评论正文存的是 Tiptap 的 JSON 文档，搜索要的是纯文本，于是用 SQL 把节点树走了一遍。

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

外层 `json_each` 遍历段落，内层再遍历段落里的 inline 节点。`text` 节点取 `$.text`，带 link mark 的把 `href` 拼在后面，`hardBreak` 换成换行。最后 `WHERE` 里用 `json_valid` 和 `json_extract(content, '$.type') = 'doc'` 限定只处理 Tiptap 文档，免得把以前存的纯文本评论也卷进去。

写这种回填语句，先在本地库上跑一遍，拿 `SELECT count(*)` 对比前后的行数，再上线。SQL 里的 `json_each` 顺序靠 `CAST(key AS INTEGER)` 保证，这个细节漏了，段落顺序就乱了。

## 索引和 FTS 那几行

0019 建了全文搜索。核心是这张虚拟表和三个触发器。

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

`unicode61` 分词器对中文按字切，搜索够用。三个触发器分别管插入、删除、更新，少了哪个，那类操作的索引就跟正文对不上。更新那条用的是先删后插，写法跟删除触发器一样。

索引这块还有个省事的做法。0024 给朋友圈动态建的是带条件的唯一索引。

SQL

```
CREATE UNIQUE INDEX `circle_posts_source_idx` ON `circle_posts` (`source_key`) WHERE `source_key` IS NOT NULL;
```

友链抓来的文章才有 `source_key`，本站动态没有。用部分索引，空值不参与唯一约束，省得给每条本站动态塞个占位值。0031 那张统计表则全用 `IF NOT EXISTS` 和 `INSERT OR IGNORE`，CI 里把迁移重复跑几遍也不炸。

## 踩坑记录

迁移文件只追加，不删不改。已经应用过的那条哪怕写错了，也得再写一条新的去修。改旧文件看着干净，线上 journal 记的却是旧内容的执行结果，本地和远端从此对不上。

回滚代码的时候不回滚表结构。所以加列要能空着，删列要等到确认没有任何在跑的版本读它。新旧代码必须能在同一张表上共存一阵子，这个约束逼着我把每次结构变更都拆成两三次迁移。

数据迁移也要挑字段。换域名那次我用 `replace()` 一列列改旧链接，友链 logo 那列就是这么清的。

SQL

```
UPDATE friend_links SET logo_url =
  replace(logo_url, 'media.520691.xyz', 'media.dujie.cc')
WHERE logo_url LIKE '%520691%';
```

`slug` 和 `public_slug` 这种 URL 标识绝对不能跟着替换，改了已发布文章的永久链接，SEO 就白做了。资源 URL、配置、正文能改，标识和验证码这类临时数据不能碰。

还有几条是 D1 本身的限制。没有交互式事务，多语句要原子性就用 `batch()`，单批控制在几十条、几百 KB 以内。深分页 `OFFSET 4000` 会把前面的行全扫一遍再扔掉，换成 `created_at < ?` 的 keyset 写法，配合 `(slug, status, created_at)` 索引才是恒速。新库在陌生 PoP 第一次查询实测 20 到 80 毫秒，之后降到个位数，慢查询超过 200 毫秒我会在 `wrangler tail` 里看到警告。这些都跟迁移无关，但表结构一旦定错，后面天天还债。

## 唠到这儿

边缘数据库的迁移没什么花活，就是把每一步都当成不可撤销来做。加列、回填、建索引、删列，中间留够退路，本地先跑一遍再推线上。渡劫博客的评论、点赞、浏览全靠这套库扛着，到现在还没因为迁移半夜把我叫醒过。想看这套库撑起来的产品，cone.dujie.cc 打开就能用同一套边缘后端写代码。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# D1](/tag/D1)[# SQLite](/tag/SQLite)[# 数据库迁移](/tag/%25E6%2595%25B0%25E6%258D%25AE%25E5%25BA%2593%25E8%25BF%2581%25E7%25A7%25BB)
