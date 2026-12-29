---
title: 数据库原理及应用
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/database
published_at: '2026-04-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 数据库课其实挺实用：怎么建表、怎么写 SQL、事务和索引又是怎么回事。这里的笔记围绕课堂内容和课设展开，以 MySQL 为主，从增删改查一路做到用 Rust 写完整的小项目。 重要 环境配置不再叙述。
license: 版权归原作者所有
content_hash: sha256:668825c31b9d9c7f09188e80190db7be3e28324905cf536512798833aaf31443
---

> **原文标题**：数据库原理及应用
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/database>
> **发布日期**：2026-04-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/4/7小于 1 分钟数据库

---

数据库课其实挺实用：怎么建表、怎么写 SQL、事务和索引又是怎么回事。这里的笔记围绕课堂内容和课设展开，以 MySQL 为主，从增删改查一路做到用 Rust 写完整的小项目。

重要

环境配置不再叙述。

## 目录

- ### [启](/study/database/begin/)

  - [第一幕：建库建表与数据增删改](/study/database/begin/%E7%AC%AC%E4%B8%80%E5%B9%95-%E5%BB%BA%E5%BA%93%E5%BB%BA%E8%A1%A8%E4%B8%8E%E6%95%B0%E6%8D%AE%E5%A2%9E%E5%88%A0%E6%94%B9.html)
  - [第二幕：SELECT 查询与条件筛选](/study/database/begin/%E7%AC%AC%E4%BA%8C%E5%B9%95-SELECT%E6%9F%A5%E8%AF%A2%E4%B8%8E%E6%9D%A1%E4%BB%B6%E7%AD%9B%E9%80%89.html)
  - [第零幕：MySQL 环境配置](/study/database/begin/%E7%AC%AC%E9%9B%B6%E5%B9%95-MySQL%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE.html)
- ### [转](/study/database/middle/)

  - [第一幕：综合实战——快递驿站数据库设计](/study/database/middle/%E7%AC%AC%E4%B8%80%E5%B9%95-%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E5%BF%AB%E9%80%92%E9%A9%BF%E7%AB%99%E6%95%B0%E6%8D%AE%E5%BA%93%E8%AE%BE%E8%AE%A1.html)
  - [第二幕：Rust 连接数据库——快递驿站系统实现](/study/database/middle/%E7%AC%AC%E4%BA%8C%E5%B9%95-Rust%E8%BF%9E%E6%8E%A5%E6%95%B0%E6%8D%AE%E5%BA%93-%E5%BF%AB%E9%80%92%E9%A9%BF%E7%AB%99%E7%B3%BB%E7%BB%9F%E5%AE%9E%E7%8E%B0.html)
- ### [合](/study/database/end/)

  - [第一幕 数据库设计与初始化](/study/database/end/%E7%AC%AC%E4%B8%80%E5%B9%95-%E6%95%B0%E6%8D%AE%E5%BA%93%E8%AE%BE%E8%AE%A1%E4%B8%8E%E5%88%9D%E5%A7%8B%E5%8C%96.html)
  - [第二幕 Server API 实现](/study/database/end/%E7%AC%AC%E4%BA%8C%E5%B9%95-Server-API%E5%AE%9E%E7%8E%B0.html)
  - [第三幕 TUI 客户端实现](/study/database/end/%E7%AC%AC%E4%B8%89%E5%B9%95-TUI%E5%AE%A2%E6%88%B7%E7%AB%AF%E5%AE%9E%E7%8E%B0.html)
  - [第四幕 Tauri 桌面客户端实现](/study/database/end/%E7%AC%AC%E5%9B%9B%E5%B9%95-Tauri%E6%A1%8C%E9%9D%A2%E5%AE%A2%E6%88%B7%E7%AB%AF%E5%AE%9E%E7%8E%B0.html)
  - [第五幕 集成与总结](/study/database/end/%E7%AC%AC%E4%BA%94%E5%B9%95-%E9%9B%86%E6%88%90%E4%B8%8E%E6%80%BB%E7%BB%93.html)

最近更新: 2026/8/4 13:51

贡献者: sunsi

[上一页

重拾rust](/study/rust/)[下一页

嵌入式开发](/study/embedding-dev/)
