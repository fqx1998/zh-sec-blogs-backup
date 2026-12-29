---
title: 域渗透—环境部署
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/e2be.html
published_at: '2019-05-21'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Pentest
summary: 记录下部署靶机环境
license: 版权归原作者所有
content_hash: sha256:fb3a1fb7784722fa0353b1d9208b48cacea3c733140dd8f0750b51996ad5aad7
---

> **原文标题**：域渗透—环境部署
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/e2be.html>
> **发布日期**：2019-05-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录下部署靶机环境

# 部署靶机环境

## 设置

首先打开靶机的防火墙规则

![1558454560663](./images/01.webp)

## 环境拓扑

环境部署如下图

![](./images/02.webp)

## 环境部署

### 10.16.11.15

本台主机配置如下

> OS:Windows Server 2008 R2
>
> App:phpstudy
>
> CMS: DeDeCMS 20180109

![1558888289570](./images/03.webp)

### 10.16.11.16

本台主机配置如下

> OS:Windows Server 2012 R2
>
> App: phpstudy
>
> CMS: DeDeCMS 20180109
