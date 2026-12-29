---
title: 第二章：内存管理
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/operating-system/chapter-2
published_at: '2026-05-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 本章，我们将实现操作系统的核心功能之一——内存管理，以便之后各个进程使用。 核心任务：实现一个简单的操作系统内存管理器。
license: 版权归原作者所有
content_hash: sha256:fe7f34e8a15990f547535dd6a1817570197331762ff4c0f29f689f8d34aacabc
---

> **原文标题**：第二章：内存管理
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/operating-system/chapter-2>
> **发布日期**：2026-05-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/6小于 1 分钟操作系统

---

本章，我们将实现操作系统的核心功能之一——内存管理，以便之后各个进程使用。

- 核心任务：实现一个简单的操作系统内存管理器。

## 目录

- [第一幕：物理内存管理——把内存切成整齐的页](/study/operating-system/chapter-2/%E7%AC%AC%E4%B8%80%E5%B9%95-%E7%89%A9%E7%90%86%E5%86%85%E5%AD%98%E7%AE%A1%E7%90%86.html)
- [第二幕：虚拟内存管理——编织地址空间的幻象](/study/operating-system/chapter-2/%E7%AC%AC%E4%BA%8C%E5%B9%95-%E8%99%9A%E6%8B%9F%E5%86%85%E5%AD%98%E7%AE%A1%E7%90%86.html)

最近更新: 2026/5/31 13:41

贡献者: sunsi,Claude Sonnet 4.6

[上一页

第一章：内核基石 —— 裸机环境与初始输出](/study/operating-system/chapter-1/)[下一页

第零章：引导的魔法 —— 从通电到第一个字节](/study/operating-system/chapter-0/)
