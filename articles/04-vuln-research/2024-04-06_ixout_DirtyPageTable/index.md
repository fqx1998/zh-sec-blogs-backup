---
title: DirtyPageTable
author: ixout
blog_name: ixout's blog
blog_url: https://ixout.github.io/
source_url: https://ixout.github.io/posts/29003
published_at: '2024-04-06'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- pwn
- dirtypagetable
summary: magic
license: 版权归原作者所有
content_hash: sha256:5ff4a61286f494da4d8b63681144089cff76d06ec5b22e499d502a59b8747871
---

> **原文标题**：DirtyPageTable
> **作者 / 博客**：ixout（[ixout's blog](https://ixout.github.io/)）
> **原文链接**：<https://ixout.github.io/posts/29003>
> **发布日期**：2024-04-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Original blog:[Dirty_Pagetable (yanglingxi1993.github.io)](https://yanglingxi1993.github.io/dirty_pagetable/dirty_pagetable.html)

做一些记录

# How DirtyPageTable Works

先简单过一遍DirtyPageTable的流程,以最常见的UAF为例

1. 获得一个UAF obj,将其释放回到slab中,并将slab中所有其他的obj全部释放,这样该slab就变成了空slab,

   从而回到伙伴系统中
2. 大量分配用户页表,使得用户页表占用victim slab
3. 构造用于操作页表条目 (PTE) 的原语
4. 修改PTE,使得将该PTE的物理内存变为内核代码/数据的物理内存,例如我们可以修改setresuid(),setresgid()等函数对是否具有调用权限的判别
5. getroot

   ```c
   setresuid(0, 0, 0);
   setresgid(0, 0, 0);
   system("/bin/sh");
   ```

这就是整个DiryPageTable的工作流程了,原理并不复杂,和USMA非常相似

需要解决的问题有两个:

1. 如何得到UAF,并且获得操作页表条目的能力
2. 如何得到目标地址的物理内存地址

利用手法提出者给了我们三种示范

# DPT with CVE-2023-21400
