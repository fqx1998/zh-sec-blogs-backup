---
title: Ubuntu16.04.4本地提权漏洞
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/Linux/244.html
published_at: '2018-03-16'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- hexo
- hexo-theme
- hexo-blog
- Ubuntu
- 本地提权漏洞
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:39f6e828636fdc6be3f23d64879e4a93bc6123ec39444cd767ee8d74b147ae33
---

> **原文标题**：Ubuntu16.04.4本地提权漏洞
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/Linux/244.html>
> **发布日期**：2018-03-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 漏洞简介

Twitter上`Nikolenko`发推表示ubuntu最新版本存在一个本地提权漏洞，并且提供了EXP下载地址，该漏洞在老版本中已经完成修复，但是在ubuntu16.04版本依旧可以被利用。

![](./images/01.webp)

## 影响范围

目前已知范围

ubuntu 16.04.4

## 漏洞复现

使用本人在日本云平台服务商`conoha.jp`上的主机测试，亲测可用。

![QQ20180316-181627@2x](./images/02.webp)

POC下载链接：[upstream44.c.zip](https://www.hackersb.cn/usr/uploads/2018/03/1930063493.zip)

## 修复方案

目前暂未有明确的补丁升级方案。 建议用户在评估风险后，通过修改内核参数限制普通用户使用bpf(2)系统调用：

```
echo 1 > /proc/sys/kernel/unprivileged_bpf_disabled
```

ubuntu官网暂时没有提供修复方案，补丁更新请关注ubuntu官方漏洞公告：<https://usn.ubuntu.com/>
