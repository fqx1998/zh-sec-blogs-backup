---
title: l3akCTF
author: A1ic3
blog_name: A1ic3's House
blog_url: https://alic3-myth.github.io/
source_url: https://alic3-myth.github.io/posts/cf46.html
published_at: '2025-07-12'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Every adventure requires a first setups
license: 版权归原作者所有
content_hash: sha256:4bc935899e1d95420e0c110f2339df5fa794d8ce5e17f98187101898f5b14275
---

> **原文标题**：l3akCTF
> **作者 / 博客**：A1ic3（[A1ic3's House](https://alic3-myth.github.io/)）
> **原文链接**：<https://alic3-myth.github.io/posts/cf46.html>
> **发布日期**：2025-07-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[上一篇

L3HCTF-2025

EzECDSA 题面： 123456789101112131415161718192021222324252627282930313233343536373839404142434445464748import hashlibimport randomfrom ecdsa import NIST256p, SigningKeyclass FlawedNonceGenerator: def __init__(self, n): self.n = n self.a = random.randrange(1, n) self.b = random.randrange(1, n) self.c = random.randrange(1, n) self.last_k = random.randrange(1, n) print(f'a,b,c = {self.a,self.b,self.c}') def generate_nonce(self): ...](/posts/e2e4.html "L3HCTF-2025")[下一篇

初识内网渗透

内网渗透，大概理解为对目标服务器所在的内网进行渗透，而往往最终目标就是获取域控权限。 Linux内网渗透 信息收集 获取内核，操作系统和设备的信息 版本信息： uname -a 所有版本 uname -r 内核版本信息 uname -n 系统主机名称 uname -m Linux内核框架 Linux：表示操作系统内核名称 kali：主机名(hostname)，这是这台机器在网络中的名称 6.12.20-amd64：内核版本号 #63-Ubuntu SMP PREEMPT_DYNAMIC Tue Apr 15 19:04:15 UTC 2025： #1：表示这是该内核构建的第 1 次编译 SMP：支持对称多处理（Symmetric Multi-Processing） PREEMPT_DYNAMIC：表示内核启用了动态抢占支持，适合桌面或低延迟场景 后面是编译时间：2025年4月15日 19:04:15 UTC Kali 6.12.20-1kali1 (2025-03-26)： 表示这是由 Kali 官方打包的定制内核。 6....](/posts/6738.html "初识内网渗透")

![avatar](./images/01.webp)

A1ic3

Every adventure requires a first setups

[文章

8](/archives/)[标签

0](/tags/)[分类

0](/categories/)

[Follow Me](https://github.com/xxxxxx)

公告

This is my Blog

最新文章

[滑动窗口](/posts/ecef.html "滑动窗口")2025-07-28

[NepCTF 2025](/posts/412.html "NepCTF 2025")2025-07-28

[L3HCTF-2025](/posts/e2e4.html "L3HCTF-2025")2025-07-17

[l3akCTF](/posts/cf46.html "l3akCTF")2025-07-13

[初识内网渗透](/posts/6738.html "初识内网渗透")2025-07-12
