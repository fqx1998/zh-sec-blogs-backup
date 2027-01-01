---
title: Ubuntu 与 ICSim 安装二三事
author: Tajang
blog_name: Hack Your Heart
blog_url: https://h4cker.zip/
source_url: https://h4cker.zip/vm
published_at: '2025-09-18'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Ubuntu
- ICSim
summary: 临渊羡鱼，不如退而结网
license: 版权归原作者所有
content_hash: sha256:e48f2c339e8d08b80b8e3eee2e3f78422bb0d42cfe704c00448feb3aedad80ec
---

> **原文标题**：Ubuntu 与 ICSim 安装二三事
> **作者 / 博客**：Tajang（[Hack Your Heart](https://h4cker.zip/)）
> **原文链接**：<https://h4cker.zip/vm>
> **发布日期**：2025-09-18 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![Ubuntu 与 ICSim 安装二三事](./images/01.webp)

![Blur image](./images/01.webp)

Sep 18, 2025

/ Update
Sep 23, 2025

12 min

中文

[Ubuntu](/tags/ubuntu/) /

[ICSim](/tags/icsim/)

更新：我修复了画布两侧出现黑块和撕裂问题，~~官方还没有merge，我建议使用我的版本：https://github.com/TajangSec/ICSim~~，官方已 Merge 我的 PR，使用默认仓库即可

记录一下安装ICSim时候遇到的小问题，提供代码，以后安装Ubuntu也不用一个个字母手敲，主要因为vmware-tools也是未安装的，无法复制。

我在22年就做个ICSim的视频：[【车联网安全-把玩汽车安全模拟器ICSim】 ↗](https://www.bilibili.com/video/BV1GF411K7iY)

现在看来做的很烂，没有字幕，BGM太吵等等，但是那个时候我是完美运行的。

ICSim 我当年用的 Ubuntu 18.04 进行的安装，画面正常，但是现在我用20.04、22.04、24.04、25.04全部出现画布闪烁，出现黑块等等问题。猜测是因为 sdl版本更新，ICSim 没有强制 SDL_RENDERER_PRESENTVSYNC导致

所以这里使用Ubuntu 18.04进行安装

这次遇到的问题一个个解决

第一次设置root密码命令是`sudo passwd`

ubuntu自带nano编辑器，如果这也没有那就要会一点vi编辑：按下 ESC，输入 ggVG 就是全选，按 d 就是删除，按 y 就是复制，小写 p 是光标后粘贴，大写 P 是光标前粘贴，快捷键 Shift + Insert 是粘贴剪切板内容，o新开一行，dd删除空行。

## 1、配置DNS

很多时候配置了国内源，也报错：`Could not resolve mirror.ustc.edu.cn`，这个是因为DNS解析问题，所以需要多配置几个DNS

但是修改完，机器重启后会复原，所以需要断开`/etc/resolv.conf`与`/run/systemd/resolve/stub-resolv.conf` 或 `/run/systemd/resolve/resolv.conf`的链接，删掉这个配置文件就自动断开了。

先备份一下`/etc/resolv.conf`

1、删除默认的DNS配置文件：`sudo rm -f /etc/resolv.conf`

2、新建一个DNS配置文件：`nano /etc/resolv.conf`

写入以下内容：

```
nameserver 223.5.5.5
nameserver 119.29.29.29
nameserver 8.8.8.8
```

3、然后用 `chattr +i` 锁死：

```bash
sudo chattr +i /etc/resolv.conf
```

## 2、Ubuntu 18.04 配置中科大镜像源

编辑下载源：`nano /etc/apt/sources.list`

18.04 的科大源在：[https://mirrors.ustc.edu.cn/help/ubuntu.html#__tabbed_4_4 ↗](https://mirrors.ustc.edu.cn/help/ubuntu.html#__tabbed_4_4)
：

```bash
# 默认注释了源码仓库，如有需要可自行取消注释
deb https://mirrors.ustc.edu.cn/ubuntu/ bionic main restricted universe multiverse
# deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic main restricted universe multiverse

deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-security main restricted universe multiverse
# deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-security main restricted universe multiverse

deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-updates main restricted universe multiverse
# deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-updates main restricted universe multiverse

deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-backports main restricted universe multiverse
# deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-backports main restricted universe multiverse

# 预发布软件源，不建议启用
# deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-proposed main restricted universe multiverse
# deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-proposed main restricted universe multiverse
```

需要其他版本可以切换tab

写完必须更新一下：`sudo apt-get update`

注：有的新版本在文件里只有一句“Ubuntu sources have moved to /etc/apt/sources.list.d/ubuntu.sources”，打开指定的文件发现是格式是另一种，这其实是 DEB822格式，两个文件任写一个都行的，这里贴一个 Ubuntu 24.04的DEB822格式源：

```bash
Types: deb
URIs: https://mirrors.ustc.edu.cn/ubuntu
Suites: noble noble-updates noble-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: https://mirrors.ustc.edu.cn/ubuntu
Suites: noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

注：截止至本文发布日，科大还没有25.04的源，清华镜像站有，需要可以去清华复制一下

## 3、安装 VMware-tools

经常安装后，不能复制，不能随意拉伸窗口，无法全屏虚拟机。原因挺多，还是手动安装吧，很好用

```bash
sudo apt upgrade
sudo apt install open-vm-tools-desktop -y
sudo reboot
```

主要就是这些问题，然后就可以安装 git、curl之类的命令了

## 4、安装常用工具

`sudo apt install 包名` 就行

net-tools、git、gedit、build-essential（后面编译ICSim用的）

## 5、安装 ICSim

1、拉取仓库并进入目录：`git clone https://github.com/zombieCraig/ICSim.git && cd ICSim`

1、安装环境： `sudo apt-get install libsdl2-dev libsdl2-image-dev can-utils`

2、编译项目：`make`

3、设置虚拟网卡：`./setup_vcan.sh`

4、启动仪表盘：`./icsim vcan0`

5、启动控制器：`./controls vcan0`

然后就可以快乐的玩耍了

放一些ICSim的操作按键：

| 功能 | 按键 |
| --- | --- |
| 加速 | 上方向键 |
| 左转向 | 左方向键 |
| 右转向 | 右方向键 |
| 开/关左车门（前）锁 | 右/左shift+A |
| 开/关右车门（前）锁 | 右/左shift+B |
| 开/关左车门（后）锁 | 右/左shift+X |
| 开/关右车门（后）锁 | 右/左shift+Y |
| 开启所有车门锁 | 右shift+左shift |
| 关闭所有车门锁 | 左shift+右shift |

SavvyCAN、caringCaribou之类的工具就不多说了，网上都是的

---

参考文章：

1. [Ubuntu 无法解析域名 ↗](https://blog.csdn.net/danielpei1222/article/details/65452451)
2. [Ubuntu20.04安装VMware Tools详解 ↗](https://blog.csdn.net/dengjin20104042056/article/details/106396644/)
3. [车联网安全入门——ICSim模拟器使用 ↗](https://blog.csdn.net/weixin_66578482/article/details/139398209)
