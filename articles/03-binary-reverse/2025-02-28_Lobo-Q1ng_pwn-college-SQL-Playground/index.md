---
title: 'pwn.college: SQL Playground'
author: Lobo Q1ng
blog_name: Q1ng's blog
blog_url: https://loboq1ng.github.io/
source_url: https://loboq1ng.github.io/2025/02/28/pwn-college-SQL-Playground
published_at: '2025-02-28'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- Pwn
summary: 'ahhhh，甚至一个简单的level都比学校数据库老师教的好。):'
license: 版权归原作者所有
content_hash: sha256:b9b722c22820e3c6f2e0fc7f0dccf4fdb40145ef26c06b724416987ceac4b159
---

> **原文标题**：pwn.college: SQL Playground
> **作者 / 博客**：Lobo Q1ng（[Q1ng's blog](https://loboq1ng.github.io/)）
> **原文链接**：<https://loboq1ng.github.io/2025/02/28/pwn-college-SQL-Playground>
> **发布日期**：2025-02-28 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

ahhhh，甚至一个简单的level都比学校数据库老师教的好。):

### SQL Playground

#### 1. SQL Queries

简单的SQL语法

```bash
hacker@sql-playground~sql-queries:~/Desktop$ /challenge/sql
sql> select name from sqlite_master where type = 'table'
Got 1 rows.
- {'name': 'information'}
hacker@sql-playground~sql-queries:~/Desktop$ /challenge/sql
sql> select * from information
Got 1 rows.
- {'record': 'pwn.college{sL39JzNFAYS1b4urGcF1vDs5hcn.QX5kzN0EDLxYTN1YzW}'}
```

#### 2. Filtering SQL

```bash
hacker@sql-playground~filtering-sql:~/Desktop$ /challenge/sql
sql> select info from repository where info like '%pwn%'
Got 1 rows.
- {'info': 'pwn.college{UIysK2dWKY3qPB4nHgeDwWXQnHb.QXwADO0EDLxYTN1YzW}'}
```

#### 3. Choosing Columns

```bash
hacker@sql-playground~choosing-columns:~/Desktop$ /challenge/sql
sql> SELECT sql FROM sqlite_master WHERE type = 'table' AND name = 'resources';
Got 1 rows.
- {'sql': 'CREATE TABLE resources(flag_tag,datum)'}
hacker@sql-playground~choosing-columns:~/Desktop$ /challenge/sql
sql> select datum from resources where datum like "%pwn%";
Got 1 rows.
- {'datum': 'pwn.college{k6URsZ8-uBwi_TNBBVNFI7zEreQ.QXxADO0EDLxYTN1YzW}'}
```

#### 4. Exclusionary Filtering

```bash
hacker@sql-playground~exclusionary-filtering:~/Desktop$ /challenge/sql
sql> select secret from data where secret like '%pwn.college%'
Got 1 rows.
- {'secret': 'pwn.college{AcDNrhXELmHNhramheE64AkS0AB.QXyADO0EDLxYTN1YzW}'}
```

#### 5. Filtering Strings

```bash
hacker@sql-playground~filtering-strings:~/Desktop$ /challenge/sql
sql> select record from secrets where record like '%pwn.college%'
Got 1 rows.
- {'record': 'pwn.college{ctyoxv05RHMSQR6B2ybT7siWQZs.QXzADO0EDLxYTN1YzW}'}
```

#### 6. Filtering on Expressions

```bash
hacker@sql-playground~filtering-on-expressions:~/Desktop$ /challenge/sql
sql> select detail from items where detail like '%pwn.college%'
Got 1 rows.
- {'detail': 'pwn.college{QwM7-oEhh9lTAvkfmOVVXEUbCj3.QX0ADO0EDLxYTN1YzW}'}
```

#### 7. SELECTING Expressions

用substr限制5个字符的输出，然后一点点拼接出flag。

```sql
select substr(payload, 56, 5) from payloads where payload like '%pwn.college%'
```

#### 8. Composite Conditions

记得使用cat查看`/challenge/sql`的源码

```sql
sql> select payload from entries where payload like 'pwn.college{%' and payload like '%}' and flag_tag = 1337
```

#### 9. Reaching Your LIMITs

`limit`的应用，因为limit的特性，再结合源码。因此limit 1时，输出的就是正确的flag。

```sql
sql> select content from notes where content like "pwn.college{%" and content like "%}" limit 1
```

#### 10. Querying Metadata

```sql
sql> select name from sqlite_master where type = 'table'
Got 1 rows.
- {'name': 'NAtlxoGT'}
sql> select text from NAtlxoGT
```
