---
title: moectf2023 - int overflow
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2023/09/24/IntOverflow
published_at: '2023-09-24'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- pwn
- noob
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:fc0e76657b4ad493cc1c2b464030b9c8947d0dc0b88976d840cc0cae10400119
---

> **原文标题**：moectf2023 - int overflow
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2023/09/24/IntOverflow>
> **发布日期**：2023-09-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 文件分析

下载`int_overflow`, 保护全开
~~ghidra分析为??位程序~~

## 解题思路

经过分析，没有漏洞可钻，自然也就没必要知道是几位的程序了

这道题突破口在于输入long long数值，溢出int
在vuln里指出，要输入-114514(~~好臭的数字~~)，但不能带-号
ghidra直接大方给出：4294852782

nc连接，输入该数即拿到flag

Done.
