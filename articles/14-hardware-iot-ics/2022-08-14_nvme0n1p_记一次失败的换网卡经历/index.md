---
title: 记一次失败的换网卡经历
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/71c016f8
published_at: '2022-08-14'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags:
- Intel
- Wifi 6
summary: 记一次失败的换网卡经历 0x00 起因 家里换了个支持WiFi6的路由器，故想着把笔记本电脑的网卡换成AX系列的，使用WiFi6更好地摸鱼学习 于是便在淘
license: 版权归原作者所有
content_hash: sha256:6c31d51b566c676e3d91d0d5b11ed0d08c6aff05bf116c04e62eb183dde66073
---

> **原文标题**：记一次失败的换网卡经历
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/71c016f8>
> **发布日期**：2022-08-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 0x00 起因

家里换了个支持WiFi6的路由器，故想着把笔记本电脑的网卡换成AX系列的，使用WiFi6更好地~~摸鱼~~学习

于是便在淘宝下单了AX210

![](https://cdn.stevelbr.top/img/A2459C7FCC57377224737708A919079A.jpg)

### 0x01 安装过程

把十颗六边形螺丝取下，在边缘处用尺子（没有其他工具）~~轻轻~~使劲划开，可以取下后盖

![灰有点多，该清灰了.jpg](https://cdn.stevelbr.top/img/1660441463159.jpg)

灰有点多，该清灰了.jpg

将电池与主板间的排线取下断电，然后打开盖子，按下电源键放电。

把风扇旁边的胶布撕开，取下网卡

![卖家给的网卡安装教程](https://cdn.stevelbr.top/img/20220814115208.png)

卖家给的网卡安装教程

装上新卡

![](https://cdn.stevelbr.top/img/1660441463137.jpg)

先别装盖子，插上电源排线开机，查看能否使用

### 0x02 出现故障

然后…然后tm的设备管理器里面就找不到网卡…

最开始以为是没插好，然后拔下来重新装了一遍…突然想到了什么，把两张卡对比了一下，然后…接口不一样

![](https://cdn.stevelbr.top/img/851c2d3275276979fc586c0c6a6e454.jpg)

一个是m.2 A+E接口，一个是m.2 E key接口

然后就只能很无语地把AC9560装回去了…

### 0x03 关于无线网卡的种类

目前的无线网卡基本上分为两种，CNVio卡和PCI-E卡。

> 摘自[维基百科](https://en.wikipedia.org/wiki/CNVi)

> **CNVi** or CNVio (“Connectivity Integration”, Intel Integrated Connectivity I/O interface) is a proprietary connectivity [interface](https://en.wikipedia.org/wiki/Interface_%28computing%29) by [Intel](https://en.wikipedia.org/wiki/Intel) for [Wi-Fi](https://en.wikipedia.org/wiki/Wi-Fi) and [Bluetooth](https://en.wikipedia.org/wiki/Bluetooth) radios to lower costs and simplify their wireless modules. [[1]](https://en.wikipedia.org/wiki/CNVi#cite_note-1) In CNVi, the network adapter’s large and usually expensive functional blocks ([MAC](https://en.wikipedia.org/wiki/MAC_address) components, memory, processor and associated logic/firmware) are moved inside the CPU and chipset ([Platform Controller Hub](https://en.wikipedia.org/wiki/Platform_Controller_Hub)). [[2]](https://en.wikipedia.org/wiki/CNVi#cite_note-2) Only the [signal processor](https://en.wikipedia.org/wiki/Network_processor), analog and [Radio frequency](https://en.wikipedia.org/wiki/Radio_frequency) (RF) functions are left on an external upgradeable CRF (Companion RF) module which, as of 2019 comes in [M.2](https://en.wikipedia.org/wiki/M.2) form factor (M.2 2230 and 1216 Soldered Down). Therefore, CNVi requires chipset and Intel CPU support. Otherwise the Wi-Fi + Bluetooth module has to be the traditional M.2 [PCIe](https://en.wikipedia.org/wiki/PCI_Express) form factor.

AX200和AX210就是两张兼容大部分主板的PCI-E卡，可以用在AMD平台上，而AC9560是只支持在CNVio插槽中使用的卡。

但是在搜索的过程中发现AX201似乎也是CNVio的接口，但是AX201集成了部分功能在十代以后的CPU中，所以我的电脑是无法换掉了。

### 0x04 支持的类型

下面总结了一张表

| 10,11,12代Intel | 8,9代Intel | 其他CPU |
| --- | --- | --- |
| CNVio2,CNVio,其他 | CNVio,其他 | 其他 |

CNVio2的有AX201,AX211

CNVio的有AC9560,AC9462,AC9461

其他的卡推荐的有AX210,AX200

### 0x04 后记

最终还是用回了AC9560

如果以后有必要说不定回去搞一个USB的外接网卡，换电脑这事嘛…就明年高考完再管啦.

#### 参考资料

[CNVi - Wikipedia](https://en.wikipedia.org/wiki/CNVi)

淘宝卖家提供的教程图

[英特尔](https://www.intel.cn/content/www/cn/zh/homepage.html)提供的想让秦始皇统一的标准
