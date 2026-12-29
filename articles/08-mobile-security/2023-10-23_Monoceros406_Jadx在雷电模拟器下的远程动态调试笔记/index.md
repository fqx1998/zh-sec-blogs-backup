---
title: Jadx在雷电模拟器下的远程动态调试笔记
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/23/Jadx%E5%9C%A8%E9%9B%B7%E7%94%B5%E6%A8%A1%E6%8B%9F%E5%99%A8%E4%B8%8B%E7%9A%84%E8%BF%9C%E7%A8%8B%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95%E7%AC%94%E8%AE%B0
published_at: '2023-10-23'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- 移动安全
summary: Jadx在雷电模拟器下的远程动态调试笔记雷电模拟器设置在“设置”中调试选择允许本地调试，在去官网上下载新版本的adb全部覆盖掉目录下的那些文件。 adb设置Jadx的默认端口为5037，所以开放该端口： 1adb connect
  127.0.0.0:5037 Jadx设置启动雷电模拟器，打开Jadx的“选择要调试的进程...
license: 版权归原作者所有
content_hash: sha256:908cd6cfc53a25609f332b3ab29410ff489147e6dc79d7f2f54f8ef24d812edf
---

> **原文标题**：Jadx在雷电模拟器下的远程动态调试笔记
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/23/Jadx%E5%9C%A8%E9%9B%B7%E7%94%B5%E6%A8%A1%E6%8B%9F%E5%99%A8%E4%B8%8B%E7%9A%84%E8%BF%9C%E7%A8%8B%E5%8A%A8%E6%80%81%E8%B0%83%E8%AF%95%E7%AC%94%E8%AE%B0>
> **发布日期**：2023-10-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 雷电模拟器设置

在“设置”中调试选择允许本地调试，在去官网上下载新版本的adb全部覆盖掉目录下的那些文件。

## adb设置

Jadx的默认端口为5037，所以开放该端口：

```bash
adb connect 127.0.0.0:5037
```

## Jadx设置

启动雷电模拟器，打开Jadx的“选择要调试的进程”，双击一个进程。
