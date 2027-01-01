---
title: HomeLab | 4 GPU 硬解新境界：LXC 环境下玩转 JellyFin 核显硬解转码
author: miaotony
blog_name: MiaoTony's小窝
blog_url: https://miaotony.xyz/
source_url: https://miaotony.xyz/2023/11/26/Server_HomeLab_4_GPUtranscoding
published_at: '2023-11-26'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- HomeLab
- MiaoTony
- blog
summary: 在PVE里基于LXC安装JellyFin，并利用GPU核显实现硬解加速转码。本文具体介绍了相关配置步骤，大大提升了homelab观影性能和体验感。
license: 版权归原作者所有
content_hash: sha256:89b5247dcc8a3a6dd872907037f0b206e5ab74658a4213f4172d2e83a981144d
---

> **原文标题**：HomeLab | 4 GPU 硬解新境界：LXC 环境下玩转 JellyFin 核显硬解转码
> **作者 / 博客**：miaotony（[MiaoTony's小窝](https://miaotony.xyz/)）
> **原文链接**：<https://miaotony.xyz/2023/11/26/Server_HomeLab_4_GPUtranscoding>
> **发布日期**：2023-11-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

大概是喵喵的最后一届强网杯，今年继续和校队的师傅们一起打了下，感觉这比赛越来越卷了，而且py过于严重最后还是只能水个强网先锋，摸了。

2023-12-30

[CTF](/categories/CTF/)
