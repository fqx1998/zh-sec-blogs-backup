---
title: Truenas 安装 UT650EGC UPS
author: vuln
blog_name: Ca1s1'Blog
blog_url: https://vuln.top/
source_url: https://vuln.top/posts/truenas-ut650egc-ups
published_at: '2024-03-20'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- UPS
- truenas
summary: 'Truenas 安装 UT650EGC UPS 默认情况下通过web启动ups服务功能，Truenas会报服务出错/run/nut/upsmon.pid: No space left on device 选了好几个驱动也不行，问客服和售后也不懂，只能自己解决。
  通过这篇文章手动调通了NUT https://www.wa...'
license: 版权归原作者所有
content_hash: sha256:41b43535240d23cb9499c4a460ad9ceb2c2eb286cbd81adf876978ff64b10895
---

> **原文标题**：Truenas 安装 UT650EGC UPS
> **作者 / 博客**：vuln（[Ca1s1'Blog](https://vuln.top/)）
> **原文链接**：<https://vuln.top/posts/truenas-ut650egc-ups>
> **发布日期**：2024-03-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Truenas 安装 UT650EGC UPS[⌗](#truenas-安装-ut650egc-ups)

默认情况下通过web启动ups服务功能，Truenas会报服务出错`/run/nut/upsmon.pid: No space left on device`
选了好几个驱动也不行，问客服和售后也不懂，只能自己解决。

通过这篇文章手动调通了NUT
<https://www.wangchucheng.com/zh/posts/setting-up-ups-with-nut-on-linux/>
写一个bash脚本每次开启自启就行了。

```
#!/bin/bash

config="maxretry = 3
[myupsname][JEB_Debug_Encrypt](assets/JEB_Debug_Encrypt.md)
  driver = usbhid-ups
  port = auto
  desc = \"My UPS\"
"

echo "$config" > /etc/nut/ups.conf

/sbin/upsdrvctl start

config1="[monuser]
  password = mypass
  upsmon master"

echo "$config1" > /etc/nut/upsd.users

chown root:nut /etc/nut/upsd.conf /etc/nut/upsd.users
chmod 0640 /etc/nut/upsd.conf /etc/nut/upsd.users

/sbin/upsd -c reload

echo "MODE=standalone" > /etc/nut/nut.conf

/bin/upsc myupsname@localhost

config3="POWERDOWNFLAG /etc/killpower
MONITOR myupsname@localhost 1 monuser mypass master
SHUTDOWNCMD \"/sbin/shutdown -P now\""

echo "$config3" > /etc/nut/upsmon.conf
chown root:nut /etc/nut/upsmon.conf
chmod 0640 /etc/nut/upsmon.conf

/sbin/upsmon -c reload
```
