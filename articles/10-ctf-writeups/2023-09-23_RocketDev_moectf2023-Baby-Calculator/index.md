---
title: moectf2023 - Baby Calculator
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2023/09/23/BabyCalculator
published_at: '2023-09-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- pwn
- noob
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:2b12f5293a1d1c0e874225ce2964b4ab7c81bb9e8d0d4f00ac38ec22f3d22a43
---

> **原文标题**：moectf2023 - Baby Calculator
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2023/09/23/BabyCalculator>
> **发布日期**：2023-09-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 文件分析

没有文件

## EXPLOIT

nc直连，发现要检查100道加法题的正确与否
~~直接算不就行了，100道题罢了~~

```iseeu
from pwn import *
sh = remote("localhost", 39679)

for _ in range(100):
    sh.recvuntil(b'nd:') # skip
    sh.recvline() # skip
    eq = sh.recvline().decode() # e.g. b'9+37=45\n'
    eq = eq.split('+')
    eq.extend(eq[1].split('='))
    if int(eq[0]) + int(eq[2]) == int(eq[3]): # int("45\n") == 45
        sh.sendline(b'BlackBird')
    else:
        sh.sendline(b'WingS')

sh.interactive()
```

直接拿到flag
就是连接有时间限制，不能长时间挂着

Done.
