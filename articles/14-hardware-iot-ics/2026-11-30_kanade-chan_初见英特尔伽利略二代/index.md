---
title: 初见英特尔伽利略二代
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/articles/%E7%B3%BB%E7%BB%9F%E6%9D%BF%E5%90%88%E9%9B%86/%E5%88%9D%E8%A7%81%E8%8B%B1%E7%89%B9%E5%B0%94%E4%BC%BD%E5%88%A9%E7%95%A5%E4%BA%8C%E4%BB%A3.html
published_at: '2026-11-30'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags:
- x86
- Intel
- 嵌入式
- IoT
summary: 淘到一块英特尔伽利略二代（Intel Galileo Gen 2）。板子本身其实没什么稀奇，真正让我掏钱的是上面那颗 Intel Quark SoC X1000。 这颗芯片有意思的地方在血统。它是一颗 2013 年的 32 位
  x86 SoC，指令集基本就是 P54C / i586 那一套，民间习惯叫的 80586 说...
license: 版权归原作者所有
content_hash: sha256:a95150865a2132d33a28e249710d07cd2d3f53cd6fd93f815450ba85ac1beb1a
---

> **原文标题**：初见英特尔伽利略二代
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/articles/%E7%B3%BB%E7%BB%9F%E6%9D%BF%E5%90%88%E9%9B%86/%E5%88%9D%E8%A7%81%E8%8B%B1%E7%89%B9%E5%B0%94%E4%BC%BD%E5%88%A9%E7%95%A5%E4%BA%8C%E4%BB%A3.html>
> **发布日期**：2026-11-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/11/30大约 3 分钟文章IoT嵌入式Intelx86

---

淘到一块英特尔伽利略二代（Intel Galileo Gen 2）。板子本身其实没什么稀奇，真正让我掏钱的是上面那颗 Intel Quark SoC X1000。

这颗芯片有意思的地方在血统。它是一颗 2013 年的 32 位 x86 SoC，指令集基本就是 P54C / i586 那一套，民间习惯叫的 80586 说的大抵就是它。400MHz 单核、16KB L1、带 x87 但没有 MMX 和 SSE，32nm 工艺，TDP 只有 2.2W。因为缺很多指令集，它当然跑不了那些依赖 SSE/MMX 的现代程序。所以想给它编一个现代 Linux 内核，其实还有点挑战性的。牢英当年想拿它去下场 IoT 和可穿戴市场，结果整条 Quark 线在 2019 年就鼠掉了。

这篇并不是开箱，更多是想看看一颗上世纪九十年代的架构，在 2013 年被重新流片，再塞进兼容 Arduino Shield 的板子里之后，跑起来是什么样子的。

##

![b2a3b152126a194d2709cc489e90a426](./images/01.webp)

b2a3b152126a194d2709cc489e90a426

先看板子正面，一个百兆网口，一个microUSB接口作为slave，一个USB-A接口作为USB Host。右半部分就是Arduino Shield兼容的引脚了。左边电源输入7-15V，我用12V输入。一个TF卡槽，可以拿来当系统盘用。

![ee40acb2c315b0ba1e5d1a2d3356cc04](./images/02.webp)

ee40acb2c315b0ba1e5d1a2d3356cc04

背面就很简单了，一个Mini PCIe接口，一个JTAG接口，甚至还有一个没焊接的POE模块接口。上面这个写着LOTES的不知道是什么东西，可能是某种固定件吧。

![8f29bdf992170f666d492dba004d71cb](./images/03.webp)

8f29bdf992170f666d492dba004d71cb

板载一颗华邦的8MB NOR Flash，甚至里面还有个Linux。

![40c45f3e9567099d82010b844621a932](./images/04.webp)

40c45f3e9567099d82010b844621a932

两颗美光的128MB DDR3内存颗粒，组成了256MB。

##

板子没有视频输出接口，但有6Pin串口输出。可以用一个USB-TTL模块接上去，用PuTTY看板子输出情况。

![image-20261130224152475](./images/05.webp)

image-20261130224152475

有趣的是，虽然它的血统是上世纪90年代的P54C，那时还是BIOS王朝时代，但这个板子已经用上了更先进的UEFI启动。所以如果想拿这张板子跑Windows 95，就得先想办法解决BIOS问题，再想办法找一个又支持PCIe又支持Windows 95的GPU，然后想办法让板子把内存卡或者U盘当成是一个IDE硬盘。

![image-20261130224402299](./images/06.webp)

image-20261130224402299

带的有EFI Shell，版本号2.31。

![image-20261130224636109](./images/07.webp)

image-20261130224636109

0.97版本的GRUB，很老了已经。默认启动项就是图上这个选项，启动一下看看。

![image-20261130224722989](./images/08.webp)

image-20261130224722989

用户名root，没密码。

![image-20261130224837293](./images/09.webp)

image-20261130224837293

只有这些基础命令，估计是busybox自己的命令。内存占用也就20MB。因为没有其他存储空间，看起来是把一部分内存当成ramfs了。

大概先探索这么多，后续会考虑给它编译一个Linux内核玩玩。祝我好运。

最近更新: 2026/11/30 15:08

贡献者: kanaDE
