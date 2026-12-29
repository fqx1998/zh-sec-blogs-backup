---
title: ariaNg的安装配置
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/60
published_at: '2022-03-02'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Hugo
- FixIt
- 知识
summary: 介绍AriaNg 是一个 Web 前端，使aria2更易于使用。AriaNg 是用纯 html 和 javascript 编写的，因此它不需要任何编译器或运行时环境。您可以将 AriaNg 置于您的网络服务器并在浏览器中打开它。AriaNg
  使用响应式布局，并支持任何桌面或移动设备。 项目地址：https://gith...
license: 版权归原作者所有
content_hash: sha256:abdd60c56b5156f8442aaaa3e735a6ffb921fa27147eb2d8da630a897c930da3
---

> **原文标题**：ariaNg的安装配置
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/60>
> **发布日期**：2022-03-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

## 介绍

AriaNg 是一个 Web 前端，使aria2更易于使用。AriaNg 是用纯 html 和 javascript 编写的，因此它不需要任何编译器或运行时环境。您可以将 AriaNg 置于您的网络服务器并在浏览器中打开它。AriaNg 使用响应式布局，并支持任何桌面或移动设备。

**项目地址**：<https://github.com/mayswind/AriaNg>

##特点

- 纯 Html 和 Javascript，不依赖运行环境
- 自适应设计，支持桌面和移动设备
- 对用户友好的界面
- 对任务（按名称、大小、进度、剩余时间、下载速度等）、文件、bit-torrent 对等点进行排序
- 搜索任务
- 重试任务
- 通过拖动调整任务顺序
- 任务的更多信息（健康百分比、bt peer 的客户端信息等）
- 按指定文件类型（视频、音频、图片、文档、应用程序、档案等）或文件扩展名过滤文件
- 多目录任务的树状视图
- aria2 或单个任务的下载/上传速度图表
- 完全支持 aria2 设置
- 深色主题
- Url 命令行 api 支持
- 下载完成通知
- 多语言支持
- 多 aria2 RPC 主机支持
- 导出和导入设置支持
- 更少的带宽使用，只请求增量数据

## 安装

关于aria2的安装请看这篇帖子http://blog.shenghuo2.top/index.php/archives/58/

介绍较为方便的宝塔部署方式，就是普通的新建网站，npm安装请看官方教程

下载[AriaNg-1.2.3.zip](http://blog.shenghuo2.top:7998/chfs/shared/share/AriaNg-1.2.3.zip)

新建网站，然后将压缩包内容放进网站文件夹

## 使用

修改地址及密钥后刷新即可使用，如果挂载了其他存储器的话，记得修改下载文件夹哦

[![settings](http://blog.shenghuo2.top/usr/uploads/2022/03/1492892978.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/1492892978.png?size=large)

---

*PS:ariaNg其实用别人搭建的也一样，反正RPC服务器得自己填*

我搭建的：http://aria2.shenghuo2.top/
