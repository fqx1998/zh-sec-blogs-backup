---
title: 一些wp
author: Somokel
blog_name: 温婳霂
blog_url: https://somokel.github.io/
source_url: https://somokel.github.io/2025/02/09/%E4%B8%80%E4%BA%9Bwp
published_at: '2025-02-09'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- WP
summary: 不知道放哪里的wp，存一下吧。
license: 版权归原作者所有
content_hash: sha256:a17ad55fde1b9e98107937033547085677cbe0b3f4b59cefc2f7155fc1a7bcbd
---

> **原文标题**：一些wp
> **作者 / 博客**：Somokel（[温婳霂](https://somokel.github.io/)）
> **原文链接**：<https://somokel.github.io/2025/02/09/%E4%B8%80%E4%BA%9Bwp>
> **发布日期**：2025-02-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 钓鱼邮件

## 题目名称：钓鱼邮件

下载附件得到一个eml附件，用qq邮箱把它发给自己就能打开，得到

![image-20250105183404359](./images/01.webp)

下载附件，附件需要密码，爆破得到密码是20001111（收件人的生日）。

解压得到一个ex题目利用火绒剑监控，双击运行exe即可看见地址。

![屏幕截图 2025-01-05 183004]([https://somokel.oss-cn-hangzhou.aliyuncs.com/img/屏幕截图](https://somokel.oss-cn-hangzhou.aliyuncs.com/img/%E5%B1%8F%E5%B9%95%E6%88%AA%E5%9B%BE) 2025-01-05 183004.png)

将远程地址用赛博厨子MD5，即可得到flag。

![image-20250105183617871](./images/02.webp)
