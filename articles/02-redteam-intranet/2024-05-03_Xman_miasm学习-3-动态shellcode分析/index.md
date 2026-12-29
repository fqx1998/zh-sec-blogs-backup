---
title: miasm学习【3】--动态shellcode分析
author: Xman
blog_name: Xman
blog_url: https://xiananren.github.io/
source_url: https://xiananren.github.io/2024/05/03/miasm%E3%80%903%E3%80%91--shellcode%E5%88%86%E6%9E%90
published_at: '2024-05-03'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 本文又又又是基于官方blog进行复现，由于第二部分动态符号执行遇到了点问题，先学shellcode分析得了。 https://miasm.re/blog/2016/02/12/dynamic_shellcode_analysis.html
  虽然是8年前的东西了，但是我真没找到其他的适合的有样本有代码有复现的文章了。那就...
license: 版权归原作者所有
content_hash: sha256:d249d01dbf53d8d78d897a300202e8d3f8af9dd49a22d6dfde035f1c9a107708
---

> **原文标题**：miasm学习【3】--动态shellcode分析
> **作者 / 博客**：Xman（[Xman](https://xiananren.github.io/)）
> **原文链接**：<https://xiananren.github.io/2024/05/03/miasm%E3%80%903%E3%80%91--shellcode%E5%88%86%E6%9E%90>
> **发布日期**：2024-05-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文又又又是基于官方blog进行复现，由于第二部分动态符号执行遇到了点问题，先学shellcode分析得了。

<https://miasm.re/blog/2016/02/12/dynamic_shellcode_analysis.html>

虽然是8年前的东西了，但是我真没找到其他的适合的有样本有代码有复现的文章了。那就学
