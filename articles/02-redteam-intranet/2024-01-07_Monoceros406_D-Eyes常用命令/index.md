---
title: D-Eyes常用命令
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/07/D-Eyes%E5%B8%B8%E7%94%A8%E5%91%BD%E4%BB%A4
published_at: '2024-01-07'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 渗透测试
summary: 'D-Eyes常用命令文件扫描123D-Eyes fs #全盘扫描D-Eyes fs -t 8 #8进程D-Eyes fs -P /kali -t 8 #8进程 指定目录 进程扫描12D-Eyes ps #默认扫描D-Eyes
  ps -p 8888 #指定pid 信息搜集123D-Eyes host #查看主机信息D-E...'
license: 版权归原作者所有
content_hash: sha256:8bd1622a61c1242fc6030673cfc4941034ab4752ef196281c0d44d442223b481
---

> **原文标题**：D-Eyes常用命令
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/07/D-Eyes%E5%B8%B8%E7%94%A8%E5%91%BD%E4%BB%A4>
> **发布日期**：2024-01-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 文件扫描

```bash
D-Eyes fs #全盘扫描
D-Eyes fs -t 8 #8进程
D-Eyes fs -P /kali -t 8 #8进程 指定目录
```

## 进程扫描

```bash
D-Eyes ps #默认扫描
D-Eyes ps -p 8888 #指定pid
```

## 信息搜集

```bash
D-Eyes host #查看主机信息
D-Eyes top #查看前15进程
D-Eyes sc #主机自检：空密码账户、SSh Server wrapper、SSH免密证书登录、Sudoer、alias、setuid、SSH登录爆破等
```
