---
title: innerHTML 中script 的加载与执行
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/innerhtml-script
published_at: '2014-03-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:4685b9ca2ce725cb0f2d74599b783c7a16f95e7d29cdc5dffbe9029aa0792aaf
---

> **原文标题**：innerHTML 中script 的加载与执行
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/innerhtml-script>
> **发布日期**：2014-03-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2014-03-13 20:25
更新时间: 2014-03-13 20:25

今天在检测渣浪 weibo 子域的时候，有一个 xss 困扰了半天。

输出点是 dom 处理的，可以直接插入标签。插入 `<iframe/onload=alert(1)>` 可以执行，但是直接插 入 `<script>alert(1)</script>` 却不可以。

纠结了一会，google 到这篇文章: <http://wybai.1kapp.com/?p=14>

原来是 innerHTML 的原因，学习了…
