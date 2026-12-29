---
title: 2024版IDEA终端无法打开
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/638470e5
published_at: '2024-07-17'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- IDEA
- JetBrains
summary: 最近也是成功当上了牛马（虽然目前还没啥子事），在用内网的IDEA时，发现终端打不开
license: 版权归原作者所有
content_hash: sha256:5bfe83a29c26218e5c9aac5120ca28261475a5981e19509db2b0635eabae3848
---

> **原文标题**：2024版IDEA终端无法打开
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/638470e5>
> **发布日期**：2024-07-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

最近也是成功当上了牛马（虽然目前还没啥子事），在用内网的`IDEA`时，发现终端打不开

![这是我的报错，和网上找的还不太一样，所以就一个劲找终端的问题](./images/01.webp)

## 参考链接

[🔗 站外链接，请注意甄别

etbrains （IDEA2024.1 、PyCharm2024.1）更新到2024.1后终端打不开的问题_terminal.use.conpty.on.windows

羊族大圣懒天帝](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3FxXzM5Njc2MjAxL2FydGljbGUvZGV0YWlscy8xMzg3MDQ5NTM%3D)

## 解决方案

![找到Help中的Find Action](./images/02.webp)

![再搜索Registry](./images/03.webp)

![往下拉找到terminal.use.conpty.on.windows，取消勾选后点击Close，最后重启就行啦](./images/04.webp)

 问题怎么解决的

苦寻两小时无果，跑去问同部门刚进公司的同事，发现也有这个问题，于是就去找导师

导师电脑是能用的，我们俩个不行，然后导师一问版本，发现我俩都是`24`的，导师`23`，一查，还真是版本问题

太难绷了，这咋想得到
