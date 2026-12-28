---
title: '# 系统架构'
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/CTF/Reverse/stm32
published_at: '2024-10-10'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 汇编
- Re
- STM32
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:f62f8693b7b004c020ea42a3f424ed0dc21fb6ec6febf503d83eae804a749d6f
---

> **原文标题**：# 系统架构
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/CTF/Reverse/stm32>
> **发布日期**：2024-10-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

stm32 固件逆向

# 系统架构

stm32 基于 ARM 公司设计的 Cortex-M 系列芯片

# stm32 的存储器映射

作为一块 32 位芯片，stm32 把其拥有的 4GB 地址空间里分配为几大，
详细分配大概是这样

- 0x00000000 ~ 0x1FFFFFFF (代码块) 512MB
- 0x20000000 ~ 0x3FFFFFFF (SRAM 内存) 512MB
- 0x40000000 ~ 0x5FFFFFFF (片上外设) 512MB
- 0x60000000 ~ 0xFFFFFFFF (拓展 RAM 和一些其他的东西)
  对于 M3 系列芯片代码块里作为可编程部分 (给 flash 的) 一般只有 0x08000000~0x0807FFFF (512KB)
  对于 M4 系列的则为 0x08000000~0x081FFFFF（2MB）
  其他 M 系列也大同小异

[汇编](/tags/%E6%B1%87%E7%BC%96/)
 [Re](/tags/Re/)
 [STM32](/tags/STM32/)
