---
title: Mac 上 HP 打印机提示缺纸的排查：AirPrint 广播与 PPD 进纸盒
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/1e3zgzcn.html
published_at: '2026-12-07'
archived_at: '2027-01-02'
category: 81-essays-life
tags:
- 教程
- Mac
- 运维
summary: 纸盒塞得满满的，打印机面板指示灯正常，Mac 和 iPhone 却一起报缺纸。更烦的是手机发起打印后压根没进队列。折腾了二十分钟，两个问题根子不一样，但都落在打印机的 CUPS 配置上。 升级到 macOS 27 之后问题是在升级到
  macOS 27 之后冒出来的。这份 PPD 是 2016 年的，系统换了驱动没换，状...
license: 版权归原作者所有
content_hash: sha256:6846989395f1bf62a445e5d190874d744646f90bdb35ab436e103eebf4a83e21
---

> **原文标题**：Mac 上 HP 打印机提示缺纸的排查：AirPrint 广播与 PPD 进纸盒
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/1e3zgzcn.html>
> **发布日期**：2026-12-07 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

纸盒塞得满满的，打印机面板指示灯正常，Mac 和 iPhone 却一起报缺纸。更烦的是手机发起打印后压根没进队列。折腾了二十分钟，两个问题根子不一样，但都落在打印机的 CUPS 配置上。

## 升级到 macOS 27 之后

问题是在升级到 macOS 27 之后冒出来的。这份 PPD 是 2016 年的，系统换了驱动没换，状态翻译对不上也就不奇怪。

## 手机打印没进队列

先看 CUPS 的错误日志，手机每次请求都是同一条：client-error-not-authorized，卡在 Create-Job。作业根本没提交上来。

我从本机投了个测试作业，秒进队列。CUPS 收作业的能力没问题，卡点在手机到 CUPS 这段。

之前为了隔空打印，在 Mac 上起过一个 airprint_bridge，用 dns-sd -R 把两台打印机广播成 _ipp._tcp。plist 和启动脚本都还在，launchctl 里却找不到这个服务，早停了。

系统级的 LaunchDaemon 要 sudo 密码，我这边拿不到，就复用了原来的启动脚本建了个用户级 LaunchAgent。广播起来了，手机也搜得到，打印还是 not-authorized。

对比两条广播的 TXT 记录才看出问题。脚本发的那条缺 air、adminurl、TLS，连 ty 和 product 的引号都是坏的；系统 CUPS 自己发的那条字段完整。手机连的是脚本那条，元数据不全，认证流程对不上。

停掉脚本广播，直接让系统 CUPS 共享这两台打印机，手机打印就通了。

## 缺纸是驱动写进去的

打印能进队列了，缺纸提示还在。

我清掉状态标记，打印一次，它又变回 media-needed-error。日志里没有打印机上报缺纸的记录，这个状态是驱动层写进去的。

翻打印机的 PPD，一份 2016 年的老驱动。里面进纸盒只定义了一个 Manual：

```
*DefaultInputSlot: Manual
*InputSlot Manual/Manual Feed in Tray 1: "<</MediaPosition 4>>setpagedevice"
```

没有 Auto。CUPS 官方的 PPD 扩展规范里，cupsIPPReason 就是把驱动生成的 printer-state-reasons 翻译成界面文案的关键字。规范自带的示例里，进纸盒有 Auto 和 Manual 两项，Auto 对应 ManualFeed false。这份老 PPD 缺了 Auto，每次打印结束回读状态，就把手动进纸盒翻译成 media-needed-error，系统界面不管你是真缺纸还是手动进纸，一律显示「需要纸张」。

<https://apple.github.io/cups/doc/spec-ppd.html>

## 网上的同类情况

纸张尺寸和机器里放的不一致，打印中心会报缺纸。paper-out 信号对应的状态是 media-needed。Mac 按手动进纸发作业时，界面上的 media-needed-error 看着像纸盒空了，其实纸盒有纸。HP 官方的 Paper Mismatch 文档也把纸张尺寸和进纸来源列为排查项。

## 改驱动

原件先备份。在副本里把默认进纸盒改成 Auto，加一个 Auto 选项用 MediaPosition 0，Manual 保留。

PPD 是多语言的，加选项后德、西、法、意、荷五种语言的翻译都得补，我第一次改就栽在这，cupstestppd 直接判 FAIL。补完翻译校验通过，剩下的只有原厂 PPD 本来就有的几条纸张命名 WARN。

应用新 PPD 用 lpadmin -P。我在 _lpadmin 组里，这条命令不需要 sudo：

```
lpadmin -p HP_LaserJet_Professional_M1136_MFP -P /path/to/modified.ppd
```

应用完进纸盒变成 Auto 和 Manual 两项，默认 Auto，IPP 读数是 auto,manual。

最后真打了一张，16 秒出队，警报 none，state-reasons none。之前每打一次必现的缺纸提示没再出现。

要回滚就一条命令：

```
lpadmin -p HP_LaserJet_Professional_M1136_MFP -P ~/Downloads/HP_M1136_PPD_backup_20261207.ppd
```
