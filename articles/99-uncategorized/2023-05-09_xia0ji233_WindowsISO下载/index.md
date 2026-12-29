---
title: WindowsISO下载
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2023/05/09/WindowsISO
published_at: '2023-05-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 因为踩了好多坑，特别写一篇文章讲讲怎么下载这个Windows镜像。
license: 版权归原作者所有
content_hash: sha256:81fee226507317f59aed21863dbdcedc67d7e78306c02a4deb2c35bb64ec8f9d
---

> **原文标题**：WindowsISO下载
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2023/05/09/WindowsISO>
> **发布日期**：2023-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

因为踩了好多坑，特别写一篇文章讲讲怎么下载这个Windows镜像。

## 起因

我主要是因为要安装Windows10的虚拟机，需要找镜像文件，官网一进去就是Access Denied，那我只能找非官方的一些网站了，但是非官方的网站下过来的ISO进虚拟机就是 Operate system not found，人都麻了，一个镜像下十几分钟结果就这？

下面来看操作步骤，下载官方的ISO，就算别的不能用，官方的不可能不能用的。

## 操作步骤

第一步先访问微软的官网，来到下载页面：<https://www.microsoft.com/zh-cn/software-download/windows10>

如果显示 Access Denied 那么请自行挂代理，因为好像是墙了的，那么你大概看到下面的画面：

![](./images/01.webp)

可以发现，要么是下载一个工具创建 U 盘启动器，要么就是直接给你电脑包了，更新了，根本不给 ISO 文件。

这里需要这么操作一下：

F12 打开浏览器开发者模式，更多工具这里找到网络状况（Network Conditions）

![](./images/02.webp)

打开之后用户代理（User-Agent）这里的钩去掉，然后选择 Chrome-Android Mobile，这里是切换HTTP头的浏览器模式为 Android 模式。此时刷新发现页面URL重定向到了 Windows10ISO这个路由，在这里我们可以直接选择合适的镜像下载，并且没有限速的。

---

解决之前一大积压已久的难题！！！
