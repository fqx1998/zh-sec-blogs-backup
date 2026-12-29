---
title: 第零幕：MySQL 环境配置
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/database/begin/%E7%AC%AC%E9%9B%B6%E5%B9%95-MySQL%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE.html
published_at: '2026-05-09'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 开发环境用 Docker Compose 一键部署 MySQL，省去手动安装配置的繁琐。 Docker Compose 部署 启动： 连接方式 Rust 项目中通过 .env 配置连接字符串： 关键信息速查 学习环境 vs 生产环境
  学习环境密码简单就行。生产环境务必使用强密码，且不要将 .env 文件提交到版本控制。
license: 版权归原作者所有
content_hash: sha256:eec3d332e8a1c3eb049b546d94ff3a8b35a2f4ecdd8631088b1ad440215040b3
---

> **原文标题**：第零幕：MySQL 环境配置
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/database/begin/%E7%AC%AC%E9%9B%B6%E5%B9%95-MySQL%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE.html>
> **发布日期**：2026-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/9小于 1 分钟数据库

---

开发环境用 Docker Compose 一键部署 MySQL，省去手动安装配置的繁琐。

##

```yaml
# ~/mysql/docker-compose.yml
version: "3.8"
services:
  mysql:
    image: mysql:latest
    container_name: mysql-server
    restart: unless-stopped
    environment:
      MYSQL_ROOT_PASSWORD: mysecretpassword
    volumes:
      - ${HOME}/mysql/mysql:/var/lib/mysql
    ports:
      - "3306:3306"
```

启动：

```bash
cd ~/mysql
docker compose up -d
```

##

```bash
# 进入容器内执行 SQL
docker exec -it mysql-server mysql -u root -p

# 宿主机上程序连接（Rust / Python）
# Host: localhost:3306
# User: root
# Password: mysecretpassword
```

Rust 项目中通过 `.env` 配置连接字符串：

```
DATABASE_URL="mysql://root:mysecretpassword@localhost:3306/express_station"
```

##

| 项目 | 值 |
| --- | --- |
| 容器名 | `mysql-server` |
| 端口映射 | `3306:3306` |
| root 密码 | `mysecretpassword` |
| 数据持久化 | `~/mysql/mysql` → 容器内 `/var/lib/mysql` |
| 重启策略 | `unless-stopped` |

学习环境 vs 生产环境

学习环境密码简单就行。生产环境务必使用强密码，且不要将 `.env` 文件提交到版本控制。

最近更新: 2026/5/9 10:14

贡献者: sunsi

[上一页

第二幕：SELECT 查询与条件筛选](/study/database/begin/%E7%AC%AC%E4%BA%8C%E5%B9%95-SELECT%E6%9F%A5%E8%AF%A2%E4%B8%8E%E6%9D%A1%E4%BB%B6%E7%AD%9B%E9%80%89.html)
