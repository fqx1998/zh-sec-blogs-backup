---
title: 渗透测试中使用Ubuntu的一些小技巧
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2018-03-18/1
published_at: '2018-03-18'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
summary: 0x00 前言 由于学习C、C++我喜欢在Linux平台，首选了Ubuntu这个发新版，目前已经做得很不错了，但是平常使用的时候会发现一些比较麻烦的事情。 本文就把一些技巧分享、记录下来。 操作系统版本：Ubuntu 17.10
  我的源： deb http://cn.archive.ubuntu.com/ubuntu/...
license: 版权归原作者所有
content_hash: sha256:d8172a3b6527fe607dcb9ad2d8ec94c2e958729b99f7ae96ba695259eaba6828
---

> **原文标题**：渗透测试中使用Ubuntu的一些小技巧
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2018-03-18/1>
> **发布日期**：2018-03-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2018.03.18·
倾旋

本文目录

- - [0x00 前言](#0x00-前言)
  - [0x01 右键](#0x01-右键)
  - [0x02 Nmap自动导入目标扫描](#0x02-nmap自动导入目标扫描)
  - [0x04 快捷键](#0x04-快捷键)
  - [0x03 参考](#0x03-参考)

## 0x00 前言

由于学习C、C++我喜欢在Linux平台，首选了Ubuntu这个发新版，目前已经做得很不错了，但是平常使用的时候会发现一些比较麻烦的事情。

本文就把一些技巧分享、记录下来。

操作系统版本：Ubuntu 17.10

我的源：

```
deb http://cn.archive.ubuntu.com/ubuntu/ artful universe
deb http://cn.archive.ubuntu.com/ubuntu/ artful-updates universe
deb http://cn.archive.ubuntu.com/ubuntu/ artful multiverse
deb http://cn.archive.ubuntu.com/ubuntu/ artful-updates multiverse
deb http://cn.archive.ubuntu.com/ubuntu/ artful-backports main restricted universe multiverse
deb http://security.ubuntu.com/ubuntu artful-security main restricted
deb http://security.ubuntu.com/ubuntu artful-security universe
deb http://security.ubuntu.com/ubuntu artful-security multiverse
```

## 0x01 右键

`nautilus-actions` 是一个提供用户自定义鼠标右键菜单的软件。

我们可以通过`nautilus-actions-config-tool` 来配置自己想要的菜单

安装方式很简单：`sudo apt-get install nautilus-actions`

在命令行中启动`nautilus-actions-config-tool`就可以打开配置页面

[![enter description here](./images/01.webp)](https://images.payloads.online/1fdfde30-4f5f-11ec-817b-00d861bf4abb.png)

可以看到我已经自己添加了两个菜单，主要用于Nmap从文本中读取目标进行扫描

Ubuntu默认情况下是没有新建文本这个菜单的，我们自己通过这个工具添加一下试试：

[![enter description here](./images/02.webp)](https://images.payloads.online/2019ecba-4f5f-11ec-8af4-00d861bf4abb.png)

配置一下命令：

[![enter description here](./images/03.webp)](https://images.payloads.online/20587ad4-4f5f-11ec-ae0f-00d861bf4abb.png)

这里有几个变量介绍一下：

- %d 当前目录
- %f 当前选择的文件（单个）
- %F 当前选择的所有文件
- %b 当前文件
- &mldr;&mldr;

剩下的自己摸索，以上的已经够用了

[![enter description here](./images/04.webp)](https://images.payloads.online/20a93f28-4f5f-11ec-835e-00d861bf4abb.png)

点击保存以后，我们就可以使用了

[![enter description here](./images/05.webp)](https://images.payloads.online/20e51df4-4f5f-11ec-b39e-00d861bf4abb.png)

## 0x02 Nmap自动导入目标扫描

新建一个Document.txt，里面写入"192.168.3.1"

我们在菜单里新建一个动作：

[![enter description here](./images/06.webp)](https://images.payloads.online/211eba64-4f5f-11ec-891b-00d861bf4abb.png)

解读一下：

```
/usr/bin/gnome-terminal

-x bash -c "/usr/bin/nmap -iL %f -oN %d/NmapScan10000Result.txt -A;bash"
```

这个参数是用于创建一个新的终端，并且执行Nmap。最后的`;bash`很重要，是用于保留终端不被关闭而写的

[![enter description here](./images/07.webp)](https://images.payloads.online/216ad7dc-4f5f-11ec-affe-00d861bf4abb.png)

有了这个方式，我们可以自定义很多工具的参数传递，是不是很方便呢？

## 0x04 快捷键

Windows下按`Print Screen`，而Linux需要自己安装软件

安装命令：`sudo apt-get install shutter`

打开系统设置->设备->键盘

[![enter description here](./images/08.webp)](https://images.payloads.online/21aa6884-4f5f-11ec-8a0f-00d861bf4abb.png)

添加一个快捷键，并且输入名称、命令，按下快捷键：

[![enter description here](./images/09.webp)](https://images.payloads.online/21e80ffe-4f5f-11ec-b18a-00d861bf4abb.png)

此时按下快捷键激活截图软件:

[![enter description here](./images/10.webp)](https://images.payloads.online/2221acbe-4f5f-11ec-a62b-00d861bf4abb.png)

## 0x03 参考

- <https://www.omgubuntu.co.uk/2011/12/how-to-add-actions-emblem-support-back-to-nautilus-in-ubuntu-11-10/>
- <https://www.linuxidc.com/Linux/2014-04/100984.htm>
- <https://lira.epac.to/DOCS/nautilus-actions/html/C/nact/nautilus-actions-config-tool.html#introduction>

[←浅谈使用C语言开发服务端漏洞扫描设计](https://payloads.online/archivers/2018-03-20/1/)[华为RIP协议→](https://payloads.online/archivers/2015-11-20/2/)
