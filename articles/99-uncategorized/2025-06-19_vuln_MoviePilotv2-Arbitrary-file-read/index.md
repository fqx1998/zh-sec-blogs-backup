---
title: MoviePilotv2 Arbitrary file read
author: vuln
blog_name: Ca1s1'Blog
blog_url: https://vuln.top/
source_url: https://vuln.top/posts/moviepilotv2-fileread
published_at: '2025-06-19'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- fileread
summary: describe The system uses an SQLite database, so arbitrary file reading could access local SQLite files. This issue
  has been reported to the author, and a new ve...
license: 版权归原作者所有
content_hash: sha256:9463d99177c00970917152f61511744256fa9515e81be99c75df885dba000d4c
---

> **原文标题**：MoviePilotv2 Arbitrary file read
> **作者 / 博客**：vuln（[Ca1s1'Blog](https://vuln.top/)）
> **原文链接**：<https://vuln.top/posts/moviepilotv2-fileread>
> **发布日期**：2025-06-19 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## describe[⌗](#describe)

---

The system uses an *SQLite* database, so arbitrary file reading could access local *SQLite* files. This issue has been reported to the author, and a new version has been released with a fix.

---

The vulnerability arises because the *plugin_id* parameter is not validated.

![](./images/01.webp)

`http://127.0.0.1:3000/api/v1/plugin/file/..//config/app.env`

![](./images/02.webp)

## repair[⌗](#repair)

`https://github.com/jxxghp/MoviePilot/pull/4438/commits/2ba5d9484d86ef7ec8c80d69e3ebc8bb0d532de2`
