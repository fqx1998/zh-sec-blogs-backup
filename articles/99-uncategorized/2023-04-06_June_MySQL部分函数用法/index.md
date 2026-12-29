---
title: MySQL部分函数用法
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/c9286529
published_at: '2023-04-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- MySQL
summary: MySQL 部分函数用法，记录作者刷力扣MySQL时遇到的一些没见过的函数
license: 版权归原作者所有
content_hash: sha256:21d6d8379ec6e46388551f2032b08e8ea8b9cb8cf2b800ebe08c2472783f1d37
---

> **原文标题**：MySQL部分函数用法
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/c9286529>
> **发布日期**：2023-04-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

本文记录作者刷力扣MySQL时遇到的一些没见过的函数。

**本文纯属搬运，在此只是记录一下，如有侵权，请联系作者**

## 1. rank排序函数

本部分转载自：

[🔗 站外链接，请注意甄别

MySQL部分函数用法介绍

小厂程序员DHJ](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3FxXzQxMDU3ODg1L2FydGljbGUvZGV0YWlscy8xMDkxNzYwMTQ%3D)

[🔗 站外链接，请注意甄别

力扣（178. 分数排名)

leetcode](/go.html?u=aHR0cHM6Ly9sZWV0Y29kZS5jbi9wcm9ibGVtcy9yYW5rLXNjb3Jlcw%3D%3D)

---

### 1.1 rank() over(业务逻辑)

**作用：查出指定条件后的进行排名，条件相同排名相同，排名间断不连续。**
说明：例如学生排名，使用这个函数，成绩相同的两名是并列，下一位同学空出所占的名次。即：1 1 3 4 5 5 7

```
select id, name, score, rank() over(order by score desc) 'rank' from student
```

![](./images/01.webp)

### 1.2 dense_rank() over(业务逻辑)

**作用：查出指定条件后的进行排名，条件相同排名相同，排名间断不连续。**说明：例如学生排名，使用这个函数，成绩相同的两名是并列，下一位同学空出所占的名次。即：1 1 3 4 5 5 7

```
select id, name, score, dense_rank() over(order by score desc) 'rank' from student
```

![](./images/02.webp)

### 1.3 row_number() over(业务逻辑)

**作用：查出指定条件后的进行排名，条件相同排名相同，排名间断不连续。**说明：例如学生排名，使用这个函数，成绩相同的两名是并列，下一位同学空出所占的名次。即：1 1 3 4 5 5 7

```
select id, name, score, row_number() over(order by score desc) 'rank' from student
```

![](./images/03.webp)

## 2. 字符串拼接函数

本部分转载自：

[🔗 站外链接，请注意甄别

mysql字符串拼接的几种方式

syslbjjly](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3N5c2xiampseS9hcnRpY2xlL2RldGFpbHMvOTA2NDA5NzU%3D)

[🔗 站外链接，请注意甄别

力扣（1484.按日期对销售的产品进行分组）

leetcode](/go.html?u=aHR0cHM6Ly9sZWV0Y29kZS5jbi9wcm9ibGVtcy9ncm91cC1zb2xkLXByb2R1Y3RzLWJ5LXRoZS1kYXRlLw%3D%3D)

---

### 2.1 concat(string1, string2, …)

**作用：将多个字符串无缝拼接**说明：此方法在拼接的时候如果有一个值为NULL，则返回NULL

```
select concat("hello", "word") string
```

![](./images/04.webp)

### 2.2 concat_ws(分隔符, string1, string2, …)

**作用：将多个字符串带分隔符拼接**说明：此方法在拼接的时候如果有分隔符为NULL，则返回NUL；其他参数为NULL时正常拼接

```
select concat_ws(', ', "hello", "word") string
```

![](./images/05.webp)

### 2.3 group_concat([distinct] 字段 order by 顺序 separator 分隔符)

**作用：将字段按顺序带分隔符连接**
说明：distinct（去重）

```
select
    sell_date,
    count(distinct product) num_sold,
    group_concat(
        distinct product
        order by product
        separator ','
    ) products
from
    Activities
group by sell_date
order by sell_date
```

## 参考链接

[🔗 站外链接，请注意甄别

MySQL部分函数用法介绍

小厂程序员DHJ](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3FxXzQxMDU3ODg1L2FydGljbGUvZGV0YWlscy8xMDkxNzYwMTQ%3D)

[🔗 站外链接，请注意甄别

mysql 字符串拼接的几种方式

syslbjjly](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3N5c2xiampseS9hcnRpY2xlL2RldGFpbHMvOTA2NDA5NzU%3D)
