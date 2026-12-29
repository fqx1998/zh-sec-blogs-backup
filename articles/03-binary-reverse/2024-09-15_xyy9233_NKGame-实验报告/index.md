---
title: NKGame 实验报告
author: xyy9233
blog_name: 求知欲，好奇心，勇毅前行
blog_url: https://xyy9233.github.io/
source_url: https://xyy9233.github.io/2024/09/15/nkgame
published_at: '2024-09-15'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- NKGame 实验报告
- 求知欲
- 好奇心
- 勇毅前行
summary: NKgame reverse实验步骤 逆向分析game.exe二进制代码的主要逻辑结构和重要数据。 1）查找主要函数和流程：使用反汇编工具打开game.exe，查找程序的入口点，然后分析主要函数和流程。 先扔DIE—— 扔IDA
license: 版权归原作者所有
content_hash: sha256:bb8deeba6e88bc824061309b8d6a3f027809aac3d5b3b6d7934f558f901f9e3a
---

> **原文标题**：NKGame 实验报告
> **作者 / 博客**：xyy9233（[求知欲，好奇心，勇毅前行](https://xyy9233.github.io/)）
> **原文链接**：<https://xyy9233.github.io/2024/09/15/nkgame>
> **发布日期**：2024-09-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

上一篇

[![DEFCON quals | Rev ncHEVjuw.txt](./images/01.webp)

 DEFCON quals | Rev ncHEVjuw.txt](/2024/09/15/defconquals-rev-nchevjuw/)

2024-09-15  W3nL0u

[Reverse Golly DEFCON](/tags/Reverse-Golly-DEFCON/)

下一篇

[![羊城杯2024 | Reverse_docCrack](./images/01.webp)

 羊城杯2024 | Reverse_docCrack](/2024/09/04/yang-cheng-bei-2024-reverse/)

2024-09-04  W3nL0u

[OJ](/tags/OJ/)
