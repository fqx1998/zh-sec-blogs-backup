---
title: 【从无到有】qira在Ubuntu 18.04下的安装&使用
author: c10udlnk
blog_name: c10udlnk' Blog
blog_url: https://c10udlnk.top/
source_url: https://c10udlnk.top/p/toolsOf-Qira-on-ubuntu-1804
published_at: '2020-12-19'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- Reverse
- zero2one/入门
summary: 【从无到有】qira在Ubuntu 18.04下的安装&使用
license: 版权归原作者所有
content_hash: sha256:fe3832d6c568dcf9c000367fe32ce53643609a70c4a5b3bed921bae21a8fec0b
---

> **原文标题**：【从无到有】qira在Ubuntu 18.04下的安装&使用
> **作者 / 博客**：c10udlnk（[c10udlnk' Blog](https://c10udlnk.top/)）
> **原文链接**：<https://c10udlnk.top/p/toolsOf-Qira-on-ubuntu-1804>
> **发布日期**：2020-12-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

有大佬安利了qira这款可回溯的调试器，于是试图在wsl上装（ubuntu 18.04），无奈在18.04上安装时的报错基本没找到什么有效的解决方法（甚至还找到明确说18.04装不了的说法），又懒得装16.04，于是只好试图自己摸索解决问题，幸好通过硬看源码解决了各种坑hhhh。

> 环境：WSL2(ubuntu 18.04)

# 安装

直接跟着[qira官网](http://www.qira.me/)里提供的安装输入即可。

```shell
cd ~/ && wget -qO- https://github.com/geohot/qira/archive/v1.3.tar.gz | tar zx && cd qira-1.3 && ./install.sh
```

当然传说中必不可能装上的18.04并不会这么简单（。

在走`./install.sh`这一步的时候就会开始踩坑了。

# 修改文件避坑

配置文件修改commit：[修改qira配置文件 · c10udlnk/someFixedConfigs@c42a3b7](https://github.com/c10udlnk/someFixedConfigs/commit/c42a3b7932167a93659a33e0831f6bed3b62fe71)

## 报错static declaration of ‘memfd_create’ follows non-static declaration

按链接的上半部分修改qira-1.3/tracers/qemu/qemu-2.5.1/util/memfd.c文件，再次运行`./install.sh`。

![](./images/01.webp)

## 报错dereferencing pointer to incomplete type ‘struct ucontext’

按链接的下半部分修改qira-1.3/tracers/qemu/qemu-2.5.1/user-exec.c文件，再次运行`./install.sh`。

![](./images/02.webp)

# 使用参考

- [qira官网](http://www.qira.me/)
- [ida+qira 记录 - 简书](https://www.jianshu.com/p/bb1e4d913cf1)
