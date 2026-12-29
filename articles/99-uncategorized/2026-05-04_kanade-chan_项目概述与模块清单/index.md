---
title: 项目概述与模块清单
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/misc/otto/%E7%AC%AC1%E5%B9%95-%E9%A1%B9%E7%9B%AE%E6%A6%82%E8%BF%B0.html
published_at: '2026-05-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 硬件开发
- Rust
- GPRS
- LoRa
- stm32
- esp32
- 传感器原理
summary: 这篇文章记录本学期（2026年上半年）传感器原理课设制作过程中的杂七杂八的内容。 本项目名：Omnidirectional Tracking Telemonitoring Orthosis （简称OTTO），全向追踪与远程监护矫形轮椅。
  用到的模块： 抽签抽到必须要用的： 人体存在传感器 （用于监测轮椅周围的障碍物）...
license: 版权归原作者所有
content_hash: sha256:4fb54cf3c7a3801bdd014c747dea21c9fa841dc65946f9b29801d122ac4c49b5
---

> **原文标题**：项目概述与模块清单
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/misc/otto/%E7%AC%AC1%E5%B9%95-%E9%A1%B9%E7%9B%AE%E6%A6%82%E8%BF%B0.html>
> **发布日期**：2026-05-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/4大约 2 分钟传感器原理传感器原理esp32stm32LoRaGPRSRust硬件开发

---

这篇文章记录本学期（2026年上半年）传感器原理课设制作过程中的杂七杂八的内容。

本项目名：Omnidirectional Tracking Telemonitoring Orthosis （简称OTTO），全向追踪与远程监护矫形轮椅。

用到的模块：

**抽签抽到必须要用的：**

- 人体存在传感器 （用于监测轮椅周围的障碍物）
- 薄膜压力检测传感器 （用于监测用户坐姿）
- 五向按键模块 （用于用户控制轮椅移动与靠背角度调节）
- 步进电机控制模块 （与步进电机一起，调节轮椅靠背角度）
- LCD12864液晶屏 （用于显示轮椅状态）
- LoRa通信模块 （用于传输轮椅位置信息给服务器）

**结合项目自行添加的模块：**

- TB6612电机驱动器 （用于驱动轮椅的两个轮子的电机）
- GPRS定位模块 （用于定位轮椅位置）
- 两个轮子+电机模块 （用于驱动轮椅移动）
- 蜂鸣器模块 （与人体存在传感器结合，作为检测到障碍物时的提示）
- 电池与供电模块 （用于给整套轮椅系统供电）

**MCU：**

- 轮椅部分采用ESP32-S3，以便实现蓝牙遥控功能
- 控制器部分采用STM32F103C8T6，用I2C结合自实现的应用层协议供上位机控制两个驱动轮和靠背的步进电机
- 服务器接收端 ~~采用Arduino Leonardo（已到手）~~ 换用了直接lora模块连接串口模块接到上位机上的方式

**其他：**

- Dell Wyse 5070 瘦客户端（已到手，系统已部署）
- Rust 服务端 hearth（已完成，运行于 Wyse 5070）
- 买了个测试假人（橘雪莉可爱捏）
- 外壳 3D 打印（建模在做）
- PCB 自行绘制，嘉立创打板（焊接完成）

分工：

- 笔者（KanaDE）负责设计PCB、3D建模以及服务端编程、电机驱动编程以及主副板协议规划与实现（副板的主要工作）
- Tinzen 他们负责PCB辅助设计与修改以及ESP32S3部分的主要工作

最近更新: 2026/8/4 13:51

贡献者: sunsi

[下一页

服务端技术栈与踩坑记录](/study/misc/otto/%E7%AC%AC2%E5%B9%95-%E6%9C%8D%E5%8A%A1%E7%AB%AF%E6%8A%80%E6%9C%AF%E6%A0%88%E4%B8%8E%E8%B8%A9%E5%9D%91.html)
