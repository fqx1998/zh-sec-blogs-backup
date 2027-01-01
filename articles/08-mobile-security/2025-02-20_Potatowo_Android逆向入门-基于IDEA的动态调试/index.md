---
title: Android逆向入门-基于IDEA的动态调试
author: Potatowo
blog_name: Potatowo
blog_url: https://blog.potatowo.top/
source_url: https://blog.potatowo.top/2025/02/20/Android%E9%80%86%E5%90%91%E5%85%A5%E9%97%A8-%E4%BD%BF%E7%94%A8IDE%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95
published_at: '2025-02-20'
archived_at: '2027-01-02'
category: 08-mobile-security
tags:
- 踩坑
- WEB
- Android
summary: Web狗的安卓逆向之旅
license: 版权归原作者所有
content_hash: sha256:2cf93ce40e899ff74ed9c1008698c7eb8eb720bed3b6cae5264f96d0b65facb1
---

> **原文标题**：Android逆向入门-基于IDEA的动态调试
> **作者 / 博客**：Potatowo（[Potatowo](https://blog.potatowo.top/)）
> **原文链接**：<https://blog.potatowo.top/2025/02/20/Android%E9%80%86%E5%90%91%E5%85%A5%E9%97%A8-%E4%BD%BF%E7%94%A8IDE%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95>
> **发布日期**：2025-02-20 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在最最最初开始学习安卓逆向的时候，稀里糊涂的玩着apktools，然后反编译出一堆又像java又像汇编的语言，smali

![](./images/01.webp)

![](./images/02.webp)

网上搜了一圈，发现好多都是基于Android Studio对smali进行动调的，但是本人有的懒，又不想单纯为了为了做安卓逆向而去下一大个东西，于是就试着用idea，最初用idea打开smali文件的时候提示让我下载smali插件，说明idea应该是有对smali语法做支持的，所以就自己照着android studio的版本，trytry了

smalidea插件下载地址：<https://bitbucket.org/JesusFreke/smali/downloads/>

安装插件的过程不做赘述

在调试处展开，点击编辑配置

![](./images/03.webp)

然后新增远程jvm调试，记住5005这个端口号

![](./images/04.webp)

执行下述命令，查找指定的进程

```vim
adb shell ps | findstr frida
```

然后将该端口的服务转发到5005端口

```apache
adb forward tcp:5005 jdwp:5945
```

如果之前有安装过smali viewer插件的小伙伴，可能会碰到无法打上断点的情况，这时候只需要去设置|编辑器|文件类型中，将smali文件类型分配给smali files即可

![](./images/05.webp)

idea打开apktools d反编译后的项目，在get_flag()处打上断点

在objection里调用下get_flag()

![](./images/06.webp)

idea成功停在断点

![](./images/07.webp)

后续一些小问题：

缺少安卓sdk导致一些安卓包的方法进不去

![](./images/08.webp)

在插件处安装Android插件后，新建项目选中Android，没安装过sdk的话会提示你安装，一路勾选过去就行了
