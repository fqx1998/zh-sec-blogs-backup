---
title: 禅道最新版漏洞挖掘之实战应用(密文保护)
author: Mochazz
blog_name: 七月火 | Mochazz's blog
blog_url: https://mochazz.github.io/
source_url: https://mochazz.github.io/2020/04/10/%E7%A6%85%E9%81%93%E6%9C%80%E6%96%B0%E7%89%88%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E4%B9%8B%E5%AE%9E%E6%88%98%E5%BA%94%E7%94%A8
published_at: '2020-04-10'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- 禅道PMS
summary: 禅道最新版漏洞挖掘之实战应用(密文保护)
license: 版权归原作者所有
content_hash: sha256:49320fcc96a6c4ad4d49b7e256b2dcec25b278ad00d38c1b1425736b1ea2342e
---

> **原文标题**：禅道最新版漏洞挖掘之实战应用(密文保护)
> **作者 / 博客**：Mochazz（[七月火 | Mochazz's blog](https://mochazz.github.io/)）
> **原文链接**：<https://mochazz.github.io/2020/04/10/%E7%A6%85%E9%81%93%E6%9C%80%E6%96%B0%E7%89%88%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E4%B9%8B%E5%AE%9E%E6%88%98%E5%BA%94%E7%94%A8>
> **发布日期**：2020-04-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

This post is encryped.

Incorrect Password!

No content to display!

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
