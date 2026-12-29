---
title: 【Tips】docker 进入容器
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2019/11/04/articles/2019/11/04/1572800228626.html
published_at: '2019-11-03'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Tips
summary: Tipsdocker进入容器一般使用两种方式： attach exec推荐使用第二种，第一种exit后会stop容器，第二种则不会。语句：1234# 第二种方式，进入bashdocker exec -i xxx bash# 第一种方式docker
  attach xxx xxx代表容器名/ID
license: 版权归原作者所有
content_hash: sha256:9acbd2a4efe970bda480ea2a6d6ff66836755e627784adc6fe917a9baba5aad9
---

> **原文标题**：【Tips】docker 进入容器
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2019/11/04/articles/2019/11/04/1572800228626.html>
> **发布日期**：2019-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Tips

docker进入容器一般使用两种方式：

1. attach
2. exec
   推荐使用第二种，第一种exit后会stop容器，第二种则不会。
   语句：

   ```
   # 第二种方式，进入bash
   docker exec -i xxx bash
   # 第一种方式
   docker attach xxx
   ```

   xxx代表容器名/ID
