---
title: 【攻防世界】robotstxt
author: '214'
blog_name: 貳壹肆の博客
blog_url: https://www.214polaris.top/
source_url: https://www.214polaris.top/2023/09/15/robotstxt
published_at: '2023-09-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- robots.txt
summary: robots.txtrobots.txt 文件是一个文本文件，使用任何一个常见的文 本编辑器，比如 Windows 系统自带的 Notepad，就可以创建和编辑它。robots.txt 是一个协议，而不是一个命令。 robots.txt
  是搜索引擎中访问网站的时候要查看的第一个 文件。robots.txt 文件告诉蜘蛛...
license: 版权归原作者所有
content_hash: sha256:2c848211392dc6375c1f140a6dbe45332606a848d688877df44d980842d0956e
---

> **原文标题**：【攻防世界】robotstxt
> **作者 / 博客**：214（[貳壹肆の博客](https://www.214polaris.top/)）
> **原文链接**：<https://www.214polaris.top/2023/09/15/robotstxt>
> **发布日期**：2023-09-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## robots.txt

robots.txt 文件是一个文本文件，使用任何一个常见的文 本编辑器，比如 Windows 系统自带的 Notepad，就可以创建和编辑它。robots.txt 是一个协议，而不是一个命令。 robots.txt 是搜索引擎中访问网站的时候要查看的第一个 文件。robots.txt 文件告诉蜘蛛程序在服务器上什么文件 是可以被查看的。

## 用途

robots.txt 常用于过滤掉不希望搜索引擎能搜索出来的文件，这种文件常常是敏感的，本体中，如下：

![](./images/01.webp)

在获取到/fl0g.php的信息后，放在url里 get 请求即可获取到 flag。
