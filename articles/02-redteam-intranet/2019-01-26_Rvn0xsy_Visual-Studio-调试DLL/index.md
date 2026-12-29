---
title: Visual Studio 调试DLL
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2019-01-26/2
published_at: '2019-01-26'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 内网渗透
summary: 首先这是DLL项目，找到调试选项： 调用rundll32 来调试： 这样就可以进行调试了。
license: 版权归原作者所有
content_hash: sha256:51694e60ee28ff1ac942875f7ee1f27656262c7d7a52bdadbddcb46571fa1af1
---

> **原文标题**：Visual Studio 调试DLL
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2019-01-26/2>
> **发布日期**：2019-01-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2019.01.26·
倾旋

[![2019-01-26-18-26-19](./images/01.webp)](https://images.payloads.online/4b0d4868-4f5f-11ec-b255-00d861bf4abb.png)

首先这是DLL项目，找到调试选项：

[![2019-01-26-18-30-06](./images/02.webp)](https://images.payloads.online/4b56af1c-4f5f-11ec-bf14-00d861bf4abb.png)

调用rundll32 来调试：

[![2019-01-26-18-30-47](./images/03.webp)](https://images.payloads.online/4b915360-4f5f-11ec-ab27-00d861bf4abb.png)

这样就可以进行调试了。

[←BMP位图隐写](https://payloads.online/archivers/2019-01-31/1/)[Windows 2019 Bypass (UAC、Defender) to Metasploit→](https://payloads.online/archivers/2019-01-26/1/)
