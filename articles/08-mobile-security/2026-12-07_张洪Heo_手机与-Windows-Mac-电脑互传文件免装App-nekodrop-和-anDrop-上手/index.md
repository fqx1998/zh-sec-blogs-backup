---
title: 手机与 Windows Mac 电脑互传文件免装App：nekodrop 和 anDrop 上手
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/4nof3lib.html
published_at: '2026-12-07'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- 评测
- 教程
- 软件
- Mac
- Windows
- 安卓
summary: 手机里的文件弄到电脑上，我之前一直用 LocalSend。开源免费，同一局域网里点对点直传，不绕服务器，速度够快，Windows、Mac、安卓、iOS 都能用。缺点是每台设备都得装 App，借别人手机传个东西，先得让对方装软件；iOS
  上还要开本地网络权限，换台设备再来一次。 数据线也用过，安卓要切 MTP，iPhon...
license: 版权归原作者所有
content_hash: sha256:7bc0931e7bf91bc7744fc37b767a35caf170f3a87833cd7574f6dfb816eb0b85
---

> **原文标题**：手机与 Windows Mac 电脑互传文件免装App：nekodrop 和 anDrop 上手
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/4nof3lib.html>
> **发布日期**：2026-12-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

手机里的文件弄到电脑上，我之前一直用 LocalSend。开源免费，同一局域网里点对点直传，不绕服务器，速度够快，Windows、Mac、安卓、iOS 都能用。缺点是每台设备都得装 App，借别人手机传个东西，先得让对方装软件；iOS 上还要开本地网络权限，换台设备再来一次。

数据线也用过，安卓要切 MTP，iPhone 每次插上都得点信任，电脑还得装驱动。网盘要先传上去再下下来，几十兆的东西没必要这么折腾。

苹果自家的 AirDrop 在同生态里最省事，拖过去就完事。跨到 Windows，或者手机是安卓，AirDrop 就用不了。厂商的互传功能只服务自家电脑端：小米要装小米互联，华为要装鸿蒙星河互联，OPPO 有自己的。每台电脑都得配一个厂商客户端，装完还不一定互相认。

这两个项目的做法是手机用系统自带的互传，电脑端补一个接收端，手机不用额外装东西。Windows 上装 nekodrop，Mac 上装 anDrop。

## nekodrop：Windows 直接出现在隔空投送列表里

nekodrop 直接让 Windows 用笔记本自带的无线网卡跑苹果的 AWDL 协议。iPhone 的隔空投送列表里会多出一台 Windows 电脑，跟另一台 Mac 没区别。官方实测双向 53 MB/s，846 MB 的文件 16 秒左右传完，0 丢包；这个数字是 Intel AX201 + Windows 11 + v2.2.9+ 开高吞吐模式测出来的，其他网卡会低一些。

除了 AirDrop，它还能接这几家：安卓互传联盟实测过的有 OPPO、一加、真我；小米互传首次要在 nekodrop 里扫码登录一次小米账号，之后同一局域网自动发现，不用每次扫。Google Quick Share 接收前要核对两端验证码，手机端接收范围得设成所有人，Wi-Fi Direct 和联系人模式还不支持。华为分享是基于 anDrop 的实现，README 里明确写了尚未在 Windows 上用华为设备实机验证。

它支持的网卡很窄：Intel AX201、AX211、AX200/AX210，Realtek RTL8852CE，还有 MediaTek MT7902、MT7925 这几款，列表外的跑不了 AWDL。它会临时接管无线网卡驱动。速度上，Realtek RTL8852CE 按需模式约 24.5 MB/s，MediaTek MT7902 约 15 MB/s。

安装前官方建议先建系统还原点。出问题就用开始菜单里的 nekodrop - restore Windows Wi-Fi，把网卡还给 Windows 原厂驱动。

![nekodrop 雷达界面](./images/01.webp)

![用 nekodrop 发送文件](./images/02.webp)

## anDrop：Mac 接收互传联盟与华为分享文件

anDrop 是 macOS 上的菜单栏应用，纸飞机图标常驻。它支持互传联盟和华为分享，手机端同样免装 App、免登录、免数据线。两台设备开蓝牙，连同一个 Wi-Fi 就能收发。

下载 dmg 装好、按提示授权，就能从手机发文件到 Mac。手机打开自带的互传，选 Mac，Mac 这边在通知栏点确认，文件默认存到下载文件夹。同名文件会加序号，不覆盖已有的。

发送方向是在 Finder 里右键文件，服务 → 通过 anDrop 发送原始文件。这个入口直接传原文件，保留照片的拍摄日期和位置信息。普通共享菜单可能在交给 anDrop 前把 HEIC 转成 JPEG，想保留格式得选选项 → 格式 → 当前。1.3.8 加了自动把收到的媒体导入「照片」，默认关闭，开了之后照片、视频、实况照片都会进去，原始文件仍然留在下载目录。

设置里可以切「仅限受信任的设备」或「所有人」，前者会拒掉未登记设备的传输请求。受信任设备默认自动接收，也能改成每次确认。这个信任是按协议发送者 ID 做的本机登记，跟账号配对无关；华为那边存的是传输公钥的摘要，公钥变了要重新登记一次。

1.3.8 只提供 Apple Silicon 的 dmg，要求 macOS 14 以上，没有 Intel 安装包。官方实测过的机型是 OPPO Find X9 Pro、OPPO Pad 4 Pro，以及华为 Pura 70（鸿蒙 7）的双向传输和哈希校验。小米、vivo、荣耀还没实机验证。鸿蒙星河互联同时开着会干扰设备发现和传输，建议先退出再用 anDrop。

![anDrop 的设备列表](./images/03.webp)

![在 Finder 里用 anDrop 发送原始文件](./images/04.webp)

## 哪些组合能用

Windows 电脑配 iPhone、iPad 或 Mac，走 nekodrop 的原生 AirDrop，对端什么都不用装。Windows 配小米，用 nekodrop 的小米互传，首次扫码登录一次。

Mac 配 OPPO、一加、真我，走 anDrop 的互传联盟；Mac 配华为，走华为分享。Mac 配 iPhone 直接用系统自带的 AirDrop，用不上这两个项目。

Windows 配小米的免二维码接收还受澎湃 OS Wi-Fi Direct 限制；Google Quick Share 不支持 Wi-Fi Direct 和联系人模式；华为分享在 nekodrop 上没做 Windows 实机验证。nekodrop 有个跨生态中继，能把 Windows 当成本地中转站，按规则把 AirDrop 收到的文件转发到互传联盟或 LocalSend，但 Quick Share 和华为分享不参与。

两个项目都开源免费，nekodrop 是 GPL-2.0，anDrop 是 GPL-3.0-only。

## 备选：微信输入法的隔空传送

设备不在兼容表里的话，可以试试微信输入法的「隔空传送」。它要手机和电脑两端都装微信输入法：手机上加成输入法，电脑上装 Windows 或 Mac 客户端，用匹配码把两台设备关联起来。之后在输入法里点「隔空传送」进入发送页面，走局域网，不耗流量。跨网络时得扫码建临时连接。

![微信输入法 Mac 客户端菜单里的隔空传送](./images/05.webp)

跨设备复制粘贴目前只支持文本和图片，视频、文档、压缩包得进隔空传送页面手动发。我已经在用微信输入法，传这些文件不用再装新东西。

## 上手前先对兼容表

接管网卡驱动或者系统网络组件，这事本身就有风险。nekodrop 的安装说明反复强调先建还原点，anDrop 从 1.3.0 起开了沙盒，文件访问限于应用容器、下载目录和你手动授权的文件夹，权限边界相对清楚。

装之前先对兼容表。Windows 上打开设备管理器 → 网络适配器 → 网卡属性 → 详细信息 → 硬件 ID，复制第一条去对 nekodrop 的列表；不在列表里就用 LocalSend 兜底。Mac 这边先确认是 Apple Silicon、系统到 14。

项目地址：

<https://github.com/zheznanohana/nekodrop>

<https://github.com/TakeruF/androp>
