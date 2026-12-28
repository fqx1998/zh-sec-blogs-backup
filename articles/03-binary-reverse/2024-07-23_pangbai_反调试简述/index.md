---
title: 反调试简述
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/CTF/Reverse/antidebug
published_at: '2024-07-23'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 汇编
- Re
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:e97c949d8615d5b689a55fffb84a906e53d1b24a7c6f8e65a10e0cd9a83e4b59
---

> **原文标题**：反调试简述
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/CTF/Reverse/antidebug>
> **发布日期**：2024-07-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

基本反调试鉴定

- Ntdll.dl 的 NtQueryInformationProcess
- NTGlobalFlag
- IsDebuggerPresent
- TLS 回调

介绍文章地址

[汇编](/tags/%E6%B1%87%E7%BC%96/)
 [Re](/tags/Re/)
