---
title: 虚拟机里的LINUX装VMTOOLS
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/3201611950.html
published_at: '2018-02-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
- VMWare
summary: 记录下虚拟机里的LINUX装VMTOOLS
license: 版权归原作者所有
content_hash: sha256:a026e08205509c65b129e543c8981732f08802aaddc1e01645687d1546695527
---

> **原文标题**：虚拟机里的LINUX装VMTOOLS
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/3201611950.html>
> **发布日期**：2018-02-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录下虚拟机里的LINUX装VMTOOLS

# 环境如下：

- Centos6
- VM12.9

# 安装LINUX

![](./images/01.webp)

![](./images/02.webp)

![](./images/03.webp)

![](./images/04.webp)

![](./images/05.png)

![](./images/06.webp)

# 安装VMTOOLS

## 以root用户登录

![](./images/07.webp)

## 警告消息

![](./images/08.webp)

## 进入系统后会弹出以下界面

![](./images/09.webp)

## Copy VMwareTools.tar.gz到桌面

![](./images/10.webp)

![](./images/11.webp)

**为方便，改个名**

![](./images/12.webp)

## 打开SEHLL终端

![](./images/13.webp)

![](./images/14.webp)

## cd到桌面

![](./images/15.webp)

## tar解压

命令:`tar xvf tools.tar.gz`
解压后如下

![](./images/16.webp)

桌面出现个文件夹

![](./images/17.webp)

## cd进入解压后的文件夹vmware-tools-distrib

![](./images/18.webp)

## 安装

## 执行安装脚本`./vmware-install.pl` ![](./images/19.webp) 一路回车

## 安装完成

![](./images/20.webp)
