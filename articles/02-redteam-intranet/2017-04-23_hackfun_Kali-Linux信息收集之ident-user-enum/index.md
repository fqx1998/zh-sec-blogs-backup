---
title: Kali Linux信息收集之ident-user-enum
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2017/04/23/Kali-Linux%E4%BF%A1%E6%81%AF%E6%94%B6%E9%9B%86%E4%B9%8Bident-user-enum
published_at: '2017-04-23'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- kali linux
- information gathering
- enumeration
- recon
- portscanning
- infogathering
- ident-user-enum
summary: '#0X00-介绍0X00 介绍 视频介绍：https://asciinema.org/a/107704 [https://asciinema.org/a/107704] ident-user-enum是一个简单的PERL脚本，用于查询识别服务（113/TCP），以确定在目标系统的每个TCP端口上侦听进程的所有者。
  这可...'
license: 版权归原作者所有
content_hash: sha256:4890a9c699b6a30ca08721b0ae0feaafb4bfa68c1b13698129ae5b2394901943
---

> **原文标题**：Kali Linux信息收集之ident-user-enum
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2017/04/23/Kali-Linux%E4%BF%A1%E6%81%AF%E6%94%B6%E9%9B%86%E4%B9%8Bident-user-enum>
> **发布日期**：2017-04-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 介绍

视频介绍：<https://asciinema.org/a/107704>
ident-user-enum是一个简单的PERL脚本，用于查询识别服务（113/TCP），以确定在目标系统的每个TCP端口上侦听进程的所有者。 这可以帮助在一个最好的时间内确定目标服务的优先级（您可能希望攻击以root用户身份运行的服务）。或者，所收集的用户名的列表可用于对其他网络服务的密码猜测攻击。

工具来源：<http://pentestmonkey.net/tools/user-enumeration/ident-user-enum>
[主页](http://pentestmonkey.net/tools/user-enumeration/ident-user-enum) | [仓库](http://git.kali.org/gitweb/?p=packages/ident-user-enum.git)

- 作者：pentestmonkey
- 证书：MIT

## 0x01 功能

```
root@kali:~# ident-user-enumident-user-enum v1.0 ( http://pentestmonkey.net/tools/ident-user-enum )用法: ident-user-enum.pl ip地址 端口查询识别（113 / TCP）以确定操作系统级用户运行该进程在给定的TCP端口上侦听服务。可以提供多个端口。
```

## 0x02 示例

扫描远程主机（192.168.1.13），确定哪个用户在指定端口上运行服务（22 139 445）。

```
root@kali:~# ident-user-enum 192.168.1.13 22 139 445ident-user-enum v1.0 ( http://pentestmonkey.net/tools/ident-user-enum )192.168.1.13:22     root192.168.1.13:139    root192.168.1.13:445    root
```
