---
title: CTFD plugin xss
author: vuln
blog_name: Ca1s1'Blog
blog_url: https://vuln.top/
source_url: https://vuln.top/posts/ctfd-plugin-xss-
published_at: '2022-04-22'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- 挖洞
- XSS
summary: CTFD 插件 存储型 XSS 如下ctfd存在检测作弊的插件 创建2个用户，第一个用户 的 username设置为xss的payload，第二个用户随意 登陆用户1，随便做一题拿到flag后，登陆用户2递交用户1的flag，发现被系统检测，访问/notifications，触发xss。
license: 版权归原作者所有
content_hash: sha256:f20a1e8cee96a2af594d7096cefc9c541bd153e49750de2dbd7911b7715fb6a6
---

> **原文标题**：CTFD plugin xss
> **作者 / 博客**：vuln（[Ca1s1'Blog](https://vuln.top/)）
> **原文链接**：<https://vuln.top/posts/ctfd-plugin-xss->
> **发布日期**：2022-04-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# CTFD 插件 存储型 XSS[⌗](#ctfd-插件-存储型-xss)

如下ctfd存在检测作弊的插件

![/img/25de7e35c31c494f8a5283300bf65d20/Untitled.png](./images/01.webp)

创建2个用户，第一个用户 的 username设置为xss的payload，第二个用户随意

![/img/25de7e35c31c494f8a5283300bf65d20/Untitled%201.png](./images/02.webp)

登陆用户1，随便做一题拿到flag后，登陆用户2递交用户1的flag，发现被系统检测，访问/notifications，触发xss。

![/img/25de7e35c31c494f8a5283300bf65d20/Untitled%202.png](./images/03.webp)
