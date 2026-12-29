---
title: 第一幕 数据库设计与初始化
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/database/end/%E7%AC%AC%E4%B8%80%E5%B9%95-%E6%95%B0%E6%8D%AE%E5%BA%93%E8%AE%BE%E8%AE%A1%E4%B8%8E%E5%88%9D%E5%A7%8B%E5%8C%96.html
published_at: '2026-05-12'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 项目概述 SLsec 实验室论坛是本课设的核心项目，采用 Client-Server 架构： Server：Rust + axum + sqlx，提供 HTTP REST API 和 WebSocket 推送 Client：Rust
  + ratatui，纯终端 TUI 界面，支持鼠标和键盘快捷键 数据库：MySQL 8...
license: 版权归原作者所有
content_hash: sha256:4c3247c538b613088acfa4600bf8bbc8905a44f7630a6fc4631973fb24a081e2
---

> **原文标题**：第一幕 数据库设计与初始化
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/database/end/%E7%AC%AC%E4%B8%80%E5%B9%95-%E6%95%B0%E6%8D%AE%E5%BA%93%E8%AE%BE%E8%AE%A1%E4%B8%8E%E5%88%9D%E5%A7%8B%E5%8C%96.html>
> **发布日期**：2026-05-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/12大约 2 分钟数据库

---

##

SLsec 实验室论坛是本课设的核心项目，采用 **Client-Server** 架构：

- **Server**：Rust + axum + sqlx，提供 HTTP REST API 和 WebSocket 推送
- **Client**：Rust + ratatui，纯终端 TUI 界面，支持鼠标和键盘快捷键
- **数据库**：MySQL 8.0，通过 Docker 部署

项目路径：`~/db_class_design_rs/`（Cargo workspace，包含 `server` 和 `client` 两个 crate）

##

![PlantUML Diagram](./images/01.svg)

##

完整脚本位于 `server/sql/init.sql`，核心设计要点：

**软删除**：`users`、`articles`、`comments` 均有 `deleted_at` 字段，删除时只设置时间戳而不物理删除，保留数据完整性。

**索引策略**：

| 表 | 索引 | 用途 |
| --- | --- | --- |
| users | `username` UNIQUE | 登录查询 |
| articles | `author_id` | 按作者筛选 |
| articles | `created_at DESC` | 时间倒序列表 |
| articles | `category` | 分类筛选 |
| comments | `article_id` | 文章评论列表 |

**字符集**：全库 `utf8mb4 + utf8mb4_unicode_ci`，支持 emoji。

##

`server/src/models.rs` 中用 `sqlx::FromRow` 宏自动映射查询结果：

```rust
#[derive(Debug, Clone, Serialize, Deserialize, FromRow)]
pub struct User {
    pub id: u32,
    pub username: String,
    pub nickname: String,
    #[serde(skip_serializing)]  // 密码哈希不序列化到 JSON
    pub password_hash: String,
    pub role: String,
    pub avatar: Option<String>,
    pub created_at: NaiveDateTime,
    pub deleted_at: Option<NaiveDateTime>,
}
```

JOIN 查询结果用独立的 `ArticleJoinRow` 结构体接收，避免与基础模型混用：

```rust
#[derive(FromRow)]
struct ArticleJoinRow {
    // articles 字段 + JOIN 来的 author_name, author_nickname, comment_count
}
```

##

Server 启动时自动执行 `init_db()`：

1. 先连接 `mysql` 系统库，执行 `CREATE DATABASE IF NOT EXISTS slsec_forum`
2. 重新连接 `slsec_forum`，执行 `init.sql` 中的建表语句
3. `INSERT IGNORE` 插入默认管理员账号（`admin` / `admin123`）和分类数据

这样做的好处是**零配置启动**——只要 MySQL 在线，第一次运行就能自动建库建表。

最近更新: 2026/8/4 12:09

贡献者: sunsi

[下一页

第二幕 Server API 实现](/study/database/end/%E7%AC%AC%E4%BA%8C%E5%B9%95-Server-API%E5%AE%9E%E7%8E%B0.html)
