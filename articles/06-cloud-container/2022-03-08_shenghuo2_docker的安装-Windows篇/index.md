---
title: docker的安装 Windows篇
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/77
published_at: '2022-03-08'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Hugo
- FixIt
- 知识
summary: 介绍Docker 是一个开源的应用容器引擎，让开发者可以打包他们的应用以及依赖包到一个可移植的容器中,然后发布到任何流行的Linux或Windows操作系统的机器上,也可以实现虚拟化,容器是完全使用沙箱机制,相互之间不会有任何接口。
  安装 先去BIOS开VT (CPU虚拟化) 然后开启Hyper-V 去控制面板
license: 版权归原作者所有
content_hash: sha256:ad456dd0177588cb3e8b413c909f781be7038598cbbc91b701262048ac2628b0
---

> **原文标题**：docker的安装 Windows篇
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/77>
> **发布日期**：2022-03-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

## 介绍

Docker 是一个开源的应用容器引擎，让开发者可以打包他们的应用以及依赖包到一个可移植的容器中,然后发布到任何流行的Linux或Windows操作系统的机器上,也可以实现虚拟化,容器是完全使用沙箱机制,相互之间不会有任何接口。

## 安装

- 先去BIOS开VT (CPU虚拟化)
- 然后开启Hyper-V

去控制面板-程序-添加功能里面开启hyper-v

或者以管理员权限运行`powershell`

输入

`Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V -All`

- 下载docker desktop for windows

<https://hub.docker.com/>

第一次使用会要求注册账号

下载完后根据提示安装即可

---

**关于命令的使用可以看这一篇**

<http://blog.shenghuo2.top/index.php/archives/75/>
