---
title: moectf2023 - fd
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2023/09/23/fd
published_at: '2023-09-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- pwn
- noob
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:6e0d83e9765e6bb628a4f4d883b005940b13275745a0672d5751c199be8e2d55
---

> **原文标题**：moectf2023 - fd
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2023/09/23/fd>
> **发布日期**：2023-09-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 文件分析

下载`fd`, 保护全开
~~ghidra分析为??位程序~~

## 解题思路

经过分析，没有漏洞可钻，自然也就没必要知道是几位的程序了

这道题突破口在于输入匹配的File Discriptor，直接拿到flag
测试可知，第一次打开文件，fd永远是3
由于`fd`被关闭，只要计算`new_fd`即可

## EXPLOIT

```iseeu
print(3 << 2 | 666)
```

nc连接，输入该数即拿到flag

Done.
