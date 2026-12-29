---
title: OTTO智能轮椅（传感器课设）
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/misc/otto
published_at: '2026-05-11'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags: []
summary: Omnidirectional Tracking Telemonitoring Orthosis —— 全向追踪与远程监护矫形轮椅。2026年上半年传感器原理课设，从 PCB 到固件到服务端的全栈实践。 轮椅端：ESP32-S3
  + ATGM336H GPS + LoRa 发射 接收端：DX-LR22-433T22D...
license: 版权归原作者所有
content_hash: sha256:38bc85895578fd0ca1201180bb0f5c0205aca7634ee2f9a5676014c4f3e6bfef
---

> **原文标题**：OTTO智能轮椅（传感器课设）
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/misc/otto>
> **发布日期**：2026-05-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/11小于 1 分钟传感器原理RustLinux

---

Omnidirectional Tracking Telemonitoring Orthosis —— 全向追踪与远程监护矫形轮椅。2026年上半年传感器原理课设，从 PCB 到固件到服务端的全栈实践。

- 轮椅端：ESP32-S3 + ATGM336H GPS + LoRa 发射
- 接收端：DX-LR22-433T22D LoRa 模块 + TTL 串口适配器 → /dev/ttyUSB0
- 服务端：Rust (axum + tokio) 串口读取 → NMEA 解析 → SQLite → SSE → Web 地图实时展示
- 部署：Dell Wyse 5070 瘦客户端，Arch Linux 最小系统

## 目录

- [项目概述与模块清单](/study/misc/otto/%E7%AC%AC1%E5%B9%95-%E9%A1%B9%E7%9B%AE%E6%A6%82%E8%BF%B0.html)
- [服务端技术栈与踩坑记录](/study/misc/otto/%E7%AC%AC2%E5%B9%95-%E6%9C%8D%E5%8A%A1%E7%AB%AF%E6%8A%80%E6%9C%AF%E6%A0%88%E4%B8%8E%E8%B8%A9%E5%9D%91.html)
- [副板固件实现（STM32F103C8 + stm32f1xx-hal）](/study/misc/otto/%E7%AC%AC3%E5%B9%95-%E5%89%AF%E6%9D%BF%E5%9B%BA%E4%BB%B6%E5%AE%9E%E7%8E%B0.html)
- [WGS84 坐标转 GCJ-02 火星坐标系](/study/misc/otto/%E7%AC%AC4%E5%B9%95-WGS84%E8%BD%AC%E7%81%AB%E6%98%9F%E5%9D%90%E6%A0%87%E7%B3%BB.html)

最近更新: 2026/5/18 09:49

贡献者: sunsi

[下一页

手写一个 Brainfuck 虚拟机](/study/misc/brainfuck-vm.html)
