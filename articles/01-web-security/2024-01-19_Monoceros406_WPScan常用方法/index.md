---
title: WPScan常用方法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/19/WPScan%E5%B8%B8%E7%94%A8%E6%96%B9%E6%B3%95
published_at: '2024-01-19'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 渗透测试
summary: WPScan常用方法参数 –url|-u 扫描指定URL或域名。 –force|-f 如果正在WordPress强制WPScan不检查。 –enumerate|-e [option(s)] 信息枚举 u 用户名id 1-10
  u[10-20] 指定用户名id 10-20 p 插件程序 vp 仅漏洞插件程序 ap 所有插...
license: 版权归原作者所有
content_hash: sha256:eef0c6089c96e6decc6a531ae6436ef931bab82a7a5447b71ca5f1908d1b7cb1
---

> **原文标题**：WPScan常用方法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/19/WPScan%E5%B8%B8%E7%94%A8%E6%96%B9%E6%B3%95>
> **发布日期**：2024-01-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 参数

- –url|-u  扫描指定URL或域名。
- –force|-f 如果正在WordPress强制WPScan不检查。
- –enumerate|-e [option(s)] 信息枚举

  - u 用户名id 1-10
  - u[10-20] 指定用户名id 10-20
  - p 插件程序
  - vp 仅漏洞插件程序
  - ap 所有插件程序（慢）
  - tt timthumbs
  - t 主题
  - vt 仅漏洞主题
  - at 所有主题（慢）

## 常见用法

```bash
wpscan -u 192.168.41.130 #收集基本信息
wpscan -u 192.168.41.130 -e u vp #列出用户名列表、漏洞插件
wpscan -u 192.168.41.130 -e u --wordlist /root/wordlist.txt #用户名密码爆破
```
