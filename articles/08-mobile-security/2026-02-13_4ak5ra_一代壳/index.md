---
title: 一代壳
author: 4ak5ra
blog_name: 4ak5ra's Blog
blog_url: https://4ak5ra.github.io/
source_url: https://4ak5ra.github.io/posts/re/%E4%B8%80%E4%BB%A3%E5%A3%B3-2026-2-13
published_at: '2026-02-13'
archived_at: '2027-01-02'
category: 08-mobile-security
tags: []
summary: 一代壳简介 第一代壳将整个 apk 文件压缩加密到壳 dex 文件的后面，在壳 dex 文件上写上解压代码，动态加载执行，由于是加密整个 apk，在大型应用中很耗资源，因此这代壳很早就被放弃了但思路还是不变。一代壳虽然原理简单，但是实现细节很多，并且学习一代壳能够学习到很多二三代壳也用得到的原理和技术
license: 版权归原作者所有
content_hash: sha256:32cb0d13311da31e0f000f4902ba64a8e4b5d2ffbd326bda2c113292fa67049e
---

> **原文标题**：一代壳
> **作者 / 博客**：4ak5ra（[4ak5ra's Blog](https://4ak5ra.github.io/)）
> **原文链接**：<https://4ak5ra.github.io/posts/re/%E4%B8%80%E4%BB%A3%E5%A3%B3-2026-2-13>
> **发布日期**：2026-02-13 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一代壳

2026年2月13日 · [re](/category/re/)

## 一代壳简介

第一代壳将整个 apk 文件压缩加密到壳 dex 文件的后面，在壳 dex 文件上写上解压代码，动态加载执行，由于是加密整个 apk，在大型应用中很耗资源，因此这代壳很早就被放弃了但思路还是不变。一代壳虽然原理简单，但是实现细节很多，并且学习一代壳能够学习到很多二三代壳也用得到的原理和技术
