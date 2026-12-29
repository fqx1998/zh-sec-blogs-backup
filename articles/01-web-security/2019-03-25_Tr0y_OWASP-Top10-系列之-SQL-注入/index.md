---
title: OWASP Top10 系列之 SQL 注入
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2019/03/25/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BSQL%E6%B3%A8%E5%85%A5
published_at: '2019-03-25'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Web
- 注入
- OWASP Top10
summary: OWASP Top10 系列 - 注入 - SQL 注入。由于个人原因，我目前为止只关注 MySQL、Oracle、MongoDB 的注入。
license: 版权归原作者所有
content_hash: sha256:5cc966bd205574da2d3660b6f4f0f89469ecd145ff0000ae427b1148f9e4ddc6
---

> **原文标题**：OWASP Top10 系列之 SQL 注入
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2019/03/25/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BSQL%E6%B3%A8%E5%85%A5>
> **发布日期**：2019-03-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

OWASP Top10 系列 - 注入 - SQL 注入。由于个人原因，我目前为止只关注 MySQL、Oracle、MongoDB 的注入。

## 原理

### 一句话描述

- 甲方：开发在字符串中直接拼接 sql 语句，未对特殊字符串进行检查，导致恶意语句被当做 sql 语句执行。
- 乙方：破坏原 sql 语句、插入恶意 sql 语句，最后闭合原有 sql 语句的攻击方式。

## 利用

攻击点：任何与数据库交互的地方

### 组件

- MySQL
- Oracle
- MongoDB

### 类型

1. MySQL: https://www.tr0y.wang/2019/03/25/MySQL注入指北/
2. Oracle: https://www.tr0y.wang/2019/04/16/Oracle注入指北/
3. MongoDB: https://www.tr0y.wang/2019/04/21/MongoDB注入指北/

### 工具

1. SqlMap: https://www.tr0y.wang/2018/03/21/SQLmap/

### WooYun Package

待续...

## 防御

待续...

## 相关文章

[SQL 注入关联分析](https://www.tr0y.wang/2018/04/07/SQL注入关联分析-WooYun/)

来呀快活呀

![](./images/01.webp)
