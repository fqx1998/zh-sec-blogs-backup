---
title: 第零幕：启程——准备环境
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/operating-system/chapter-0/prepare.html
published_at: '2026-03-31'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- limine
- bootloader
summary: 序 我们不再深入探讨繁琐的启动流程，而是用一种尽可能快的方式来构建好我们的内核bootloader，让我们能早些看到我们的内核跑起来。 准备 为了构造我们的kernel，我们需要准备一些必要的工具。目前我们需要的工具有：gcc
  make git qemu。期间如果需要其他工具，请自行安装，此处不再赘述。既然你选择阅读这...
license: 版权归原作者所有
content_hash: sha256:ea068076326c0e0f8ff2b8ea3872e5713143c35269ddbf619c8d9d62436948a1
---

> **原文标题**：第零幕：启程——准备环境
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/operating-system/chapter-0/prepare.html>
> **发布日期**：2026-03-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/3/31大约 1 分钟操作系统bootloaderlimine

---

##

我们不再深入探讨繁琐的启动流程，而是用一种尽可能快的方式来构建好我们的内核bootloader，让我们能早些看到我们的内核跑起来。

##

为了构造我们的kernel，我们需要准备一些必要的工具。目前我们需要的工具有：**gcc** **make** **git** **qemu**。期间如果需要其他工具，请自行安装，此处不再赘述。既然你选择阅读这份学习笔记，我们默认你拥有最基本的自行解决问题以及信息搜集与整合的能力。

由于笔者是Arch Linux环境，所以这里只讲述Arch Linux上这些工具的安装方式。其他环境请自行STFW，或者ATFA。

首先更新pacman本地数据库：

```bash
sudo pacman -Syu
```

等待更新完成后，然后安装前面提到的这些工具链。

```bash
sudo pacman -S gcc make git qemu-full
```

安装好后，找一个自己喜欢的位置，把limine的C框架拉到本地。

```bash
git clone https://codeberg.org/Limine/limine-c-template-x86-64.git
```

下拉完成后，进入limine工程目录。

```bash
cd limine-c-template-x86-64
```

然后make all进行编译测试。期间可能会下载别的内容，不要惊讶。

```bash
make all
```

之后make run用qemu运行。

不出意外的话，我们就会看到qemu窗口成功弹出，并且在过了一小会之后成功显示了一个彩色页面，这就说明我们下拉的limine框架工作正常，可以进行后续内核的编写了。

![成功引导的画面](./images/01.webp)

成功引导的画面

最近更新: 2026/4/4 16:10

贡献者: sunsi

[下一页

第一幕：冰冷启动](/study/operating-system/chapter-0/begin.html)
