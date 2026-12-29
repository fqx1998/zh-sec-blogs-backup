---
title: 🖕 macOS
author: Swizzer
blog_name: Swizzer's Sound
blog_url: https://blog.swizzer.cc/
source_url: https://blog.swizzer.cc/diary/2025-12-05
published_at: '2025-12-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 🖕 macOS - 日记
license: 版权归原作者所有
content_hash: sha256:647b52cda490073b097abeaf59648e7aa06458c6396f61dc18e69cf6910bdc14
---

> **原文标题**：🖕 macOS
> **作者 / 博客**：Swizzer（[Swizzer's Sound](https://blog.swizzer.cc/)）
> **原文链接**：<https://blog.swizzer.cc/diary/2025-12-05>
> **发布日期**：2025-12-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Dec 5, 2025

心情：😅

天气：阴

macOS的时间同步机制是真奇怪，明明系统设置里设定了服务器是`ntp.aliyun.com`，打日志一看还是走的APNS…我就说为什么手动ntp同步完没过一会儿
又变成比标准时间慢2s了😓

> 都`ntp.aliyun.com`了这你总不能说是网络原因所以回退到APNS吧

如果想`sudo systemsetup -setnetworktimeserver ntp.aliyun.com`得先关闭SIP，我对关闭SIP比较介意，所以干脆选择用chrony取代了系统timed服务自带的时钟同步。
