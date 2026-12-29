---
title: '# 在手机上刷入 kali'
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/IT/kali
published_at: '2021-07-18'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- linux
- kail
- 渗透
- Android
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:8fb6648d958060c9a0a87beb23d2e13c624f635cbd8d149f557eccd92330aff0
---

> **原文标题**：# 在手机上刷入 kali
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/IT/kali>
> **发布日期**：2021-07-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### `在你的任意安卓手机上刷入kali`

在手机上稳定便捷运行 linux

如果你了解过网络安全方面的知识，那你一定会听过 `Kali Linux`  的名字

它被广泛使用于网络攻击，不过分的说，多年来，进攻安全系统一直以 Kali Linux 的系统主导市场。
而 `Kali Linux NetHunter` 则是一款适用于 Android 移动设备的 Kali Linux 渗透测试系统。(但从攻击工具的使用上，ANDRAX 似乎比已经过时的它更加好用)

我是一个高中生，没有什么很厉害等想法，也没有想过黑客之类的东西，只想用手机玩玩 linux，看着指令行，用着电脑的图形页面很惬意。手机已经 root 自然不用去搞 termux 了，我把目光转向 chroot。于是安装了 `linuxdeploy` ，它可以选择不同的 linux 发行版与架构，非常完美，但我不认为它足够稳定。使用目录安装基本只会失败，而使用镜像更加鸡肋。经常挂载失败无法启动镜像，不是实体文件夹，难已备份数据，vnc 启动易死，只要有些东西错误，只能前功尽弃，然后重新安装 linux，又等个一个小时把之前的重新做一遍。

于是，我想到了直接在手机上刷入 linux 的想法，然后发现了 nethunter，起初以为我的手机不支持这东西 (名单里似乎只有一加和谷歌的亲儿子)，逛了几个博客发现，有个通刷包，只是不能使用外接监听网卡。很激动，花了很时间线，最后成功了。

# 在手机上刷入 kali

接下来进入主题，如何在安卓手机上刷人 Kali Linux NetHunter

`注: 本篇文章，只用于技术交流，旨在方便chroot运行linux，任何使用工具照成的后果与本人无关`

作者: `PangBai`
`转载请注明来源`

准备条件

- 一台已 root 的手机 (带 twrp 就不用说了)
- nethunter 通刷包
- 一定的刷机经验
- 备份数据和救砖准备 (其实失败几率很小)

## 下载 kali nethunter

这里给出三个刷机包，请根据需要选择
arm 64 位最新版
 ARM64
arm 32 位最新版
 ARM32
arm 32 位旧版
 ARM32
如果你仅仅想安装一个 linux 请选最后一个链接，包很小，但很多组件是旧的 (upgrade 直接几个 G 给你吃了，还耗了几个小时)

## 安装 kali nethunter

手机关机，再按开机键和音量键，进入 TWRP

![TWRP图](./images/01.webp)

滑动允许修改系统
点击右上的清除按钮，
滑动清除 (其实也许并不是特别需要)
返回主页
点击安装按钮
选择之前下载的 nethunter 包
刷入
等待......(包解压时会耗费很长时间)
最后成功
启动系统
开机动画很炫酷，内心激动不已

![nethunter开机图](./images/02.webp)

开机后与原来的手机没有差别，一样的锁屏，桌面，安卓软件
唯一特殊的是多了几个特别的 APP

## 配置

刷入的 kali 系统，目录在 /data/local/nhsystem/ 下面

新增的安卓软件有以下几个
NetHunter -->kali 系统的控制软件
NetHunter 终端 --> 命令行执行软件
Nethunter vnc -->vnc 链接软件
cSploit --> 移动端便捷的一键渗透工具
Hacker's keyboard --> 键盘，并不好用
还有一些我不知道用途

首先进入 nethunter 终端 弹出对话框
可以选择命令的执行端，果断选 KALI

apt update 发现？？不行，需要换源
去安装目录下更改 etc/apt/sources.list
把内容全部换掉

```java
deb http://mirrors.ustc.edu.cn/kali kali-rolling main non-free contrib
```

然后运行
apt update
如果失败请去百度搜索有关数字签名教程

接下来是启动 vnc 图形页面
打开 Nethunter
点击 VNC Manager
点击 SETUP LOCAL SERVER
设置密码
然后输入以下启动指令

```java
export USER=root
```

打开 VNC 链接软件 (推荐去下载第三方的 vnc，nethunter vnc 不好用)
地址: 127.0.0.1:5901
账号: root
密码：你设置的密码

然后看到了熟悉的桌面

![kali桌面](./images/03.webp)

[linux](/tags/linux/)
 [kail](/tags/kail/)
 [渗透](/tags/%E6%B8%97%E9%80%8F/)
 [Android](/tags/Android/)
