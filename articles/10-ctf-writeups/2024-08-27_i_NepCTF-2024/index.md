---
title: NepCTF 2024
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/08/nepctf-2024
published_at: '2024-08-27'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 目前仅做记录，题目都挺有意思，后面复现，最近忙 bard 1 solve Do you like poetry? If you can understand my poetry, I’ll give you what you
  want! Tcache 0 solve I have a T(table), I have...
license: 版权归原作者所有
content_hash: sha256:5276367eb3b25152ca8e18199277da63cd8d9a70715ec92ed06d3feb4dd1d0d8
---

> **原文标题**：NepCTF 2024
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/08/nepctf-2024>
> **发布日期**：2024-08-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

August 27, 2024

1 min read

目录

目前仅做记录，题目都挺有意思，后面复现，最近忙

## bard

> 1 solve

### Do you like poetry? If you can understand my poetry, I’ll give you what you want!

---

## Tcache

> 0 solve

### I have a T(table), I have a cache(simulation).en~ Tcache. (本题不建议多开交互，可能会出现灵异bug)

---

## collisions

> 0 solve

### 碰碰碰碰碰碰碰碰……

---

## tickshock

> 0 solve

### tick tock~shock it (本题不建议多开交互，可能会出现灵异bug)

### tickshock 源码与 docker 内有部分回显差异，修改如下（shock.py文件已同步更新）：

未改变题目逻辑，建议使用 recvuntil 进行交互。 ** 对交互受到影响的师傅我们深感抱歉。**

本题考点类似时钟毛刺攻击，流程上需要逆向AES确定漏洞代码位置，动调确定shocktime

---

## ezRNG

> 1 solve

### 后门在哪里？

### 附件内容已更新

---

## ezRSA

> 5 solve

### Easy RSA, easy strategy. No need to brute force.

---
