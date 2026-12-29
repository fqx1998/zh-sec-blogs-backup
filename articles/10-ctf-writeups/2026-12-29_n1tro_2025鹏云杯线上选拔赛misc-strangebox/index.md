---
title: 2025鹏云杯线上选拔赛misc - strangebox
author: n1tro
blog_name: n1troの小破站
blog_url: https://www.n1tro.site/
source_url: https://www.n1tro.site/ctf/40.html
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 拿到附件，得到的docx文档改zip后缀打开看里面的资源文件，发现有一个图片和其他图画风不同，提取出来分析用stegsolve查看lsb，可以看到有压缩包的pk头，提取出来打开发现有keepas...
license: 版权归原作者所有
content_hash: sha256:9287025f086c01848c8d3e2407a68925b429d1275548e26a183526e7265cfea8
---

> **原文标题**：2025鹏云杯线上选拔赛misc - strangebox
> **作者 / 博客**：n1tro（[n1troの小破站](https://www.n1tro.site/)）
> **原文链接**：<https://www.n1tro.site/ctf/40.html>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

拿到附件，得到的docx文档改zip后缀打开看里面的资源文件，发现有一个图片和其他图画风不同，提取出来分析

![](./images/01.webp)

用stegsolve查看lsb，可以看到有压缩包的pk头，提取出来打开发现有keepass数据库文件（注意直接另存出来的zip有问题，用winrar的修复功能恢复一下就能正常解压）

![](./images/02.webp)

![](./images/03.webp)

双击打开发现kdbx数据库要密码，尝试用keepass2john发现报错，版本过高无法转出hash，搜索github项目（<https://github.com/r3nt0n/keepass4brute>）发现有个针对高版本keepass数据库爆破的项目，使用工具爆破（注意选用字典建议从小到大选用，直接使用rockyou虽然能出密码，但是时间消耗较大），得到密码zhimakaimen

![](./images/04.webp)

打开kdbx文件后对其在box中找到fl4g，点击右侧的三个点显示内容得到flag内容

![](./images/05.webp)
