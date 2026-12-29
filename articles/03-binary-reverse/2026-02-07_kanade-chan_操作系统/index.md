---
title: 操作系统
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/operating-system
published_at: '2026-02-07'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 点一下鼠标，屏幕上就出东西，背后其实是操作系统在指挥 CPU、内存和外设。这门课我们从零写一个内核：引导、裸机输出、内存管理，一章一章来。 笔记按章节放，跟着敲代码是最好的学法。
license: 版权归原作者所有
content_hash: sha256:c2789b35a1302e8fe36e7a66525c3e9c2d410337cba7fbe23d3f82c016ceb807
---

> **原文标题**：操作系统
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/operating-system>
> **发布日期**：2026-02-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/2/7小于 1 分钟操作系统

---

点一下鼠标，屏幕上就出东西，背后其实是操作系统在指挥 CPU、内存和外设。这门课我们从零写一个内核：引导、裸机输出、内存管理，一章一章来。

笔记按章节放，跟着敲代码是最好的学法。

## 目录

- ### [第一章：内核基石 —— 裸机环境与初始输出](/study/operating-system/chapter-1/)

  - [第一幕：从抛弃标准库开始](/study/operating-system/chapter-1/remove-std.html)
  - [第二幕：IDT——为中断搭建舞台](/study/operating-system/chapter-1/%E7%AC%AC%E4%BA%8C%E5%B9%95-IDT.html)
  - [第三幕：中断处理——当 CPU 求救时](/study/operating-system/chapter-1/%E7%AC%AC%E4%B8%89%E5%B9%95-%E4%B8%AD%E6%96%AD%E5%A4%84%E7%90%86.html)
  - [第四幕：帧缓冲控制台——让内核开口说话](/study/operating-system/chapter-1/%E7%AC%AC%E5%9B%9B%E5%B9%95-%E5%B8%A7%E7%BC%93%E5%86%B2%E6%8E%A7%E5%88%B6%E5%8F%B0.html)
- ### [第二章：内存管理](/study/operating-system/chapter-2/)

  - [第一幕：物理内存管理——把内存切成整齐的页](/study/operating-system/chapter-2/%E7%AC%AC%E4%B8%80%E5%B9%95-%E7%89%A9%E7%90%86%E5%86%85%E5%AD%98%E7%AE%A1%E7%90%86.html)
  - [第二幕：虚拟内存管理——编织地址空间的幻象](/study/operating-system/chapter-2/%E7%AC%AC%E4%BA%8C%E5%B9%95-%E8%99%9A%E6%8B%9F%E5%86%85%E5%AD%98%E7%AE%A1%E7%90%86.html)
- ### [第零章：引导的魔法 —— 从通电到第一个字节](/study/operating-system/chapter-0/)

  - [第零幕：启程——准备环境](/study/operating-system/chapter-0/prepare.html)
  - [第一幕：冰冷启动](/study/operating-system/chapter-0/begin.html)
  - [第二幕：Limine的魔法](/study/operating-system/chapter-0/Limine.html)

最近更新: 2026/8/4 13:51

贡献者: sunsi

[上一页

数据结构](/study/data-structure/)[下一页

数学与密码学](/study/math/)
