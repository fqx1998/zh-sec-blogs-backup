---
title: 黑手之kali_Nethuner---HID攻击
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/nethuner-HID.html
published_at: '2017-02-05'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- HID
- kali
summary: '接着走着黑手——kali_nethuner的坑继Metasploit后门免杀模块之绕过360我想到了一个思路在Nethuner上 可以执行HID 攻击。 en ## HID攻击介绍 HID是Human Interface Device的缩写，由其名称可以了解HID设备是直接与人交互的设备，例如键盘、鼠标与游戏杆等。不过...'
license: 版权归原作者所有
content_hash: sha256:7bb22af3536ba48b80ec0e591e97b85c2c79a6bb563cb16c8e00fd14468ef539
---

> **原文标题**：黑手之kali_Nethuner---HID攻击
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/nethuner-HID.html>
> **发布日期**：2017-02-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 接着走着黑手——kali_nethuner的坑

继Metasploit后门免杀模块之绕过360我想到了一个思路
在Nethuner上 可以执行HID 攻击。

en
## HID攻击介绍

HID是Human Interface Device的缩写，由其名称可以了解HID设备是直接与人交互的设备，例如键盘、鼠标与游戏杆等。不过HID设备并不一定要有人机接口，只要符合HID类别规范的设备都是HID设备。一般来讲针对HID的攻击主要集中在键盘鼠标上，因为只要控制了用户键盘，基本上就等于控制了用户的电脑。攻击者会把攻击隐藏在一个正常的鼠标键盘中，当用户将含有攻击向量的鼠标或键盘，插入电脑时，恶意代码会被加载并执行。

## HID Attacks—–nethuner

nethuner 自带的一个HID 攻击 模拟键盘的功能，通过usb数据线插上pc端，即可绕过安全防护等。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/9BC31A4F-47C1-46E7-9409-C0F2EE1704BE.png)

将代码辅助到此处 执行cmd 命令，以及选择相应的绕过UAC的系统，可执行代码，反弹最终shell，得到meterpreter会话。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/ADD0806E-B337-4DC8-BE45-12E53F3EF77E.png)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/ED374E63-8387-4636-8F49-8158E778FC50.png)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/16A3D110-067F-40CF-9FDD-4B7DA652648E.png)

得到meterpreter会话。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/63920EA7-0CA7-4D48-AD41-C0CDB053ACF7.png)

## 结语：最好的结语是没有结语。截稿已经是凌晨44分了，太困了
