---
title: 山河SHCTF 2024-Web-Week 1
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/shan-he-shctf-2024-web-week-1
published_at: '2024-10-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Web
- WriteUp
- 山河CTF
summary: 单身十八年的手速 要点击520次（肯定不可能点击的 F12网络抓包，发现game.js 打开game.js发现判定条件 ! /uploads/article imports/shan he shctf 2024 web week
  1/1788675587293 3847fc62 f139 4ca0 ba31 1ca75
license: 版权归原作者所有
content_hash: sha256:44d0bfe0b9f04107c31a3791a7b92d5218dbf5c8e9f6f659b16daf5fb27b9db3
---

> **原文标题**：山河SHCTF 2024-Web-Week 1
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/shan-he-shctf-2024-web-week-1>
> **发布日期**：2024-10-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 单身十八年的手速

- 要点击520次（肯定不可能点击的
- F12网络抓包，发现game.js
- 打开game.js发现判定条件

![](./images/01.png)

- Base64解码得到SHCTF{2506fbe3-0f22-4ad3-82f4-14a2f5b04802}
