---
title: esxi8安装群晖踩坑记
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/ebae.html
published_at: '2023-02-02'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- NAS
- 日常
summary: 安装安装部分参考https://wp.gxnas.com/12245.html、https://wp.gxnas.com/12800.html/comment-page-1 坑1. esxi8无法添加硬盘问题在esxi8.0中添加现有硬盘时会出现无法添加问题
  解决方法在esxi中存储->数据浏览器->存储库->创建文件...
license: 版权归原作者所有
content_hash: sha256:3055b5d6cfe2787c3347dce46ace77bc311bb211a3086ba5cb2e42045411d4d7
---

> **原文标题**：esxi8安装群晖踩坑记
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/ebae.html>
> **发布日期**：2023-02-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 安装

安装部分参考[https://wp.gxnas.com/12245.html、https://wp.gxnas.com/12800.html/comment-page-1](https://wp.gxnas.com/12245.html%E3%80%81https://wp.gxnas.com/12800.html/comment-page-1)

# 坑

## 1. esxi8无法添加硬盘问题

在esxi8.0中添加现有硬盘时会出现无法添加问题

### 解决方法

在`esxi`中`存储->数据浏览器->存储库->创建文件夹`，上传`arpl`的2个`vmdk`文件

![image-20230202093607171](./images/01.webp)

然后**正常创建虚拟机（虚机名称与上一步文件夹名称保持一致）**执行到这一步

![image-20230202092910744](./images/02.webp)

删除自带硬盘，然后点`添加硬盘->现有硬盘`选择`arpl`盘，确定

![image-20230202093959787](./images/03.webp)

此时会报错，新添加硬盘类似如下

![image-20230202093115726](./images/04.webp)

此时`点击下一步->左侧菜单自定义设置（或上一步）->下一步->完成`

![image-20230202093223564](./images/05.webp)

此时查看创建好的虚机，硬盘被正常挂载

![image-20230202093303791](./images/06.webp)

## 2.启动找不到引导

经过上一步创建好的虚机此时启动会出现找不到引导

![image-20230202094120288](./images/07.webp)

### 解决方法

在上一步创建虚机时选择引导选项为`BIOS`并配置下一次启动强制进入BIOS

![image-20230202094852304](./images/08.webp)

调整启动项如下

![image-20230202094932666](./images/09.webp)

## 3. 安装卡56%，报错loader disk neither USB or DOM

![image-20230202095110295](./images/10.webp)

硬盘控制器位置问题，关机调整硬盘控制器位置为SATA即可，`arpl`盘调整为`SATA0:0`，数据盘依次类似调整

![image-20230202095213888](./images/11.webp)

此时开机即可正常使用，访问`ip:7681`即可执行安装、引导操作

![image-20230202095303308](./images/12.webp)
