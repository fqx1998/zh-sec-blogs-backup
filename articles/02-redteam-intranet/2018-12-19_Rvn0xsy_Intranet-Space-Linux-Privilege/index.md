---
title: Intranet Space - Linux Privilege
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2018-12-19/linux-privilege
published_at: '2018-12-19'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 0x00 LinEnum Scripted Local Linux Enumeration & Privilege Escalation Checks Github:https://github.com/rebootuser/LinEnum
  Usage:https://github.com/rebootuser/Lin...
license: 版权归原作者所有
content_hash: sha256:7c656f170eab8fda0f58b2f9a895eb26ceabe3a17b06aaffaef2a04b41f1a02f
---

> **原文标题**：Intranet Space - Linux Privilege
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2018-12-19/linux-privilege>
> **发布日期**：2018-12-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2018.12.19·
倾旋

## 0x00 LinEnum

Scripted Local Linux Enumeration & Privilege Escalation Checks

Github:https://github.com/rebootuser/LinEnum

Usage:https://github.com/rebootuser/LinEnum/blob/master/README.md

Example:`$ ./ LinEnum.sh -s -k keyword -r report -e / tmp / -t`

[![](http://rvn0xsy.oss-cn-shanghai.aliyuncs.com/2018-12-19/0x03.png)](http://rvn0xsy.oss-cn-shanghai.aliyuncs.com/2018-12-19/0x03.png)

## 0x01 linux-exploit-suggester

Often during the penetration test engagement the security analyst faces the problem of identifying privilege escalation attack vectors on tested Linux machine(s). One of viable attack vectors is using publicly known Linux exploit to gain root privileges on tested machine. Of course in order to do that the analyst needs to identify the right PoC exploit, make sure that his target is affected by the associated vulnerability and finally modify the exploit to suit his target. The linux-exploit-suggester.sh tool is designed to help with these activities.

Usage:https://github.com/mzet-/linux-exploit-suggester#usage

Example:`$ ./linux-exploit-suggester.sh`

[![](http://rvn0xsy.oss-cn-shanghai.aliyuncs.com/2018-12-19/0x04.png)](http://rvn0xsy.oss-cn-shanghai.aliyuncs.com/2018-12-19/0x04.png)

[←最近学习Windows编程总结](https://payloads.online/archivers/2018-12-20/1/)[Intranet Space - nishang <ReadTeam/Powershell/Penetration-testing>→](https://payloads.online/archivers/2018-12-19/1/)
