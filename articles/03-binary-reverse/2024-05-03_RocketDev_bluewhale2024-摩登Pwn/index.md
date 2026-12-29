---
title: bluewhale2024 - 摩登Pwn
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2024/05/03/hello
published_at: '2024-05-03'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- pwn
- gui pwn
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:d2876740e333df658e9f828f1be24833e95777e54f2864b36b88c14d932b8d42
---

> **原文标题**：bluewhale2024 - 摩登Pwn
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2024/05/03/hello>
> **发布日期**：2024-05-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 都什么年代了还在打传统Pwn
> 试试现代的酷炫GUI Pwn！
> 将nc换成您的vnc客户端
> 如果不知道用啥，这里有个[TightVNC](https://www.tightvnc.com/)

## 文件属性

| 属性 | 值 |
| --- | --- |
| Arch | x64 |
| RELRO | Partial |
| Canary | off |
| NX | on |
| PIE | off |
| strip | no |

## 解题思路

一道gtk程序，使用vnc连接，观察代码可以在`show_result`函数中发现通过`strtoul`，
我们的输入的在删除-号后被转换成整数

由于存储数据的结构是int，那么只要输入一个大数使符号位为1即可变为负数，拿到flag

## EXPLOIT

```iseeu
print((1 << 32) - 1)
# 输入到输入框中
```

![success](./images/01.webp)
