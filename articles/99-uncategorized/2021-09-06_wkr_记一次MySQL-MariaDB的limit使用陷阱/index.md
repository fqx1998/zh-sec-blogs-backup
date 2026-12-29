---
title: 记一次MySQL/MariaDB的limit使用陷阱
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/555.html
published_at: '2021-09-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- limit
- mariadb
- mysql
- order by
summary: 前言 有这么一个场景，需要对数据进行分页，然后数据使用了伪删除，所以带了个is_deleted字段，并且与原本计划的唯一字段组合成了唯一索引。（大噶就是这样，具体触发的前提条件是不是完全写到了我也不清楚，因为网上关于limit陷阱都说法不太一样，这玩意内…
license: 版权归原作者所有
content_hash: sha256:b3fa7e822864e2e5673d2f87210d4fa9593b75fe09154990b16a3caf83694568
---

> **原文标题**：记一次MySQL/MariaDB的limit使用陷阱
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/555.html>
> **发布日期**：2021-09-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

有这么一个场景，需要对数据进行分页，然后数据使用了伪删除，所以带了个`is_deleted`字段，并且与原本计划的唯一字段组合成了唯一索引。（大噶就是这样，具体触发的前提条件是不是完全写到了我也不清楚，因为网上关于limit陷阱都说法不太一样，这玩意内部优化比较诡异）

## 相关数据

![file](./images/01.webp)

其中`branch`是一个普通业务字段，不存在任何相关索引。

## 预期的查询及其实际结果

```sql
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 1 offset 0;
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 1 offset 1;
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 1 offset 2;
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 1 offset 3;
```

预期的情况应该是出了四个不同的页面内容，但是很遗憾，查出来的数据十分奇怪。

![file](./images/02.webp)

![file](./images/03.webp)

![file](./images/04.webp)

![file](./images/05.webp)

可以看到，不仅仅是顺序并非默认按照`id`排序，连第二页和第四页的数据都重复了，这就出大问题了。

## 尝试定位原因

尝试扩大`limit`页面容量。

```sql
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 1;
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 2;
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 3;
select `id`, `branch` from `repo` where `is_deleted` = 0 limit 4;
```

![file](./images/06.webp)

![file](./images/07.webp)

![file](./images/08.webp)

![file](./images/09.webp)

可以发现，不同页面容量的最后一条数据就是之前页面容量为1时的每页数据，且不同页面容量的查询返回的数据顺序并不一样。

根据数据内容猜测是`limit 4`因为已经和实际数据数量一致了，所以被优化为不做处理，直接返回了不分页的结果。

## 突发奇想尝试去掉`branch`

```sql
select `id` from `repo` where `is_deleted` = 0 limit 1;
select `id` from `repo` where `is_deleted` = 0 limit 2;
select `id` from `repo` where `is_deleted` = 0 limit 3;
select `id` from `repo` where `is_deleted` = 0 limit 4;
```

![file](./images/10.webp)

![file](./images/11.webp)

![file](./images/12.webp)

![file](./images/13.webp)

虽然依旧没有按`id`排序，但是至少有一个未知但固定的顺序了（也可能是我这边数据量不足导致的偶然性情况，所以只是猜测和`select`的字段也有关系）

## 解决办法

无论什么情况下使用`limit`进行分页，都应当显式地进行`order by`排序，而不是潜意识地认为会默认按照主键排序或者存在固定顺序。

另，根据网上其他相关资料显示，`limit`和`order by`一起使用时，若`order by`的字段并不唯一，则对于那些字段内容重复的记录，返回的顺序可能会有随机波动，所以`limit`时的`order by`的应当包含唯一索引或者主键进行顺序兜底，防止出现意外情况。

---

> 有文章指出，MySQL中的`limit n offset x`查询实际上是会被执行为`limit x+n`，然后返回最后的`n`条。所以果然是这个问题嘛...

---

The End
