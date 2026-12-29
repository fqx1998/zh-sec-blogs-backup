---
title: Chrome 通过 HSTS 强制使用 HTTPS
author: imlonghao
blog_name: imlonghao
blog_url: https://imlonghao.com/
source_url: https://imlonghao.com/3.html
published_at: '2017-06-17'
archived_at: '2026-12-29'
category: 13-network-system
tags: []
summary: 国际互联网工程组织 IETE 正在推行一种新的 Web 安全协议 HTTP Strict Transport Security（HSTS）
license: 版权归原作者所有
content_hash: sha256:4c65b4d3207d91d569d7d25064eae9d129fcca48f1dd3ff7bb14d48a368186b5
---

> **原文标题**：Chrome 通过 HSTS 强制使用 HTTPS
> **作者 / 博客**：imlonghao（[imlonghao](https://imlonghao.com/)）
> **原文链接**：<https://imlonghao.com/3.html>
> **发布日期**：2017-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## HSTS 简介

> 国际互联网工程组织 IETE 正在推行一种新的 Web 安全协议 HTTP Strict Transport Security（HSTS）
>
> 采用 HSTS 协议的网站将保证浏览器始终连接到该网站的 HTTPS 加密版本，不需要用户手动在 URL 地址栏中输入加密地址。
>
> 该协议将帮助网站采用全局加密，用户看到的就是该网站的安全版本。

## HSTS 配置

打开谷歌浏览器，打开这个网址 `chrome://net-internals/#hsts`

在 Domain 上设置所需要强制使用 HTTPS 的域名即可

![Chrome 的 HSTS 设置页，在 Domain 中添加需要强制使用 HTTPS 的域名](./images/01.webp)

## HSTS 例子

众所周知，V2EX 之前 http 的访问遭到了 reset 的问题。

因此，我们可以将 `v2ex.com` 加入到 HSTS 的处理当中，效果就类似与 HTTPS Everywhere 了
