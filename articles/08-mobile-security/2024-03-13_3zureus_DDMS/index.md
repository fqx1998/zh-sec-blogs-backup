---
title: DDMS
author: 3zureus
blog_name: 3zureusの小屋
blog_url: https://azureussimu.github.io/
source_url: https://azureussimu.github.io/2024/03/13/DDMS
published_at: '2024-03-13'
archived_at: '2027-01-02'
category: 08-mobile-security
tags:
- Android
summary: DDMS的界面介绍
license: 版权归原作者所有
content_hash: sha256:6a260569f65cb1c25ba4372db0a877f5b4615cf10fb1d9fca9beac51105e4270
---

> **原文标题**：DDMS
> **作者 / 博客**：3zureus（[3zureusの小屋](https://azureussimu.github.io/)）
> **原文链接**：<https://azureussimu.github.io/2024/03/13/DDMS>
> **发布日期**：2024-03-13 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 一、DDMS是什么？

DDMS（Dalvik Debug Monitor Service），是 Android 开发环境中的Dalvik虚拟机调试监控服务。

可以进行的操作有：为测试设备截屏，查看特定行程中正在运行的线程以及堆信息、Logcat、广播状态信息、模拟电话呼叫、接收SMS、虚拟地理坐标等，功能非常强大，对于安卓开发者来说是一个非常好的工具，下面我们来看看其具体用法。

# 二、DDMS工作原理

DDMS将搭建起IDE与测试终端（Emulator 或者connected device）的链接，它们应用各自独立的端口监听调试器的信息，DDMS可以实时监测到测试终端的连接情况。

当有新的测试终端连接后，DDMS将捕捉到终端的ID，并通过adb建立调试器，从而实现发送指令到测试终端的目的。这也正是为什么DDMS启动时会出现Android Studio无法部署应用的情况，因为占用了ADB，所以要重新部署的话必须得先关闭DDMS。

# 三、DDMS使用方法

因为Android Device Monitor**在 Android Studio 3.1 中已弃用，并从 Android Studio 3.2 中删除**

可以通过 Android 设备监视器使用的功能已被新功能取代。

## 启动方式

在`android-sdk/tools/`文件夹中在命令行中使用以下指令：

```cmd
monitor
```

---

3/13 更新

如果有把`android-sdk/tools/`添加到环境变量，可以直接在命令行执行上述指令即可

## 页面分析

![image-20240312000939881](./images/01.webp)

image-20240312000939881
