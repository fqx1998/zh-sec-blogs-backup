---
title: Frida绕过梆*加固检测后kill
author: lrhtony
blog_name: lrhtony 的小站
blog_url: https://lrhtony.cn/
source_url: https://lrhtony.cn/2025/08/23/frida-bypass-bangbang
published_at: '2025-08-23'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- 逆向
summary: lrhtony的小站，记录一些技术和生活
license: 版权归原作者所有
content_hash: sha256:76937f4c456734f9b645e069c09162973ce842847d38b7fc7d7b3a0552f903ba
---

> **原文标题**：Frida绕过梆*加固检测后kill
> **作者 / 博客**：lrhtony（[lrhtony 的小站](https://lrhtony.cn/)）
> **原文链接**：<https://lrhtony.cn/2025/08/23/frida-bypass-bangbang>
> **发布日期**：2025-08-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![Frida绕过梆*加固检测后kill](./images/01.webp)

2025年08月24日
191 字
大概 1 分钟

在分析某款APP的时候发现用了梆*加固企业版，开着frida进去会被kill。尽管用的是Florida patch过的，也自己去了会inline hook libc的abort和exit的地方，但开着进去还是会被检测到然后被kill掉app进程（虽说frida特征挺多的，server一开就改各种权限hook各种东西，被检测到也挺正常）

可以观察到app是被kill掉的而不是有一些应用是造crash崩溃退出，因此可以使用stackplz对kill的syscall进行hook，打印堆栈快速定位到kill的位置，然后hook对应的函数直接返回即可绕过。（不过这样还是没有解决被检测到的问题，想要不被检测还是不要用frida吧w
