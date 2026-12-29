---
title: 嵌入式开发
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/embedding-dev
published_at: '2026-04-25'
archived_at: '2026-12-29'
category: 08-mobile-iot
tags: []
summary: 如果说写操作系统是在抽象的内存空间中用指针变魔术，那么写嵌入式，就是真刀真枪地与物理世界的物理法则肉搏。 这一部分围绕《嵌入式系统原理及应用》课程设计展开：基于 STM32F407 的 WAV 音乐播放器。项目用 Rust no_std
  + Embassy 异步运行时写成，从 SD 卡读取 WAV 文件，交给 VS10...
license: 版权归原作者所有
content_hash: sha256:4d908743076ce9f1d7be3d5b5b003968773dc5800d02a219c3e8233652170950
---

> **原文标题**：嵌入式开发
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/embedding-dev>
> **发布日期**：2026-04-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/4/25大约 2 分钟嵌入式开发

---

如果说写操作系统是在抽象的内存空间中用指针变魔术，那么写嵌入式，就是真刀真枪地与物理世界的物理法则肉搏。

这一部分围绕《嵌入式系统原理及应用》课程设计展开：**基于 STM32F407 的 WAV 音乐播放器**。项目用 Rust `no_std` + Embassy 异步运行时写成，从 SD 卡读取 WAV 文件，交给 VS1053 硬件解码播放；ST7735 屏幕显示状态，四个按键控制播放，无刷电机带动一张“唱片”转盘，AS5600 磁编码器负责感知转盘的转动。

玩法比普通播放器多了点物理感：播放时转盘以 33.3 RPM 匀速旋转，手捏住转盘约 400 ms，音乐会暂停；暂停状态下手动转动转盘，一圈对应快进/快退 30 秒，松手 800 ms 后从定位的位置继续播放。

技术栈一句话：**Rust no_std + Embassy + embedded-sdmmc + mipidsi + embedded-graphics**。没有操作系统兜底，每一根引脚、每一个寄存器都是自己说了算。

本分区内容直接整理自课程设计源码 [STM32-IPod](https://github.com/kanaD3-Chan/STM32-IPod) 与设计报告，代码以仓库为准。

##

| 模块 | 型号/接口 | 作用 |
| --- | --- | --- |
| 主控 | STM32F407ZGT6，168 MHz | 跑 Embassy，管全部外设 |
| SD 卡 | SDIO 4-bit + FAT32 | 存放 WAV 音频文件 |
| 音频解码 | VS1053（SPI2 + SCI/SDI） | 硬件解码，DREQ 流控 |
| 屏幕 | ST7735s 128×160（SPI1） | 显示状态、曲目、进度条 |
| 按键 | 4 × EXTI（PB3/PB5/PB7/PB9） | 上一首、播放/暂停、停止、下一首 |
| 转盘电机 | 7 对极无刷电机 + SimpleFOC 驱动板（TIM1 三相 PWM） | 播放时旋转，捏停进入打碟模式 |
| 角度反馈 | AS5600 磁编码器（I2C2） | 堵转检测与手摇跳转 |

##

1. 环境配置：Rust 工具链、probe-rs、Cargo 工程骨架
2. SDIO 与 FAT32：读卡、挂载文件系统、扫描播放列表
3. VS1053：SCI 寄存器控制与 SDI 音频流推送
4. 转盘电机与角度反馈：AS5600 采样与 TIM1 三相正弦 PWM
5. 整合：时钟与中断、主循环任务编排、转盘联动逻辑

重要

开发平台为 STM32F407ZGT6，编程语言 Rust，异步框架 Embassy。建议准备好烙铁、示波器和一颗敢于直面数据手册与编译器报错的耐心。接线以仓库 README 的引脚表为准。

## 目录

- ### [第一章——环境配置](/study/embedding-dev/build-env/)
- ### [第二章：SDIO——从TF卡读取音乐](/study/embedding-dev/sdio/)

  - [第一幕：SDMMC 初始化](/study/embedding-dev/sdio/%E7%AC%AC%E4%B8%80%E5%B9%95-SDMMC%E5%88%9D%E5%A7%8B%E5%8C%96.html)
  - [第二幕：FAT32 文件系统挂载](/study/embedding-dev/sdio/%E7%AC%AC%E4%BA%8C%E5%B9%95-FAT32%E6%96%87%E4%BB%B6%E7%B3%BB%E7%BB%9F.html)
- ### [第三章：SPI与VS1053——让硅片唱歌](/study/embedding-dev/vs1053/)

  - [第一幕：硬件初始化与SCI命令](/study/embedding-dev/vs1053/%E7%AC%AC%E4%B8%80%E5%B9%95-%E7%A1%AC%E4%BB%B6%E5%88%9D%E5%A7%8B%E5%8C%96%E4%B8%8ESCI%E5%91%BD%E4%BB%A4.html)
  - [第二幕：数据推送与播放控制](/study/embedding-dev/vs1053/%E7%AC%AC%E4%BA%8C%E5%B9%95-%E6%95%B0%E6%8D%AE%E6%8E%A8%E9%80%81%E4%B8%8E%E6%92%AD%E6%94%BE%E6%8E%A7%E5%88%B6.html)
- ### [第四章：转盘电机与角度反馈](/study/embedding-dev/as5600/)

  - [第一幕：I2C通信与角度读取](/study/embedding-dev/as5600/%E7%AC%AC%E4%B8%80%E5%B9%95-I2C%E9%80%9A%E4%BF%A1%E4%B8%8E%E8%A7%92%E5%BA%A6%E8%AF%BB%E5%8F%96.html)
  - [第二幕：TIM1三相PWM与开环电机](/study/embedding-dev/as5600/%E7%AC%AC%E4%BA%8C%E5%B9%95-TIM1%E4%B8%89%E7%9B%B8PWM%E4%B8%8E%E5%BC%80%E7%8E%AF%E7%94%B5%E6%9C%BA.html)
- ### [第五章：整合——把模块变成播放器](/study/embedding-dev/integrate/)

  - [第一幕：时钟与中断统一配置](/study/embedding-dev/integrate/%E7%AC%AC%E4%B8%80%E5%B9%95-%E6%97%B6%E9%92%9F%E4%B8%8E%E4%B8%AD%E6%96%AD%E7%BB%9F%E4%B8%80%E9%85%8D%E7%BD%AE.html)
  - [第二幕：主循环与任务编排](/study/embedding-dev/integrate/%E7%AC%AC%E4%BA%8C%E5%B9%95-%E4%B8%BB%E5%BE%AA%E7%8E%AF%E4%B8%8E%E4%BB%BB%E5%8A%A1%E7%BC%96%E6%8E%92.html)
  - [第三幕：转盘联动——堵转检测与手摇跳转](/study/embedding-dev/integrate/%E7%AC%AC%E4%B8%89%E5%B9%95-%E8%BD%AC%E7%9B%98%E8%81%94%E5%8A%A8%EF%BC%9A%E5%A0%B5%E8%BD%AC%E6%A3%80%E6%B5%8B%E4%B8%8E%E6%89%8B%E6%91%87%E8%B7%B3%E8%BD%AC.html)

最近更新: 2026/8/4 15:32

贡献者: sunsi

[上一页

数据库原理及应用](/study/database/)[下一页

Agent 开发](/study/agent-dev/)
