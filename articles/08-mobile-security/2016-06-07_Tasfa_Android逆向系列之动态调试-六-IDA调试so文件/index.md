---
title: Android逆向系列之动态调试-六-–IDA调试so文件
author: Tasfa
blog_name: Tasfa's World!
blog_url: https://www.tasfa.cn/
source_url: https://www.tasfa.cn/2016/06/07/Android%E9%80%86%E5%90%91%E7%B3%BB%E5%88%97%E4%B9%8B%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95-%E5%85%AD-%E2%80%93IDA%E8%B0%83%E8%AF%95so%E6%96%87%E4%BB%B6
published_at: '2016-06-07'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- Android逆向
summary: 一、Android Server 准备工作 根据手机位数,选择对应的android_server(ida/dbgsrv) 将其push到手机(adb push android_server /data/local/tmp) 赋予执行权限(adb
  shell chmod 777 an_ser) 二、直接附加调试 启动An...
license: 版权归原作者所有
content_hash: sha256:7840821a15fa480638d7cb84567340c857583fbd857e582043980058152cca6d
---

> **原文标题**：Android逆向系列之动态调试-六-–IDA调试so文件
> **作者 / 博客**：Tasfa（[Tasfa's World!](https://www.tasfa.cn/)）
> **原文链接**：<https://www.tasfa.cn/2016/06/07/Android%E9%80%86%E5%90%91%E7%B3%BB%E5%88%97%E4%B9%8B%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95-%E5%85%AD-%E2%80%93IDA%E8%B0%83%E8%AF%95so%E6%96%87%E4%BB%B6>
> **发布日期**：2016-06-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 一、Android Server 准备工作

1. 根据手机位数,选择对应的android_server(ida/dbgsrv)
2. 将其push到手机(adb push android_server /data/local/tmp)
3. 赋予执行权限(adb shell chmod 777 an_ser)

### 二、直接附加调试

1. 启动Android_server
2. 端口转发(adb forward tcp:23946 tcp:23946)
3. 启动欲调试APK(adb shell am start -n {pkgname}/{Activity})
4. 启动IDA，打开debugger->attach->remote Armlinux/andoid debugger
5. 填写host和端口，选择进程，attach

### 二、反反调试调试

1. 启动Android_server
2. 端口转发(adb forward tcp:23946 tcp:23946)
3. 调试模式启动Apk(adb shell am start -D -n {pkgname}/{Activity})
4. 启动IDA，打开debugger->attach->remote Armlinux/andoid debugger
5. 填写host和端口,选择进程,attach
6. 端口转发(adb forward tcp:8700 jdwp:{pid}) 或者 打开DDMS,选择对应进程
7. JDB桥接(jdb -connect “com.sun.jdi.SocketAttach:hostname=127.0.0.1,port=8700”)
8. 下断点,按F9运行

RUN – 启动一个新的进程 调试比如 Android下的二进制程序
ATTACH – 附加到一个已经运行到进程 调试比如 运行的APK
