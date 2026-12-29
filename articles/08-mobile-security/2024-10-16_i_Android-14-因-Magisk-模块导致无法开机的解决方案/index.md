---
title: Android 14 因 Magisk 模块导致无法开机的解决方案
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/10/android14-magisk-bootloop-fix
published_at: '2024-10-16'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: Flash back to the original boot.img of the flash package Enable adb sideload under TWRP’s advanced options 1 adb
  sideload kernel.zip flash Kernel SU Reboot to s...
license: 版权归原作者所有
content_hash: sha256:d4b479c482a7c58a3c8c162711f5d8597c80cb654c0768d19febf28369354cec
---

> **原文标题**：Android 14 因 Magisk 模块导致无法开机的解决方案
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/10/android14-magisk-bootloop-fix>
> **发布日期**：2024-10-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

October 16, 2024

2 min read

Flash back to the original boot.img of the flash package

Enable adb sideload under TWRP’s advanced options

```shell
adb sideload kernel.zip
```

flash Kernel SU

Reboot to system

install Kernel-SU-maneger.apk

Grant file manager permissions in KernelSU Manager

Switch to /data/adb/modules (Time sorting)

Delete folders on demand (Optional backup)

Open magisk, patch the original boot.img, and restart to bootloader.

Example:

```shell
fastboot flash boot magisk_patched-27001_1OnaR.img
```

fastboot reboot

resurrection!
