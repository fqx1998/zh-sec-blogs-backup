---
title: moectf2023 - uninitialized key
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2023/09/23/uninitialized_key
published_at: '2023-09-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- pwn
- noob
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:6c583d0b22ffadc24e9015637b1dda8828403c9a0a109830ac95bd428c35b80a
---

> **原文标题**：moectf2023 - uninitialized key
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2023/09/23/uninitialized_key>
> **发布日期**：2023-09-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 文件分析

下载`uninitialized_key`, 保护全开
ghidra分析为64位程序

## 解题思路

该程序存在两个重要函数：`get_name`和`get_key`
在后者中，只要key==114514 ~~怎么又是这么臭的数字~~ ，就可以cat flag，但是%5d的截断使输入该数成为不可能
在前者中，数字输入没有限制，通过gdb调试发现，第一次输入数字后会push到esp上
只要第二次输入时输入无效输入，就可以保留esp的值在`key`上

## EXPLOIT

nc localhost 37713
*114514*
*asdfasdf*

斜体代表输入，正体代表命令

Done.
