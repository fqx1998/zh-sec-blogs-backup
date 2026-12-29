---
title: linux安装screenfetch
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/9196.html
published_at: '2018-11-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
summary: screenFetch 是一个能够在截屏中显示系统/主题信息的命令行脚本。它可以在 Linux，OS X，FreeBSD 以及其它的许多类Unix系统上使用。
license: 版权归原作者所有
content_hash: sha256:87fc8ff6a53a14a85832857f2d0160811db2123e83693aea9137ab19d3d799cd
---

> **原文标题**：linux安装screenfetch
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/9196.html>
> **发布日期**：2018-11-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

screenFetch 是一个能够在截屏中显示系统/主题信息的命令行脚本。它可以在 Linux，OS X，FreeBSD 以及其它的许多类Unix系统上使用。

# Ubuntu系

```shell
apt-get install screenfetch
```

如果源里面没有这个软件，可以采用如下方法：

```shell
wget https://github.com/KittyKatt/screenFetch/archive/master.zip
unzip master.zip
sudo mv screenFetch-master/screenfetch-dev /usr/bin/screenfetch
```

如图

![](./images/01.webp)

# RHEL系

如图

![](./images/02.webp)
