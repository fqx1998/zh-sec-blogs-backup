---
title: ADB带来的春天
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/IT/adb
published_at: '2021-01-16'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- ADB
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:171c639f8bcd5cde87d36e3fd36ca858983dd750a183e83ab44c82074a7ad475
---

> **原文标题**：ADB带来的春天
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/IT/adb>
> **发布日期**：2021-01-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

ADB 全称 Android Debug Bridgde
是安卓手机自带的供开发者使用的调试工具。这个工具可以直接操作管理 android 模拟器或者真实的 andriod 设备

adb 的主要功能如下

- 在 Android 设备上运行 Shell (命令行)
- 管理模拟器或设备的端口映射
- 在计算机和设备之间上传 / 下载文件
- 将电脑上的本地 APK 软件安装至 Android 模拟器或设备上

有人说 adb 只是用来调试的，对于一般人来说没有太大用处，
但其实并非如此，在安卓手机中它的权限仅次于 'Root'
以至于在安卓中，每一次重启过后，大多 adb 的功能都会失效 (避免手机不稳定)。
通过 adb 执行 shell 能使手机获得很多功能，这也给了手机应用开发者搞事情的空间，
通过获得 adb 权限
icebox，权限狗，黑域，可以通过 adb 权限对手机应用进行管理 (这里说的手机应用包括系统应用)，控制他们的自启行为，和一些流氓权限。
同时 adb 可以触及到一些手机设置里没有的选项，如安卓 8 的自由窗口模式，一些软件设备管理员权限的激活。
感觉手机更像是自己的了。

[ADB](/tags/ADB/)
