---
title: 某省HW中遇到的提权
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/2108.html
published_at: '2019-09-13'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 日常
summary: 某省HW中遇到的一个环境提权笔记
license: 版权归原作者所有
content_hash: sha256:dd4a31a2a60616bbdc152a4e9ed1af03f9f90f071b59efbc70ab02f40478840a
---

> **原文标题**：某省HW中遇到的提权
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/2108.html>
> **发布日期**：2019-09-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

某省HW中遇到的一个环境提权笔记

# 0x01

环境：

> OS: Windows Server 2012 R2
>
> 补丁情况：
>
> KB3139914 : MS16-032
> KB3124280 : MS16-016
> KB3134228 : MS16-014
> KB3079904 : MS15-097
> KB3077657 : MS15-077
> KB3045171 : MS15-051
> KB3000061 : MS14-058
> KB2829361 : MS13-046
> KB2850851 : MS13-053 EPATHOBJ 0day 限32位
> KB2707511 : MS12-042 sysret -pid
> KB2124261 : KB2271195 MS10-065 IIS7
> KB970483 : MS09-020 IIS6
>
> 安全软件：360套装
>
> Webshell: :white_check_mark:
>
> 内网

既然有16-032，为了一次成功，本地搭个环境，`github`上面下载到的ms16-032果不其然被`Gank`了

![img](./images/01.webp)

那么就需要做免杀了，然而自己做的免杀要么

![1568387082157](./images/02.webp)

要么

![1568387071221](./images/03.webp)

要么是编译好了跑不起来（vs2019编译的，SDK太高了？）

![1568387110896](./images/04.webp)

这时朋友扔了个思路过来

![1568387139609](./images/05.webp)

![1568387151036](./images/06.webp)

然后我们进行操作

![1568387171353](./images/07.webp)

用webshell试试

![1568387214830](./images/08.webp)

添加成功了，接下来试着添加到管理组

![1568387290774](./images/09.webp)

猜到还是360在作怪

然后换了个思路，抓lsass内存

![1568387339192](./images/10.webp)

由于是2012，修复了lsass dump内存时会转储明文密码的漏洞，只能dump NTLM的hash，但是运气不错，是个弱口令，cmd5解出来直接登录

![1568387380666](./images/11.webp)

通过登录记录，拿下第二台

![1568387483766](./images/12.webp)
