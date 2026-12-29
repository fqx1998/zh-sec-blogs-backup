---
title: 第一章：内核基石 —— 裸机环境与初始输出
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/operating-system/chapter-1
published_at: '2026-02-07'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 本章，我们带你走出舒适区，告别操作系统提供的标准库支持，直面
license: 版权归原作者所有
content_hash: sha256:ccf862bdf0729feadea518db338de6c9582ea0a6e3bd0d2fdebe7bbfc006f16e
---

> **原文标题**：第一章：内核基石 —— 裸机环境与初始输出
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/operating-system/chapter-1>
> **发布日期**：2026-02-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/2/7小于 1 分钟操作系统

---

本章，我们带你走出舒适区，告别操作系统提供的标准库支持，直面"裸机"冰冷的硬件交互。

- 核心任务：创建一个独立式可执行程序，作为能在硬件上直接运行的最基础内核雏形。随后，将其扩展为一个能向屏幕打印信息的最小化64位内核。

## 目录

- [第一幕：从抛弃标准库开始](/study/operating-system/chapter-1/remove-std.html)
- [第二幕：IDT——为中断搭建舞台](/study/operating-system/chapter-1/%E7%AC%AC%E4%BA%8C%E5%B9%95-IDT.html)
- [第三幕：中断处理——当 CPU 求救时](/study/operating-system/chapter-1/%E7%AC%AC%E4%B8%89%E5%B9%95-%E4%B8%AD%E6%96%AD%E5%A4%84%E7%90%86.html)
- [第四幕：帧缓冲控制台——让内核开口说话](/study/operating-system/chapter-1/%E7%AC%AC%E5%9B%9B%E5%B9%95-%E5%B8%A7%E7%BC%93%E5%86%B2%E6%8E%A7%E5%88%B6%E5%8F%B0.html)

最近更新: 2026/5/9 08:34

贡献者: sunsi

[下一页

第二章：内存管理](/study/operating-system/chapter-2/)
