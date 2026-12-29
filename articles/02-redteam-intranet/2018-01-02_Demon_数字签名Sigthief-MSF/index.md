---
title: 数字签名Sigthief | MSF
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/sigthief.html
published_at: '2018-01-02'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- windows
- ATT&CK
- C2
summary: <https://github.com/secretsquirrel/SigThief> Sigthief是劫持合法的数字签名并绕过Windows的哈希验证机制可以被红队用于将恶意二进制文件和PowerShell脚本与本机操作系统文件混合，以逃避检测并绕过设备防护。
  从一个二进制签名，并将其添加到另一个二进制文件 py...
license: 版权归原作者所有
content_hash: sha256:25e5aa7b93572e36fab023ec5ab3566856c05798440c2c84bff1ba5320c9ee5e
---

> **原文标题**：数字签名Sigthief | MSF
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/sigthief.html>
> **发布日期**：2018-01-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/DCFB5158BC5825B8D1A647230F20737C.png)

## 视频演示：

## Github

<https://github.com/secretsquirrel/SigThief>

Sigthief是劫持合法的数字签名并绕过Windows的哈希验证机制可以被红队用于将恶意二进制文件和PowerShell脚本与本机操作系统文件混合，以逃避检测并绕过设备防护。

## 1.首先是Github上的实例 ：

从一个二进制签名，并将其添加到另一个二进制文件

python sigthief.py -i c:\Windows\System32\consent.exe -t mimikatz.exe -o mimi.exe

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1514901579265.jpg)

&nbsp;

## 2.借用MSF的payload

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1514903647678.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1514903672985.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1514903726663.jpg)

&nbsp;

## 3.签名

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1514903890073.jpg)
