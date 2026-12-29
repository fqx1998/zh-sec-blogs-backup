---
title: 家用网络布局
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/9eb9c558
published_at: '2023-06-17'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 宽带
- 爱快
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍家用网络布局方案，以外网 200M 电信宽带为基础，详述内网以畅网 N100 软路由为核心、爱快四拨、小米 AX6000 作无线 AP 等设备的连接与功能分工，提及软路由底层环境部署及后续布局调整，附参考资料。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:5ec3c0bdcb7eb7e9a79c79e059634a58ee964d7914ef506466b6686893f76339
---

> **原文标题**：家用网络布局
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/9eb9c558>
> **发布日期**：2023-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、概览

外网部分：中国电信 200M 宽带，30 元每月。

内网部分：以畅网 N100 软路由为核心，爱快四拨，小米 AX6000 有线中继作无线 AP，通过爱快 S3009MT 组 2.5G 内网，负责 PC、NAS、手机等设备网络；以华三 ER3208G3 为核心，红米 AX3000 有线中继做无线 AP，主要负责家用智能家居设备，小米网关。

![家用网络拓扑图](./images/01.png)

在多线程应用中，爱快多拨最高可达到如下网速：

![电信200M宽带爱快四拨网络测速](./images/02.webp)

![设备](./images/03.webp)

## 二、软路由

底层环境：ESXi 8.0.0，部署 iKuai，Ubuntu Server。

原本是打算部署一个 OpenWrt 作为旁路由，负责代理+广告过滤，后来又觉得只为了这两个功能额外调整网络结构不太至于，更何况电脑和手机可以直接安装 Clash，全局代理的需求没那么强烈，所以最终是单独安装了 Ubuntu Server 22.04 LTS，再部署 1Panel 面板方面管理。

## 三、参考资料

- ESXi 系统安装参考：[ESXi 8.0虚拟机必备知识与保姆级安装过程](/link.html?target=https://post.smzdm.com/p/a8x6o5on/)
- ESXi 驱动封装参考：[一个视频说清esxi驱动封装那点事！](/link.html?target=https://www.bilibili.com/video/BV1Wd4y1A7Ho)
- iKuai 多拨分流参考：[【iKuai】爱快软路由的多线负载（多拨叠加）](/link.html?target=https://www.bilibili.com/video/BV1ZW4y147FG)
- Ubuntu 配置 LVM：[Ubuntu 20.04 配置 LVM（qbit）](/link.html?target=https://segmentfault.com/a/1190000039404183)、[在 Linux 中创建 LVM 分区的分步指南](/link.html?target=https://linux.cn/article-15152-1.html)
- Ubuntu Samba 配置：[Linux搭建samba文件共享服务器](/link.html?target=https://www.ywbj.cc/?p=1064)
- Docker 开启 IPV6 网络：[Enable IPv6 support](/link.html?target=https://docs.docker.com/config/daemon/ipv6/)

备注：ESXI8.0 安装过程唯一的异同点在于对 VMFSL 分区的处理上：替代 `autoPartotionOSDataSize` 为 `systemMediaSize` ，[systemMediaSize](/link.html?target=https://docs.vmware.com/cn/VMware-vSphere/7.0/com.vmware.esxi.install.doc/GUID-474D003B-C6FB-465D-BC1B-5FD30F8E2209.html#esxi-70--1) 参数接受以下值：min, small, default, max。

---

## 更新

重新调整了布局，原先的 H3C 设备全部撤下，光猫后接入软路由：软路由下接爱快交换机，极空间/路由器/电脑接入交换机中。红米路由器通过 MESH 连接到小米路由器中，不再独立分出专用智能家居网络。

为了弥补这部分安全性，DHCPv6 模式设置为有状态，同时使用 DHCPv6 黑白名单，仅对白名单中的设备分配 IPV6 地址，如此便不用担心内网设备全部暴漏在公网所带来的安全隐患了。

![DHCPv6](./images/04.webp)
