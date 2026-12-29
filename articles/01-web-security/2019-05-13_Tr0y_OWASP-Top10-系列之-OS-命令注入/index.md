---
title: OWASP Top10 系列之 OS 命令注入
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2019/05/13/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BOS%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5
published_at: '2019-05-13'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Web
- OWASP Top10
summary: OWASP Top10 系列 - 注入 - OS 命令注入。由于个人原因，我目前为止只关注类 Linux 系统的命令注入。
license: 版权归原作者所有
content_hash: sha256:f42d37ae4cc2cffeadd392ed9c9bd47a223c126a1bb478370942342b19a91f51
---

> **原文标题**：OWASP Top10 系列之 OS 命令注入
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2019/05/13/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BOS%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5>
> **发布日期**：2019-05-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

OWASP Top10 系列 - 注入 - OS 命令注入。由于个人原因，我目前为止只关注类 Linux 系统的命令注入。

## 原理

### 一句话描述

- 甲方：未经过滤，将用户输入直接拼接到命令后传递给 shell，导致其中的恶意的系统命令被执行。
- 乙方：破坏原命令语句、插入恶意命令语句、闭合原命令语句，最终导致执行任意命令的攻击方式。

## 利用

攻击点：任何将系统命令传给 shell 来执行的地方。

### 组件

bash

### 类型

类 Linux 系统：https://www.tr0y.wang/2019/05/13/OS命令注入指北/

### 工具

待续...

### WooYun Package

待续...

## 防御

待续...

来呀快活呀

![](./images/01.webp)
