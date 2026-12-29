---
title: 1Panel + MariaDB 安装 Umami 报错实录：问题分析与解决方案
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/9eba8252
published_at: '2025-08-19'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Umami
- 数据分析
- 1Panel
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文详细介绍在 1Panel 面板中使用 MariaDB 安装 Umami 的完整步骤，解决数据库连接失败和迁移报错问题，实现无 MySQL 数据只有 MariaDB 数据库的 Umami 安装。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:4ff4d9c65249f07f7eac3f4ba2897e1f6ffb0f556aa16a2a5e583e3c98f64a89
---

> **原文标题**：1Panel + MariaDB 安装 Umami 报错实录：问题分析与解决方案
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/9eba8252>
> **发布日期**：2025-08-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在 1Panel 的应用商店中，Umami 镜像默认支持的数据库为 MySQL 和 PostgreSQL。但个人常用的数据库是 MariaDB，尽管理论上它应与 MySQL 完全兼容，但在实际安装过程中仍出现了报错。

## TIP

此篇文章已过时，不再适应 Umami V3 版本的使用，V2 到 V3 迁移指南见：

[![link-card](./images/01.webp)

Umami 3.0 升级实录

https://inkss.cn](https://inkss.cn/post/bbad9898/)

---

## 问题一：数据库连接失败

首先是连接信息，如果在不做任何修改的情况下启动 Umami 容器，将会得到如下报错：

```shell
$ node scripts/check-db.js
✓ DATABASE_URL is defined.
✗ Unable to connect to the database: Authentication failed against database server, the provided database credentials for `umami` are not valid.

Please make sure to provide valid database credentials for the database server at the configured address.
```

根据应用的 Compose 文件，可以得知 `DATABASE_URL` 的定义如下：

```yaml
DATABASE_URL: ${PANEL_DB_TYPE}://${PANEL_DB_USER}:${PANEL_DB_USER_PASSWORD}@${PANEL_DB_HOST}:${PANEL_DB_PORT}/${PANEL_DB_NAME}
```

而在数据库服务选择了 MySQL 后，`PANEL_DB_HOST` 将被设置为 `mysql`，除非你的 MariaDB 数据库镜像的容器名称设置的也是该值，否则启动镜像后 Umami 将会无法连接到数据库。我们可以点击高级设置 - 编辑 compose 文件，手动指定连接信息为 MariaDB 容器的名称，也可以进入 Umami 的安装目录，修改 `.env` 文件，更改 `PANEL_DB_HOST` 的值。两者皆可，根据个人习惯选择。

## 问题二：迁移失败（函数不存在）

在解决完数据库连接 URL 后，继续重新启动，又会报出一个新的错误：

```shell
Error: P3018

A migration failed to apply. New migrations cannot be applied before the error is recovered from. Read more about how to resolve migration issues in a production database: https://pris.ly/d/migrate-resolve

Migration name: 05_add_visit_id
Database error code: 1305
Database error:
FUNCTION umami.BIN_TO_UUID does not exist

Please check the query number 2 from the migration file.
```

这是由于 MariaDB 和 MySQL 的差异所导致的报错，`BIN_TO_UUID` 是 MySQL 8.0+ 内置的函数（用于将二进制数据转换为 UUID 字符串）。MariaDB (v11.8.3) 没有该函数，但我们可以手动创建。

首先清空 Umami 数据库，确保其不存在未完成的错误迁移记录，接着连接到数据库执行以下 SQL 语句手动创建该函数：

```sql
-- 切换到 umami 数据库（替换为你的实际数据库名）
USE umami;

-- 创建 BIN_TO_UUID 函数
DELIMITER //
CREATE FUNCTION BIN_TO_UUID(bin_uuid BINARY(16))
RETURNS CHAR(36)
DETERMINISTIC
BEGIN
    DECLARE hex_str CHAR(32);
    SET hex_str = HEX(bin_uuid);
    RETURN LOWER(CONCAT(
        SUBSTRING(hex_str, 1, 8), '-',
        SUBSTRING(hex_str, 9, 4), '-',
        SUBSTRING(hex_str, 13, 4), '-',
        SUBSTRING(hex_str, 17, 4), '-',
        SUBSTRING(hex_str, 21, 12)
    ));
END //
DELIMITER ;
```

## 其他

如果你不幸的忘记了密码，可以通过连接数据库，手动将用户表中的 `password` 字段修改为以下值：

```txt
$2b$10$BUli0c.muyCW1ErNJc3jL.vFRFtFJWrT8/GcR4A.sUdCznaXiqFXa
```

完成修改后，即可使用默认密码重新登录系统：`umami`。
