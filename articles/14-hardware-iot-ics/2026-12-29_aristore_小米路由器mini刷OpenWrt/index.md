---
title: 小米路由器mini刷OpenWrt
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/MiWiFi_Mini_OpenWrt
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags: []
summary: 小米路由器mini刷OpenWrt教程，包含开启SSH、刷入Breed引导和固件更新步骤。
license: 版权归原作者所有
content_hash: sha256:8bd9da39c4e371bb0ec94c1b53c7034a1e79da4baaf62c249be9247f46ede7e8
---

> **原文标题**：小米路由器mini刷OpenWrt
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/MiWiFi_Mini_OpenWrt>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前期工具准备

1. SSH工具
2. WinSCP

# 下载OpenWrt固件

固件来源:[【小米mini】停更-小米无线路由器及小米网络设备-恩山无线论坛 (right.com.cn)](https://www.right.com.cn/forum/thread-4049323-1-1.html)

该项目已停更可以[点击这里](https://www.123pan.com/s/7eYKVv-VyYmH)(提取码:`OWRT`)下载我提供的备份文件

或者前往OpenWrt官网下载官方固件

# 开启SSH

1. 路由器绑定小米账号(在手机app`小米WiFi`操作)
2. 绑定小米账号后打开[链接](https://d.miwifi.com/rom/ssh),获取 `root密码` 并下载`工具包` `miwifi_ssh.bin`(后续的用户名为`root`,密码为此处获取到的 `root密码`)，将其移至一个空U盘内(格式化时文件系统选择`FAT32`)

![MiWiFi_Mini_OpenWrt-1](./images/01.webp)

3. 下载[固件](https://bigota.miwifi.com/xiaoqiang/rom/r1cm/miwifi_r1cm_firmware_2e9b9_2.21.109.bin)`miwifi_r1cm_firmware_2e9b9_2.21.109.bin`
4. 回到[控制台](http://192.168.31.1),点击右上角`箭头`,选择`系统升级`
5. 传入刚刚下载好的固件`miwifi_r1cm_firmware_2e9b9_2.21.109.bin`
6. 点击`开始升级`
7. 等待5-8分钟，期间不要断开电源
8. 将制作好的U盘插入路由器,然后断电
9. 找一根细铁丝(或者牙签,能捅进去就行)按住`RESET`键，然后给路由器通电
10. 一段时间过后路由器开始闪黄灯，此时松开`RESET`键
11. 路由器亮起蓝灯意味着路由器的SSH功能已成功开启
12. 打开SSH工具并连接路由器(主机:`192.168.31.1` 端口号:`22` 用户名密码见上)

# 刷入Breed

1. 下载[Breed固件](https://breed.hackpascal.net/breed-mt7620-xiaomi-mini.bin)
2. 打开`WinSCP`,文件协议选择`SCP`,其余选项同上
3. 将`breed-mt7620-xiaomi-mini.bin`移至`tmp`目录下
4. 回到`SSH`工具，运行下面的命令

text

```
1mtd -r write /tmp/breed-mt7620-xiaomi-mini.bin Bootloader
```

5. 出现`Rebooting ...`，连接断开意味着刷入成功

![MiWiFi_Mini_OpenWrt-2](./images/02.webp)

# 刷入OpenWrt固件

1. 用网线将电脑网口与路由器LAN口(蓝色的网口)相连
2. 进入[Breed Web 恢复控制台](http://192.168.1.1)

![MiWiFi_Mini_OpenWrt-3](./images/03.webp)

3. 在`固件备份`处备份好后点击`固件更新`
4. 上传OpenWrt固件`openwrt-ramips-mt7620a-xiaomi-miwifi-mini-squashfs-sysupgrade.bin`

![MiWiFi_Mini_OpenWrt-4](./images/04.webp)

5. 进入[OpenWrt](http://192.168.5.1)(用户名:`root` 密码:`password`)

![MiWiFi_Mini_OpenWrt-5](./images/05.webp)
