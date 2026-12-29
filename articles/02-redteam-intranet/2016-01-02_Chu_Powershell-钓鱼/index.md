---
title: Powershell 钓鱼
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/powershell-phishing
published_at: '2016-01-02'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:f636842a0ad3876502354b3339c2d0a368049b8ae2132bea3ea1093a23b1aee2
---

> **原文标题**：Powershell 钓鱼
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/powershell-phishing>
> **发布日期**：2016-01-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2016-01-02 11:46
更新时间: 2016-01-02 11:46

Powershell 免杀效果很好，并且 API 完善，可以直接实现 RAT，或者通过调用 shellcode 实现。

通过 Powershell 钓鱼的本质是诱使用户运行 Powershell 命令（钓鱼的本质不就是诱骗么？），例如 web_delivery。可以通过多种方式实现：hta、office 宏、chm、快捷方式等等。

通过 RLO 字符、更换文件图标可以更加逼真。

tools

<https://github.com/samratashok/nishang>

References

<http://drops.wooyun.org/tips/8568>
