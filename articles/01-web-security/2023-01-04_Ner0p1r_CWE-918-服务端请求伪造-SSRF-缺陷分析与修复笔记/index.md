---
title: 【CWE-918】服务端请求伪造（SSRF）缺陷分析与修复笔记
author: Ner0p1r
blog_name: Ner0p1r's Blog
blog_url: https://iloli.moe/
source_url: https://iloli.moe/posts/xinhu-oa-ssrf-disclosure-and-remediation
published_at: '2023-01-04'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Vulnerability
- Notes
- Ner0p1r
- IceCliffs
- iloli.moe
summary: 【CWE-918】服务端请求伪造（SSRF）缺陷分析与修复笔记 — 受控加密技术归档文档，需授权口令核验后查阅。
license: 版权归原作者所有
content_hash: sha256:c6cece0b98758febb3d9b15e1782b0b5377db4a21c5db30b0216a79abbfc218b
---

> **原文标题**：【CWE-918】服务端请求伪造（SSRF）缺陷分析与修复笔记
> **作者 / 博客**：Ner0p1r（[Ner0p1r's Blog](https://iloli.moe/)）
> **原文链接**：<https://iloli.moe/posts/xinhu-oa-ssrf-disclosure-and-remediation>
> **发布日期**：2023-01-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Notes](/categories/Notes/)

Ner0p1r

2023-01-04

[Vulnerability](/tags/Vulnerability/)

请输入访问口令

核验口令并解密

[上一篇： 【CWE-285】访问控制失效与越权读取缺陷分析与修复笔记](/posts/newscms-broken-access-control-remediation/ "【CWE-285】访问控制失效与越权读取缺陷分析与修复笔记")   [下一篇：  2022 黑盾杯网络安全竞赛复盘](/posts/2022-heidun-cup-review/ "2022 黑盾杯网络安全竞赛复盘")

### Support via Solana / WeChat

Solana

Solana Pay

WeChat
