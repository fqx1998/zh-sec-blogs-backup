---
title: AmiaaaZ's Site | Joern学习笔记
author: amiaaaz
blog_name: AmiaaaZ's Site
blog_url: https://amiaaaz.github.io/
source_url: https://amiaaaz.github.io/2023/07/23/joern-study-notes
published_at: '2023-07-23'
archived_at: '2027-01-02'
category: 05-code-audit
tags:
- Joern
summary: 更新中，博客存在更新延迟 Joern和CodeQL类似，都是静态代码分析类的工具 支持多种语言，但Joern不需要在执行查询前对项目进行编译，语法基于Scala 不会有CodeQL那么难懂的谓词，更特色的是Joern在分析代码时使用的是CPG(Code
  Property Graph)，看起来不错的样子 于是正式入坑Jo...
license: 版权归原作者所有
content_hash: sha256:ee822fc48deb8bd9213ca4923866c0350a5bff6c770cd25b197beff91a26a135
---

> **原文标题**：AmiaaaZ's Site | Joern学习笔记
> **作者 / 博客**：amiaaaz（[AmiaaaZ's Site](https://amiaaaz.github.io/)）
> **原文链接**：<https://amiaaaz.github.io/2023/07/23/joern-study-notes>
> **发布日期**：2023-07-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*更新中，博客存在更新延迟

---

Joern和CodeQL类似，都是静态代码分析类的工具 支持多种语言，但Joern不需要在执行查询前对项目进行编译，语法基于Scala 不会有CodeQL那么难懂的谓词，更特色的是Joern在分析代码时使用的是CPG(Code Property Graph)，看起来不错的样子 于是正式入坑Joern！
