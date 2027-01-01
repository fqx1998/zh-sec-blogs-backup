---
title: CTF | 2023 强网杯 S7 线上赛 WriteUp
author: miaotony
blog_name: MiaoTony's小窝
blog_url: https://miaotony.xyz/
source_url: https://miaotony.xyz/2023/12/30/CTF_2023qiangwang
published_at: '2023-12-30'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
- 2023 强网杯 S7 线上赛 WriteUp
- MiaoTony
- blog
summary: 大概是喵喵的最后一届强网杯，今年继续和校队的师傅们一起打了下，感觉这比赛越来越卷了，而且py过于严重最后还是只能水个强网先锋，摸了。
license: 版权归原作者所有
content_hash: sha256:6546177c7a93aa96afced1c368344e61df570850a3ebc5704128c64d4d911e74
---

> **原文标题**：CTF | 2023 强网杯 S7 线上赛 WriteUp
> **作者 / 博客**：miaotony（[MiaoTony's小窝](https://miaotony.xyz/)）
> **原文链接**：<https://miaotony.xyz/2023/12/30/CTF_2023qiangwang>
> **发布日期**：2023-12-30 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

九月初 GitLab 放了个 CVSS 10.0 的紧急补丁，仓库 commits API 既漏了鉴权、又直接信了客户端可控的文件路径，未登录就能读服务器上的任意文件。补丁发布第二天就有在野探测，随后进了 CISA KEV 目录。这篇博客就从 patch diff 入手，扒一扒这个洞的两个根因和官方的修复思路。

2026-09-12

[Security](/categories/Security/)
