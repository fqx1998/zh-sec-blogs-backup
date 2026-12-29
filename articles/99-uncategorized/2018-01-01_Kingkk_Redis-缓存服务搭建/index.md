---
title: Redis 缓存服务搭建
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/01/redis%E7%BC%93%E5%AD%98%E6%9C%8D%E5%8A%A1%E6%90%AD%E5%BB%BA
published_at: '2018-01-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 1、从官网获取下载连接 <http://download.redis.io/releases/redis-4.0.6.tar.gz> 并通过wget方式下载,并解压 wget <http://download.redis.io/releases/redis-4.0.6.tar.gz>
  tar -xzvf redis-4...
license: 版权归原作者所有
content_hash: sha256:5bd6b322009ff24bdafb71d9878cc58546ab352e72a33895221d71caacd3178d
---

> **原文标题**：Redis 缓存服务搭建
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/01/redis%E7%BC%93%E5%AD%98%E6%9C%8D%E5%8A%A1%E6%90%AD%E5%BB%BA>
> **发布日期**：2018-01-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 安装 Redis

1、从官网获取下载连接 <http://download.redis.io/releases/redis-4.0.6.tar.gz> 并通过wget方式下载,并解压

wget <http://download.redis.io/releases/redis-4.0.6.tar.gz>
tar -xzvf redis-4.0.6.tar.gz

2、安装依赖包

yum install gcc

3、切换到其目录下编译安装

cd redis-4.0.6
make MALLOC=libc
make install

4、切换目录，启动redis

cd src
./redis-server

### Redis 操作

大致看了下redis的一些操作，由于对redis其实并不熟悉，决定先暂时放下这块内容，后期对它有学习需求时再来学习

---

- [← Previous Post](/2018/01/git安装与操作/ "Git 安装与操作")
- [Next Post →](/2018/01/mysql搭建/ "Mysql搭建")

##### [FEATURED TAGS](/tags/)

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
