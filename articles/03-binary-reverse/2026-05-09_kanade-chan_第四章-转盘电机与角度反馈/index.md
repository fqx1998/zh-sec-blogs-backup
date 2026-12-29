---
title: 第四章：转盘电机与角度反馈
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/embedding-dev/as5600
published_at: '2026-05-09'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 播放器只出声还不够——真正的唱片机会转。这一章搞定“转盘”：AS5600 磁编码器负责感知角度，TIM1 输出三路正弦 PWM 驱动无刷电机。 电机控制是纯开环的：没有电流传感器，软件按电角速度推算三相电压相位。简单，但够用。
license: 版权归原作者所有
content_hash: sha256:5ba5321fdc82351e33ceb06f56d406be8ba5c61d053bfaa74cf8056260f34b75
---

> **原文标题**：第四章：转盘电机与角度反馈
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/embedding-dev/as5600>
> **发布日期**：2026-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/9小于 1 分钟嵌入式开发STM32AS5600

---

播放器只出声还不够——真正的唱片机会转。这一章搞定“转盘”：AS5600 磁编码器负责感知角度，TIM1 输出三路正弦 PWM 驱动无刷电机。

电机控制是纯开环的：没有电流传感器，软件按电角速度推算三相电压相位。简单，但够用。

## 目录

- [第一幕：I2C通信与角度读取](/study/embedding-dev/as5600/%E7%AC%AC%E4%B8%80%E5%B9%95-I2C%E9%80%9A%E4%BF%A1%E4%B8%8E%E8%A7%92%E5%BA%A6%E8%AF%BB%E5%8F%96.html)
- [第二幕：TIM1三相PWM与开环电机](/study/embedding-dev/as5600/%E7%AC%AC%E4%BA%8C%E5%B9%95-TIM1%E4%B8%89%E7%9B%B8PWM%E4%B8%8E%E5%BC%80%E7%8E%AF%E7%94%B5%E6%9C%BA.html)

最近更新: 2026/8/4 15:32

贡献者: sunsi

[上一页

第三章：SPI与VS1053——让硅片唱歌](/study/embedding-dev/vs1053/)[下一页

第五章：整合——把模块变成播放器](/study/embedding-dev/integrate/)
