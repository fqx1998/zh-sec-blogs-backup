---
title: 【CWE-79】存储型跨站脚本缺陷分析与修复笔记
author: Ner0p1r
blog_name: Ner0p1r's Blog
blog_url: https://iloli.moe/
source_url: https://iloli.moe/posts/newscms-stored-xss-remediation
published_at: '2023-08-28'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Vulnerability
- Notes
- Ner0p1r
- IceCliffs
- iloli.moe
summary: 【CWE-79】存储型跨站脚本缺陷分析与修复笔记 — 受控加密技术归档文档，需授权口令核验后查阅。
license: 版权归原作者所有
content_hash: sha256:ad6f95344f7120912afbf3bd7af6b76565e0199e4b56ffa54d0614b82008808d
---

> **原文标题**：【CWE-79】存储型跨站脚本缺陷分析与修复笔记
> **作者 / 博客**：Ner0p1r（[Ner0p1r's Blog](https://iloli.moe/)）
> **原文链接**：<https://iloli.moe/posts/newscms-stored-xss-remediation>
> **发布日期**：2023-08-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Notes](/categories/Notes/)

Ner0p1r

2023-08-28

[Vulnerability](/tags/Vulnerability/)

请输入访问口令

核验口令并解密

[上一篇： 给自己的博客写一个“毫无用处”的小插件](/posts/creating-a-useless-plugin-for-my-blog/ "给自己的博客写一个“毫无用处”的小插件")   [下一篇：  2023 CISCN 华东南赛区半决赛 Web 赛题复盘](/posts/2023-ciscn-southeast-china-semifinal-review/ "2023 CISCN 华东南赛区半决赛 Web 赛题复盘")

### Support via Solana / WeChat

Solana

Solana Pay

WeChat
