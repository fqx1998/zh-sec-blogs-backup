---
title: 戴尔EMC服务器重装系统
author: Fr3Nky
blog_name: Fr3Nky's Blog
blog_url: https://fr3nky.uk/
source_url: https://fr3nky.uk/2024/01/26/%E6%88%B4%E5%B0%94EMC%E6%9C%8D%E5%8A%A1%E5%99%A8%E9%87%8D%E8%A3%85%E7%B3%BB%E7%BB%9F
published_at: '2024-01-26'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 笔记
- 运维
summary: 写在前面前言手贱用apt-get autoremove把一些重要的依赖删了，导致GUI没了，并且装不回来，遂重装系统。
license: 版权归原作者所有
content_hash: sha256:1aca99609ee67e00f40522664870515043940ed1a2347e4812c48a97e9768e9b
---

> **原文标题**：戴尔EMC服务器重装系统
> **作者 / 博客**：Fr3Nky（[Fr3Nky's Blog](https://fr3nky.uk/)）
> **原文链接**：<https://fr3nky.uk/2024/01/26/%E6%88%B4%E5%B0%94EMC%E6%9C%8D%E5%8A%A1%E5%99%A8%E9%87%8D%E8%A3%85%E7%B3%BB%E7%BB%9F>
> **发布日期**：2024-01-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 写在前面

### 前言

手贱用apt-get autoremove把一些重要的依赖删了，导致GUI没了，并且装不回来，遂重装系统。

### 准备

DELL EMC PowerEdge T440，U盘（容量大于镜像文件），键盘，屏幕，鼠标，操作系统镜像。

戴尔这个服务器主机自带的管理软件还是比较完善的，而且功能也还算清晰，

参考文章：

参考文章：

[如何在 Dell PowerEdge 服务器上安装操作系统](https://www.dell.com/support/kbdoc/zh-cn/000130160/%E5%A6%82%E4%BD%95-%E5%9C%A8-dell-poweredge-%E6%9C%8D%E5%8A%A1%E5%99%A8-%E4%B8%8A-%E5%AE%89%E8%A3%85-%E6%93%8D-%E4%BD%9C-%E7%B3%BB-%E7%BB%9F-%E6%93%8D%E4%BD%9C%E7%B3%BB%E7%BB%9F-%E9%83%A8%E7%BD%B2)

[戴尔服务器专业知识：在PowerEdge上安装操作系统](https://www.dell.com/support/kbdoc/zh-cn/000151616/how-to-dell-server-install-an-operating-system-on-a-poweredge)

[如何使用Rufus创建可引导的USB设备以更新戴尔服务器](https://www.dell.com/support/kbdoc/zh-cn/000141551/%E5%A6%82%E4%BD%95-%E4%BD%BF%E7%94%A8-rufus-%E5%88%9B%E5%BB%BA-%E5%8F%AF%E5%BC%95%E5%AF%BC%E7%9A%84-usb-%E8%AE%BE%E5%A4%87-%E4%BB%A5-%E6%9B%B4%E6%96%B0-%E6%88%B4%E5%B0%94-%E6%9C%8D%E5%8A%A1%E5%99%A8)

## U盘准备

先在ubuntu官网下载需要的镜像，我下载的是20.04-server

用Rufus将下载好的镜像烧录进USB设备

工具下载地址：<https://rufus.ie/zh/>

这一步就准备好U盘了

## 服务器部分

开机出现服务器界面是按F2先把之前的分区给删了，重新配置一次RAID，网上有教程，下面给出链接参考

<https://blog.csdn.net/qq_16128855/article/details/105842286>

然后F11设置启动项，将刚刚插入的U盘设置为启动盘，教程链接

<https://www.cnblogs.com/love-sherry/p/7216242.html>

重启，按照正常安装ubuntu的流程来安装就好了

许可协议

本文采用 [署名-非商业性使用-相同方式共享 4.0 国际](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可协议，转载请注明出处。
