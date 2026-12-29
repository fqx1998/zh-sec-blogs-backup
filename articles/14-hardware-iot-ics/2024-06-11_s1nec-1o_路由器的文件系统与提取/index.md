---
title: 路由器的文件系统与提取
author: s1nec-1o
blog_name: S1nec-1o's B1og
blog_url: https://s1nec-1o.github.io/
source_url: https://s1nec-1o.github.io/2024/06/11/%E8%B7%AF%E7%94%B1%E5%99%A8%E7%9A%84%E6%96%87%E4%BB%B6%E7%B3%BB%E7%BB%9F%E4%B8%8E%E6%8F%90%E5%8F%96
published_at: '2024-06-11'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags:
- IOT安全
summary: 大致分为以下3种 可以直接通过linux的binwalk提取的 由于linux对文件类型判断错误，对存储文件系统压缩包使用了错误的工具 固件被加密，导致需要通过一些手法来绕过或者解密固件，进行文件系统的提取的 以下会通过一些典型的例子进行讲解
  常见的路由器分为几种： 直接使用binwalk提取（标准固件)1binwal...
license: 版权归原作者所有
content_hash: sha256:d74396fa66c2e635a703e7d052d514e26b05df5e373f7af40c3a8b995bab3d8d
---

> **原文标题**：路由器的文件系统与提取
> **作者 / 博客**：s1nec-1o（[S1nec-1o's B1og](https://s1nec-1o.github.io/)）
> **原文链接**：<https://s1nec-1o.github.io/2024/06/11/%E8%B7%AF%E7%94%B1%E5%99%A8%E7%9A%84%E6%96%87%E4%BB%B6%E7%B3%BB%E7%BB%9F%E4%B8%8E%E6%8F%90%E5%8F%96>
> **发布日期**：2024-06-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

大致分为以下3种

1. 可以直接通过linux的binwalk提取的
2. 由于linux对文件类型判断错误，对存储文件系统压缩包使用了错误的工具
3. 固件被加密，导致需要通过一些手法来绕过或者解密固件，进行文件系统的提取的

以下会通过一些典型的例子进行讲解

常见的路由器分为几种：

### 直接使用binwalk提取（标准固件)

```shell
binwalk -Me firmware.bin
```

典型案例：

- TP-Link Archer系列路由器
- D-Link DIR系列部分型号
- 大部分开源固件（OpenWrt等）

常见文件系统类型：

- SquashFS：最常见，只读压缩文件系统
- JFFS2：可写文件系统，常用于配置存储
- CramFS：旧式压缩文件系统
- UBIFS：用于NAND闪存的文件系统

> 在binwalk -Me之后，虽然大部分情况下文件系统已经被提取出来了，但是一些软链接并没有被成功建立起来（为了安全的考量），但是对于需要进行系统模式qemu仿真情况下，我们需要保证文件系统的完整性，例如有一个squashfs-root的文件夹，我们将其`rm -r`然后`unsquashfs xxx.xxx`，就能获得完整的文件系统拉

### 文件系统识别错误的处理

大部分未被加密的情况下，binwalk足以解决大部分的文件系统的提取

但是还是存在一些问题，最典型的就是binwalk对`ubireader_extract_images`没有正确使用

有时候在提取部分小米，Tp-link以及部分厂商的固件时会出现类似于：

```
.
├── frimware
    └── _xxx.bin_extrace
    	├──3A.ubi
    	└──.....
```

发现在提取出ubi的情况下，未出现完整的文件系统，用`ubireader_extract_images 3A.ubi`，然后一般会出现四个映像，正常使用`unsquashfs`提取最大的映像即可

### 加密固件的处理

经典老图：
