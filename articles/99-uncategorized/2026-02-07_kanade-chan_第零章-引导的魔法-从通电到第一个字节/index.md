---
title: 第零章：引导的魔法 —— 从通电到第一个字节
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/operating-system/chapter-0
published_at: '2026-02-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 当按下电源键，电流涌入芯片的瞬间，世界并非就此点亮。处理器从物理的虚空中醒来，执行着刻在硅晶深处的最初指令。它没有文件系统，没有内存管理，甚至没有“程序”的概念——只有一条被写死的寻路任务：在绝对的黑暗中，找到那第一个512字节的光亮，并盲从地跳入其中。
  这，便是引导的魔法。一场在操作系统存在之前就必须完成的古老仪式。...
license: 版权归原作者所有
content_hash: sha256:64077f933c488cd5492c7bcb7edb9c38090be2361f5bc6252e586add45153de6
---

> **原文标题**：第零章：引导的魔法 —— 从通电到第一个字节
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/operating-system/chapter-0>
> **发布日期**：2026-02-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/2/7大约 1 分钟操作系统

---

当按下电源键，电流涌入芯片的瞬间，世界并非就此点亮。处理器从物理的虚空中醒来，执行着刻在硅晶深处的最初指令。它没有文件系统，没有内存管理，甚至没有“程序”的概念——只有一条被写死的寻路任务：在绝对的黑暗中，找到那第一个512字节的光亮，并盲从地跳入其中。

这，便是引导的魔法。一场在操作系统存在之前就必须完成的古老仪式。本章，我们将亲历这段神秘旅程：从CPU的复位向量，到BIOS的自检，最终解读那被称为主引导记录（MBR） 的、承载着一切开始的 “创世字节”。

受限于当今技术，这里我们就不再展开讲述从上电到bios自检完成，然后读入MBR的详细步骤了。我们直接采用[limine](https://github.com/limine-bootloader/limine)来简化我们操作系统的启动。

在本章结束时，你将会得到：一个打印彩色画面的最基础的“内核”框架。

## 目录

- [第零幕：启程——准备环境](/study/operating-system/chapter-0/prepare.html)
- [第一幕：冰冷启动](/study/operating-system/chapter-0/begin.html)
- [第二幕：Limine的魔法](/study/operating-system/chapter-0/Limine.html)

最近更新: 2026/5/31 13:41

贡献者: sunsi,Claude Sonnet 4.6

[上一页

第二章：内存管理](/study/operating-system/chapter-2/)
