---
title: VMware傻瓜式安装教程 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/vmwaresha-gua-shi-an-zhuang-jiao-cheng
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 新手入门
summary: VMware安装教程 通常，我们使用windows系统，但在学习过程中我们需要用到linux系统该如何是好呢？ 再买一个电脑？装双系统？显然不&
license: 版权归原作者所有
content_hash: sha256:23f50a1c123abb7da686db9813a1ab7c110a1e288d187657bb6f3e9c037ad1b4
---

> **原文标题**：VMware傻瓜式安装教程 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/vmwaresha-gua-shi-an-zhuang-jiao-cheng>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# VMware安装教程

通常，我们使用windows系统，但在学习过程中我们需要用到linux系统该如何是好呢？

再买一个电脑？装双系统？显然不太现实。

通常，我们在使用windows系统的同时，为了方便，我们选择使用虚拟机。

常见的虚拟机有**wsl**、**VMware Workstation**、**VirtualBox**、**QEMU**等

作为新手入门，`VMware` 是不二之选，下面我们来介绍安装及使用过程

## 下载安装包

`VMware Workstation Pro`现如今[官网](https://www.vmware.com/)下载安装包需要注册登录，比较麻烦，按需可以自行去获取最新版

下面我将根据我提供的**VMware-workstation-full-17.0.0-20800274**进行详细安装讲解

## 安装

双击安装包

![屏幕截图 2024-09-12 231505](https://oss.n0o0b.com/img/202409130146047.png)

点击是

![屏幕截图 2024-09-13 012531](https://oss.n0o0b.com/img/202409130147086.png)

点击`我接受许可协议中的条款`，并点击下一步

![image-20240913014907143](https://oss.n0o0b.com/img/202409130149179.png)

点击`更改...`

![image-20240913015012818](https://oss.n0o0b.com/img/202409130150855.png)

更改安装位置，建议不要放c盘，容量大当我没说

![image-20240913015108574](https://oss.n0o0b.com/img/202409130151609.png)

个人比较喜欢直接把C改成D

![image-20240913015221165](https://oss.n0o0b.com/img/202409130152194.png)

下一步

![image-20240913015259910](https://oss.n0o0b.com/img/202409130152949.png)

下一步

![image-20240913015326939](https://oss.n0o0b.com/img/202409130153972.png)

安装

![image-20240913015343867](https://oss.n0o0b.com/img/202409130153899.png)

点击许可证

![image-20240913015403599](https://oss.n0o0b.com/img/202409130154628.png)

输入许可证，并点击输入

> MC60H-DWHD5-H80U9-6V85M-8280D
> 4A4RR-813DK-M81A9-4U35H-06KND
> NZ4RR-FTK5H-H81C1-Q30QH-1V2LA
> JU090-6039P-08409-8J0QH-2YR7F
> 4Y09U-AJK97-089Z0-A3054-83KLA

![image-20240913015528706](https://oss.n0o0b.com/img/202409130155733.png)

点击完成，至此安装完毕

## 使用教程

我们打开虚拟机，发现空空如也

![image-20240913015743434](https://oss.n0o0b.com/img/202409130157526.png)

VMware只是虚拟机载体，里面并无系统，我们还需要下载相应系统镜像进行导入。

### 镜像下载

本篇以kali举例

正常，我们可以去kali官网下载镜像

点击`DOWNLOAD`

![image-20240913020209388](https://oss.n0o0b.com/img/202409130202877.png)

点击`Installer Images`

![image-20240913020245362](https://oss.n0o0b.com/img/202409130202612.png)

点击下载图标

![image-20240913020328214](https://oss.n0o0b.com/img/202409130203356.png)

正常下载是以`.iso`后缀的镜像文件

如遇下载过慢，可使用国内镜像源

以下以清华源举例：[清华大学开源软件镜像站 | Tsinghua Open Source Mirror](https://mirrors.tuna.tsinghua.edu.cn/#)

![image-20240913020720741](https://oss.n0o0b.com/img/202409130207890.png)

如图

![image-20240913020756243](https://oss.n0o0b.com/img/202409130207363.png)

## 导入镜像

打开VMware虚拟机

![image-20240913020914141](https://oss.n0o0b.com/img/202409130209250.png)

点击自定义，点击下一步

![image-20240913021025096](https://oss.n0o0b.com/img/202409130210140.png)

选择相应VMware版本，默认当前VMware版本，注意兼容

![image-20240913021110769](https://oss.n0o0b.com/img/202409130211822.png)

选择`安装程序光盘映像文件(iso)`，并点击浏览

![image-20240913021537664](https://oss.n0o0b.com/img/202409130215693.png)

选择下载的iso镜像文件

![屏幕截图 2024-09-13 013119](https://oss.n0o0b.com/img/202409130216982.png)

点击下一步

![屏幕截图 2024-09-13 013122](https://oss.n0o0b.com/img/202409130216011.png)

客户机操作系统选择`Linux`，版本选择`Debian 11.x 64位`

> 根据镜像选择，由于kali 2024.3是基于Debian的，所以选择如下

![image-20240913021721890](https://oss.n0o0b.com/img/202409130217925.png)

虚拟机名称随意，最好能说明该系统是什么系统，浏览选择虚拟机位置

![image-20240913022117503](https://oss.n0o0b.com/img/202409130221547.png)

选择虚拟机储存位置，切勿储存在小容量硬盘(如C盘)

![屏幕截图 2024-09-13 014048](https://oss.n0o0b.com/img/202409130222316.png)

选择处理器配置，根据电脑性能以及需求选择，后期可更改

![屏幕截图 2024-09-13 014222](https://oss.n0o0b.com/img/202409130224837.png)

选择虚拟机内存，根据电脑性能以及需求选择，后期可更改

![屏幕截图 2024-09-13 014230](https://oss.n0o0b.com/img/202409130225095.png)

根据实际场景应用选择，新手选默认NAT，基本都有网

![屏幕截图 2024-09-13 014242](https://oss.n0o0b.com/img/202409130226973.png)

下一步

![屏幕截图 2024-09-13 014248](https://oss.n0o0b.com/img/202409130227595.png)

下一步

![屏幕截图 2024-09-13 014251](https://oss.n0o0b.com/img/202409130227516.png)

默认创建虚拟磁盘，可以选择物理磁盘

> 没试过，也许跟wsl /mnt 挂载一样？

![屏幕截图 2024-09-13 014255](https://oss.n0o0b.com/img/202409130227372.png)

最大磁盘大小，建议40GB+，单个文件或多个文件根据物理硬盘性能选择

> 并非实际占用40GB

![image-20240913023004400](https://oss.n0o0b.com/img/202409130230436.png)

下一步

![屏幕截图 2024-09-13 014556](https://oss.n0o0b.com/img/202409130232026.png)

完成

![屏幕截图 2024-09-13 014602](https://oss.n0o0b.com/img/202409130232504.png)

## 启动虚拟机初始化系统

以下仅对于kali2024.3，较为繁琐

点击开启此虚拟机

![image-20240913033455841](https://oss.n0o0b.com/img/202409130334972.png)

如有如下显示，选择确定

![image-20240913024123204](https://oss.n0o0b.com/img/202409130241314.png)

进入BIOS，ENTER回车选择第一个

![image-20240913024428149](https://oss.n0o0b.com/img/202409130244250.png)

选择需要的语言

> ps.群里那个俄语捣乱的，你选俄语

![image-20240913024616109](https://oss.n0o0b.com/img/202409130246150.png)

我六级没考，我选中文

> 尽量选英文，对于计算机术语理解有帮助

![image-20240913024755015](https://oss.n0o0b.com/img/202409130247057.png)

选择相应地区

![image-20240913024923305](https://oss.n0o0b.com/img/202409130249358.png)

![image-20240913024937857](https://oss.n0o0b.com/img/202409130249899.png)

等待

输入主机名，随便起

![image-20240913025133887](https://oss.n0o0b.com/img/202409130251938.png)

继续

![image-20240913025232832](https://oss.n0o0b.com/img/202409130252878.png)

根据提示操作

![image-20240913025253832](https://oss.n0o0b.com/img/202409130252888.png)

![image-20240913025334334](https://oss.n0o0b.com/img/202409130253383.png)

输入密码

![image-20240913025605581](https://oss.n0o0b.com/img/202409130256621.png)

分区导向，如下图选择操作

![image-20240913025818123](https://oss.n0o0b.com/img/202409130258167.png)

![image-20240913025439652](https://oss.n0o0b.com/img/202409130254709.png)

![image-20240913025845097](https://oss.n0o0b.com/img/202409130258145.png)

![image-20240913025855092](https://oss.n0o0b.com/img/202409130258135.png)

![image-20240913025903377](https://oss.n0o0b.com/img/202409130259432.png)

选择是

![image-20240913025921345](https://oss.n0o0b.com/img/202409130259391.png)

等待安装

选择需要安装的程序

![image-20240913030117949](https://oss.n0o0b.com/img/202409130301997.png)

![image-20240913030156273](https://oss.n0o0b.com/img/202409130301331.png)

> 等待过程中不禁吐糟一句，现在安装kali这么繁琐了吗，以前的版本三两步解决

选择是

![image-20240913031346197](https://oss.n0o0b.com/img/202409130313261.png)

选择`/dev/sda`

![image-20240913031349454](https://oss.n0o0b.com/img/202409130313507.png)

继续

![image-20240913031525420](https://oss.n0o0b.com/img/202409130315470.png)

自动重启

![image-20240913031614175](https://oss.n0o0b.com/img/202409130316376.png)

输入之前设置用户名密码进入

![image-20240913031633791](https://oss.n0o0b.com/img/202409130316353.png)

进入桌面

![image-20240913031722308](https://oss.n0o0b.com/img/202409130317640.png)

### 装VMware Tools

VMware Tools用于虚拟机与物理机交互，比如复制粘贴传输文件显示适配等

一般未安装VMware Tools会有如下弹窗

![image-20240913031759174](https://oss.n0o0b.com/img/202409130317234.png)

若无，则可以在如下位置进行安装

![image-20240913032050316](https://oss.n0o0b.com/img/202409130320372.png)

点击安装Tools后桌面会生成一个VMware Tools驱动器

![image-20240913032208270](https://oss.n0o0b.com/img/202409130322573.png)

点击进去

![image-20240913032344524](https://oss.n0o0b.com/img/202409130323572.png)

解压VMware Tools

> 不会指令解压没关系，双击，拖到桌面去
>
> ![image-20240913032937007](https://oss.n0o0b.com/img/202409130329074.png)

打开解压后的文件夹

![image-20240913033018659](https://oss.n0o0b.com/img/202409130330723.png)

右键选择Open Terminal Here

![image-20240913033109474](https://oss.n0o0b.com/img/202409130331539.png)

执行如下

```sh
./vmware-install.pl
```

![image-20240913033244192](https://oss.n0o0b.com/img/202409130332238.png)

安装完毕
