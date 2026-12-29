---
title: windows server 安装不上网卡驱动
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/70
published_at: '2022-03-05'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Hugo
- FixIt
- 知识
summary: 简述昨天折腾了一天联想的小主机m73 因为装了Windows server系统 不提供网卡驱动 就死活装不上 最后查到这一篇帖子 改了驱动签名才行 https://blog.workinghardinit.work/2017/06/19/installing-intel-i211-i217v-i218v-i219v-d...
license: 版权归原作者所有
content_hash: sha256:f0406b456e4a1bfa637ad3cbd031e94330e7d672aaa1756fbc3f1f617fcbcf4c
---

> **原文标题**：windows server 安装不上网卡驱动
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/70>
> **发布日期**：2022-03-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

## 简述

昨天折腾了一天联想的小主机m73

因为装了Windows server系统 不提供网卡驱动 就死活装不上

最后查到这一篇帖子 改了驱动签名才行

<https://blog.workinghardinit.work/2017/06/19/installing-intel-i211-i217v-i218v-i219v-drivers-windows-server-2016-eufi-boot/>

## 安装流程

通过神奇的方式我查到了网卡驱动的型号

下载地址 [https://www.driverscape.com/download/intel(r)-ethernet-connection-i217-v](https://www.driverscape.com/download/intel%28r%29-ethernet-connection-i217-v)

解压出来 留作备用

然后去设备管理器看那个装不上驱动的网卡的详细信息

[![硬件id.png](http://blog.shenghuo2.top/usr/uploads/2022/03/4203515575.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/4203515575.png?size=large)

打开powershell 确定驱动文件是哪个

```
Get-ChildItem -Path “E:\eeee\Compass\RarSFX0\PRO1000\Winx64\NDIS65” `
-recurse | Select-String -pattern "ven_8086&dev_153B" | group path | select name
```

[![powershell.png](http://blog.shenghuo2.top/usr/uploads/2022/03/3209504664.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/3209504664.png?size=large)

打开这个文件 将`[ControlFlags]`这一项里面的内容全部删掉

然后将`[Intel.NTamd64.10.0.1]`里面的内容全部复制到`[Intel.NTamd64.10.0]`项中

保存 就可以拷贝到服务器上安装了

**开启测试模式**

在cmd中输入这两行后重启系统就可以进入测试模式 以免提示驱动签名不符

```
bcdedit /set TESTSIGNING ON
bcdedit /set nointegritychecks OFF
```

右键安装 弹出的警告选择忽略即可

*终于在晚上十一点五十装上了驱动 （水篇博客睡觉）*
