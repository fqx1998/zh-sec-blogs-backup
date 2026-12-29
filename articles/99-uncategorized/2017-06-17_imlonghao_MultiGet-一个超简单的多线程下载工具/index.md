---
title: MultiGet - 一个超简单的多线程下载工具
author: imlonghao
blog_name: imlonghao
blog_url: https://imlonghao.com/
source_url: https://imlonghao.com/6.html
published_at: '2017-06-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: MultiGet 是一个跨平台的多线程下载软件，支持 Windows/Linux/BSDs/MacOS 等操作系统。软件编写于 C++，界面使用的是 wxWidgets。
license: 版权归原作者所有
content_hash: sha256:6e8a889c1b87b9552303b7aa86b7abb9e077fe8f1fa47bb2db80ec32b17578aa
---

> **原文标题**：MultiGet - 一个超简单的多线程下载工具
> **作者 / 博客**：imlonghao（[imlonghao](https://imlonghao.com/)）
> **原文链接**：<https://imlonghao.com/6.html>
> **发布日期**：2017-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![MultiGet 主窗口，下载任务列表为空](./images/01.webp)

## 简介

MultiGet 是一个跨平台的多线程下载软件，支持 Windows/Linux/BSDs/MacOS 等操作系统。软件编写于 C++，界面使用的是 wxWidgets。

MultiGet 支持 HTTP 以及 FTP 协议的下载，能满足大多数用户的需要。

软件支持无数的任务、无数的线程以及无数的服务器，他支持断点下载功能（前提是 Web 服务器支持）。如果你喜欢的话，你可以设置线程数量并且不需要停止当前的任务。

支持通过代理进行下载，SOCKS 4/4a/5 代理、ftp 代理以及 http 代理。

> MultiGet is an easy-to-use GUI file downloader for Windows/Linux/BSDs/MacOs. It’s programmed in C++ and has a GUI based on wxWidgets. It supports HTTP/FTP protocols which covers the requirements of most users. It supports multi-task with multi-thread on multi-server. It supports resuming downloads if the Web server supports it, and if you like, you can reconfig the thread number without stopping the current task. It’s also support SOCKS 4,4a,5 proxy, ftp proxy, http proxy.

更多信息欢迎大家查阅官网：<http://multiget.sourceforge.net/>

## 使用说明

打开软件后，点击 `Job` ，然后点击 `New Job` 打开添加新任务的界面

![MultiGet 新建下载任务窗口，可填写 URL 和 Referer](./images/02.webp)

在 `url` 处输入下载的地址，默认会自动复制粘贴板的内容。如果下载有防盗链之类的，请自行设置 `referer`

其他的信息大家可以对照英文来设置，设置完成后点击 `OK` 即可自动开始下载

## 下载对比

测试文件：<http://cachefly.cachefly.net/100mb.test>

网络环境：电信小水管，6M 还是多少忘记了。

Chrome 单线程下载

![Chrome 单线程下载 100MB 测试文件的进度与速度](./images/03.webp)

MultiGet 多线程下载

![MultiGet 多线程下载同一测试文件的进度与速度](./images/04.webp)

## 关于信息

![MultiGet 的关于窗口](./images/05.webp)

## 下载

### 官方下载

[SourceForge.net (SF.net 不排除有被墙可能)](http://sourceforge.net/projects/multiget/files/)
