---
title: Kali Linux信息收集之lbd
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2017/04/23/Kali-Linux%E4%BF%A1%E6%81%AF%E6%94%B6%E9%9B%86%E4%B9%8Blbd
published_at: '2017-04-23'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- kali linux
- information gathering
- recon
- webapps
- lbd
summary: '#0X00-介绍0X00 介绍 视频介绍：https://asciinema.org/a/32257 [https://asciinema.org/a/32257] lbd(load balancing detector,负载平衡检测器)检测给定的域是否使用DNS/HTTP负载平衡（通过Server和DateHTTP响...'
license: 版权归原作者所有
content_hash: sha256:19a148f465a28ed5070fc1469faaf08c2a5685bca98826e8e9f65eef6fb8a4f5
---

> **原文标题**：Kali Linux信息收集之lbd
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2017/04/23/Kali-Linux%E4%BF%A1%E6%81%AF%E6%94%B6%E9%9B%86%E4%B9%8Blbd>
> **发布日期**：2017-04-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 介绍

视频介绍：<https://asciinema.org/a/32257>
lbd(load balancing detector,负载平衡检测器)检测给定的域是否使用DNS/HTTP负载平衡（通过Server和DateHTTP响应头字段和服务器应答之间的差异）。

[主页](http://ge.mine.nu/code/lbd) | [仓库](http://git.kali.org/gitweb/?p=packages/lbd.git;a=summary)

- 作者：Stefan Behte
- 证书：GPLv2

0x01 功能

---

```
root@kali:~# lbdlbd - load balancing detector 0.4 - Checks if a given domain uses load-balancing.                                    Written by Stefan Behte (http://ge.mine.nu)                                    Proof-of-concept! Might give false positives.用法: /usr/bin/lbd [域名]
```

## 0x02 示例

测试目标域（example.com）是否使用负载平衡：

```
root@kali:~# lbd example.comlbd - load balancing detector 0.4 - Checks if a given domain uses load-balancing.                                    Written by Stefan Behte (http://ge.mine.nu)                                    Proof-of-concept! Might give false positives.Checking for DNS-Loadbalancing: NOT FOUNDChecking for HTTP-Loadbalancing [Server]:ECS (sea/55ED)ECS (sea/1C15)FOUND
```
