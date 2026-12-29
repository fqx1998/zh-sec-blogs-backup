---
title: 2018 N1CTF Misc部分 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/2018-N1CTF-Misc-part.html
published_at: '2018-03-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Know it then hack it!
license: 版权归原作者所有
content_hash: sha256:27b198ccbab0f2a9c3156168fa068d995ea478f1c977af5a9d9aa9b4d0be10f5
---

> **原文标题**：2018 N1CTF Misc部分 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/2018-N1CTF-Misc-part.html>
> **发布日期**：2018-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20180315

PPC

## Lostme

与人工智障斗智斗勇系列，下输即获得flag

N1CTF{Oh!you_1ose_t0_AI_hhhhhh}

# Misc

## Lipstick

先是一层LSB，得到一个ZIP 文件，然而ZIP是有密码的。

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-lipstick-01.jpg)

在红色通道发现了YSL字样，以及hint给的21个二进制字符串，于是猜测压缩包密码为YSL口红色号且有21个数值。

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-lipstick-02.jpg)

通过取色器的对比，找到色号

1，27 ，59 ，11 ，23 ，7 ，57，1 ，1 ，76 ，222 ，1，1，50 ，214 ，6 ，77 ，50，53，214 ，6

紧接着将色号转为二进制数值，

[![](./images/03.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/n1ctf-misc01-03.jpg)

得到ZIP密码为白学家。

[![](./images/04.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-misc01-03.jpg)

得到flag：

flag{White_Album_is_Really_worth_watching_on_White_Valentine’s_Day}

## APFS

首先题目下载下来是一个dmg文件，有一个加密key，通过strings可以获取Key为 N1CTF_APFS

[![](./images/05.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-apfs-01.jpg)

通过题目的hint 得知 题目相关点应为APFS的snapshot新特性。

[![](./images/06.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-apfs-02.jpg)

通过 tmutil listlocalsnapshots . 得到当前APFS的一个快照为CTF,通过mount_apfs -s ctf /Volumes/N1CTF_APFS ~/temp/ 进行挂载。

[![](./images/07.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-apfs-03.jpg)

根据几个提示，不难猜测数据 为MODIFY TIME的最低有效为，首先分别获取快照前和快照后两部分的MODIFY时间。且为纳秒级别数据。

[![](./images/08.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-apfs-04.jpg)

[![](./images/09.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-apfs-05.jpg)

获取时间后，去取两个串的最低有效位。分别是

2 4 0 4 5 4 0 3 0 1 0 0 5 0 0 0 0 0 2 0 4 0 0 0 0 0 0 6 7 5 6 3 3 1 4 4 6 1 7 2 4 3 3 4 6 6 1 6 1 4 2 0 0 0 0 0 0 0 0 2 2 4 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 3 1 4 6 6 1 4 1 3 1 6 2 7 1 6 4 3 6 0 7 2 3 7 4 6 6 4 5 6 2 3 2 3 3 2 1 2 6 6 5 3 6 6 5 6 2 2 6 3 0 7 4 4 3 0 4 7 5 6 2 6 1 6 5 6 7 4 7 2 7 1 4 5 6 3 5 3 1 5 7 5 3 5 6 6 7 2 2 5 1 5 5 1 4 5 0 6 3 2 1 4 3 1 3 1 2 1 5 3 7 5 6 2 4 5 1 5 5 0 6 4 5 3 7 4 3 2 4 4 5 1 3 0 5 4 4 6 5 7 3 3 0 6 2 5 6 3 3 0 0 0 6 2 4 0 4 5 4 0 1 0 0 4 3 7 4 0 0 0 2 4 0 0 0 0 1 0 2 0 0 0 0 0 0 3 3 6 7 1 5 4 6 2 3 0 7 5 2 1 5 6 3 3 0 7 0 6 1 0 0 0 0 0 0 0 0 1 1 2 0 0 0 0 0 0 0 0 0 4 0 0 0 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 4 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 6 3 1 5 4 3 0 2 6 3 4 5 6 3 5 0 7 4 1 6 4 0 2 4 0 0 0 4 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 1 4 0 0 0 1 2 3 7 4 7 6 4 1 4 6 1 2 2 6 5 6 4 6 0 0 4 6 2 3 7 3 5 4 1 7 2 0 4 5 3 2 3 2 3 0 0 2 6 7 3 3 6 2 0 2 5 0 3 0 3 5 4 7 5 1 4 0 1 2 4 0 4 5 4 0 5 0 1 4 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 4 0 0 2 6 4 0 0 0 0 0 0 0 0 5 3 4 0 0 0 0 0 0 0 0 0 0 0 0 0

和

0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 5 5 3 0 1 0 0 4 0 0 0 0 7 3 6 5 5 3 5 0 4 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 3 5 1 1 0 5 6 0 6 7 2 4 6 0 6 7 1 0 3 2 2 5 2 5 6 2 6 1 2 2 5 1 0 2 3 0 7 2 6 0 3 5 7 0 6 1 3 1 2 3 5 7 3 2 7 3 2 0 2 2 3 4 5 6 6 1 7 4 2 4 5 1 2 5 3 2 0 5 6 5 1 1 2 4 7 4 0 2 1 1 1 6 2 1 6 5 6 7 4 7 3 2 6 7 6 7 3 0 4 5 6 3 7 4 1 6 3 1 2 5 6 4 0 1 1 7 4 4 7 4 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2 6 5 4 0 4 0 2 0 0 0 0 3 5 7 2 6 5 6 4 2 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 7 4 3 1 5 0 3 5 7 3 5 3 4 0 6 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0

前后分别异或得到另外一组，然后进行一次二进制转换。然后进行拼接，8bit一个字节，

[![](./images/10.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/18-n1ctf-apfs-06.jpg)

得到ZIP，尝试了一开始dmg的密码，即为ZIP密码，得到flag

N1CTF{APFS_a_N3xt_30_Year_Filesystem}

EOFCHECKSUM_OK
