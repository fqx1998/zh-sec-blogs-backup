---
title: 禅道最新版漏洞挖掘之越权getshell(密文保护)
author: Mochazz
blog_name: 七月火 | Mochazz's blog
blog_url: https://mochazz.github.io/
source_url: https://mochazz.github.io/2020/04/08/%E7%A6%85%E9%81%93%E6%9C%80%E6%96%B0%E7%89%88%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E4%B9%8B%E8%B6%8A%E6%9D%83getshell
published_at: '2020-04-08'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- 禅道PMS
summary: 禅道最新版漏洞挖掘之越权getshell(密文保护)
license: 版权归原作者所有
content_hash: sha256:682abd0587b273cd81764a7d9d6414a933943211a4940d30e8c07cd332a87a40
---

> **原文标题**：禅道最新版漏洞挖掘之越权getshell(密文保护)
> **作者 / 博客**：Mochazz（[七月火 | Mochazz's blog](https://mochazz.github.io/)）
> **原文链接**：<https://mochazz.github.io/2020/04/08/%E7%A6%85%E9%81%93%E6%9C%80%E6%96%B0%E7%89%88%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E4%B9%8B%E8%B6%8A%E6%9D%83getshell>
> **发布日期**：2020-04-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

This post is encryped.

Incorrect Password!

No content to display!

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
