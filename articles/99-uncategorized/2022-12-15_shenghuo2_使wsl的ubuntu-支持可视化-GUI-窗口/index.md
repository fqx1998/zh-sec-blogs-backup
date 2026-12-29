---
title: 使wsl的ubuntu 支持可视化(GUI)窗口
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/174
published_at: '2022-12-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hugo
- FixIt
- 知识
- 日常
summary: '起因用着wsl的Ubuntu的时候，在遇到这种出现可视化界面弹出窗口的时候 因为没有显示设备可以给他输出，会报错 1 _tkinter.TclError: no display name and no $DISPLAY environment
  variable 解决方法因为WSL子系统与Windows的图形显示环境没有...'
license: 版权归原作者所有
content_hash: sha256:8ddeb5c051faa8a1b89d865b50adf64453fdce7bed803a8fce2abfb9bdfc4f91
---

> **原文标题**：使wsl的ubuntu 支持可视化(GUI)窗口
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/174>
> **发布日期**：2022-12-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-27，文中内容可能已过时。

## 起因

用着wsl的Ubuntu的时候，在遇到这种出现可视化界面弹出窗口的时候

因为没有显示设备可以给他输出，会报错

```gdscript3
_tkinter.TclError: no display name and no $DISPLAY environment variable
```

[![image-20221215193105322](./images/01.webp)](https://file.shenghuo2.top/typecho/202212151931459.png?size=large)

## 解决方法

因为WSL子系统与Windows的图形显示环境没有直接连接

所以用一个软件作为图形显示环境(显示屏) 就可以了

### 下载

这里我用的是Xming X Server for Windows

一个开源的在 Microsoft Windows 操作系统上运行 X Window System的软件

<https://sourceforge.net/projects/xming/>

### 安装

[![image-20221215200539181](./images/02.webp)](https://file.shenghuo2.top/typecho/202212152005243.png?size=large)

这一步选不装ssh就行，反正wsl用不到PuTTY

他会安装XLaunch和Xming Server

### 运行

点击XLaunch,推荐选Mutiple windows，多窗口

他会在后台运行，你弹出一个 他会出现一个刚好大小的窗口

[![image-20221215201818731](./images/03.webp)](https://file.shenghuo2.top/typecho/202212152018786.png?size=large)

display number是你从wsl向设备连接的设备号

下一步不用改

[![image-20221215201920697](./images/04.webp)](https://file.shenghuo2.top/typecho/202212152019750.png?size=large)

[![image-20221215201929362](./images/05.webp)](https://file.shenghuo2.top/typecho/202212152019408.png?size=large)

第三步选上No Access Control，就不用在每次弹窗都提示了

完成即可

### 配置Ubuntu部分

#### 安装xfce4

什么是xfce4

> *Xfce*是一个自由软件，运行在类Unix操作系统 （如Linux、FreeBSD 和 Solaris）上，提供轻量级桌面环境。*Xfce*快速、轻量，界面美观和对用户友好。*Xfce*由独立的软件组件构成，可根据需要单独使用或者组合在一起提供计算机图形桌面环境的全面功能。

安装命令

```
apt install xfce4
```

安装过程中，遇到这个窗口选默认就可以

[![image-20221215202941783](./images/06.webp)](https://file.shenghuo2.top/typecho/202212152029845.png?size=large)

然后修改你的shell的设置文件

比如你用的shell是bash，就修改~/.bashrc

我用的是zsh，修改~/.zshrc

任意地方添加一行

```gdscript3
export DISPLAY=$(cat /etc/resolv.conf | grep nameserver | awk '{ print $2 }'):0;
```

这是连接你的Windows 主机地址

> 如果报错连不上的话，可以用cmd再找WSL那条的IP地址
>
> 输入ipconfig
>
> [![image-20221215204426682](./images/07.png)](https://file.shenghuo2.top/typecho/202212152044754.png?size=large)
>
> 然后填export DISPLAY=你的IP:0;

然后退出编辑就行

### 运行

输入zsh再次启动加载终端就能生效了

[![image-20221215204911190](./images/08.webp)](https://file.shenghuo2.top/typecho/202212152049263.png?size=large)

查看效果
