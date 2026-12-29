---
title: 新的开始
author: 0xA1pha
blog_name: 0xA1pha's space
blog_url: https://www.0xa.tech/
source_url: https://www.0xa.tech/p/hello-world
published_at: '2026-01-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 云
summary: 建站小记
license: 版权归原作者所有
content_hash: sha256:eea0b2113d047fc5f0b9a482ebea2f8925fb9619ee1b0791dac19a2b962c2199
---

> **原文标题**：新的开始
> **作者 / 博客**：0xA1pha（[0xA1pha's space](https://www.0xa.tech/)）
> **原文链接**：<https://www.0xa.tech/p/hello-world>
> **发布日期**：2026-01-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年开始了。回顾过去这一年，也是蛮精彩的，可以说是大学4年里面成长最迅速的一年了。似乎我也应该学习大佬们整理自己的工作学习成果，一方面是分享，一方面也是对自己的鞭策。

之前零散写过几次博客，但是一直没有精力去投入，于是之前的东西也由于服务器过期而没空迁移付之一炬了。当然，现在看来，萌新时期写的那些东西已经根本不够看了，且以前的技术栈写文章、发文章过于麻烦，懒是原罪。

本次重构，采用github workflow作为构建平台，使用微软大战代码连接github codespace开发，构建产物采用github pages + edgeone pages分发，同时采用edgeone的免费cdn进行全球加速和SSL。这套无服务器方案，既吊打之前需要各种维护的有服务器方案，也吊打大善人cloudflare聊胜于无的中国大陆业务。实测发现edgeone甚至有KV和云函数这些，基本上和cf的差不多。似乎可以用来部署一些有趣的复杂服务，以后有空再来研究吧。
