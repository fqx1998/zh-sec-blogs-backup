---
title: 18届软件创新攻防赛部分wp
author: MetaVi
blog_name: MetaVi
blog_url: https://metaviii.github.io/
source_url: https://metaviii.github.io/2025/01/18%E5%B1%8A%E8%BD%AF%E4%BB%B6%E5%88%9B%E6%96%B0%E6%94%BB%E9%98%B2%E8%B5%9B%E9%83%A8%E5%88%86wp
published_at: '2025-01-05'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- misc
- CTF
- WP
summary: 1.钓鱼邮件拿到一个eml，可以用qq邮箱给自己写信，然后附件带上这个eml，之后自己就能收到这个邮件，预览一下可以看到： 发现有一个生日礼物.zip，点击下载 下载得到的zip发现有密码，使用arp爆破一下得到密码：20001111
  然后发现一个exe，双击运行。 然后使用火绒剑，监控网络，就能发现这个 生日礼物.e...
license: 版权归原作者所有
content_hash: sha256:845a7d37b3bcf6cd38b68ba6a0a55efd60df724b02702d2a241d13a11e2b8cc8
---

> **原文标题**：18届软件创新攻防赛部分wp
> **作者 / 博客**：MetaVi（[MetaVi](https://metaviii.github.io/)）
> **原文链接**：<https://metaviii.github.io/2025/01/18%E5%B1%8A%E8%BD%AF%E4%BB%B6%E5%88%9B%E6%96%B0%E6%94%BB%E9%98%B2%E8%B5%9B%E9%83%A8%E5%88%86wp>
> **发布日期**：2025-01-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 1.钓鱼邮件

拿到一个eml，可以用qq邮箱给自己写信，然后附件带上这个eml，之后自己就能收到这个邮件，预览一下可以看到：

![屏幕截图 2025-01-05 183618](./images/01.webp)

发现有一个`生日礼物.zip`，点击下载

下载得到的zip发现有密码，使用arp爆破一下得到密码：20001111

![屏幕截图 2025-01-05 183758](./images/02.webp)

然后发现一个exe，双击运行。

然后使用火绒剑，监控网络，就能发现这个 生日礼物.exe

因为会实时变化，记得要截图看会好看一点。

![屏幕截图 2025-01-05 184101](./images/03.webp)

放大就能看到这个远程地址 222.218.218.218:55555

![屏幕截图 2025-01-05 184221](./images/04.webp)

包上md5得到flag：df3101212c55ea8c417ad799cfc6b509
