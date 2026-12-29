---
title: 【软件分享】wirelesskeyview
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/abfca8db
published_at: '2021-09-15'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags:
- Windows
- wifi
summary: 这是一个显示windows 连接的wifi密码的工具。 昨天我同学让我帮他破解家里的WiFi密码。 然后我在网上一顿乱搜，找到了Is the wifi password stored somewhere in w
license: 版权归原作者所有
content_hash: sha256:63aa2ded1ab6517dea04eabdc226caf345f9b5525c294cb8b240eb4b730f51b1
---

> **原文标题**：【软件分享】wirelesskeyview
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/abfca8db>
> **发布日期**：2021-09-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这是一个显示windows 连接的wifi密码的工具。

昨天我同学让我帮他破解家里的WiFi密码。

然后我在网上一顿乱搜，找到了[Is the wifi password stored somewhere in windows-7?](https://superuser.com/questions/424624/is-the-wifi-password-stored-somewhere-in-windows-7)这篇文章。然后就开始翻注册表，却并没有找到。就当我快要放弃时，看到网上有说存在 `C:\ProgramData\Microsoft\Wlansvc\Profiles\Interfaces\[Interface GUID]`中的，然后打开发现真的有文件！

![image-20210915083927441](./images/01.webp)

image-20210915083927441

嘛。。。密码是加密了的。。。

然后就有人推荐了[WirelessKeyView](http://www.nirsoft.net/utils/wireless_key.html)。一打开还真可以！

![image-20210915084327245](./images/02.webp)

image-20210915084327245

发现这个软件支持从其他Windows系统上读取

![image-20210915084528443](./images/03.webp)

image-20210915084528443

然后回家我在我家的电脑上尝试了一下：

> 第一步，重启至启动盘

> 第二步，选择文件夹，选择文件

> 大功告成！

下载地址

[wirelesskeyview-x64.zip](https://wwe.lanzoui.com/iO0Npu16r3c)
