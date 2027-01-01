---
title: 仿金蝶V8进销存系统漏洞挖掘(密文保护)
author: Mochazz
blog_name: 七月火 | Mochazz's blog
blog_url: https://mochazz.github.io/
source_url: https://mochazz.github.io/2020/02/11/%E4%BB%BF%E9%87%91%E8%9D%B6V8%E8%BF%9B%E9%94%80%E5%AD%98%E7%B3%BB%E7%BB%9F%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98
published_at: '2020-02-11'
archived_at: '2027-01-02'
category: 04-vuln-research
tags:
- 仿金蝶V8
summary: 仿金蝶V8进销存系统漏洞挖掘(密文保护)
license: 版权归原作者所有
content_hash: sha256:22b48285da02dae3626080b97d53ee4f17430bdab94d536f357dacd377cad44f
---

> **原文标题**：仿金蝶V8进销存系统漏洞挖掘(密文保护)
> **作者 / 博客**：Mochazz（[七月火 | Mochazz's blog](https://mochazz.github.io/)）
> **原文链接**：<https://mochazz.github.io/2020/02/11/%E4%BB%BF%E9%87%91%E8%9D%B6V8%E8%BF%9B%E9%94%80%E5%AD%98%E7%B3%BB%E7%BB%9F%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98>
> **发布日期**：2020-02-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

This post is encryped.

Incorrect Password!

No content to display!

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
