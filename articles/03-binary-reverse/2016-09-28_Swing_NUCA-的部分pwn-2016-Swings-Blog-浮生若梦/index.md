---
title: NUCA 的部分pwn-2016 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/2016-NUCA-pwn-Writeup.html
published_at: '2016-09-28'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 人比人 气死人 我好垃圾
license: 版权归原作者所有
content_hash: sha256:820ba5dee8747585a64a397d47b77d73ad4f1697ad1aa5690bf77395821e3398
---

> **原文标题**：NUCA 的部分pwn-2016 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/2016-NUCA-pwn-Writeup.html>
> **发布日期**：2016-09-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160929

一直没敢做的pwn 今天NUCA把题重新放了出来

事后发现其实挺简单

# Login

[![](./images/01.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/3620347.jpg)

将我们输入的密码进行了base64编码

[![](./images/02.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/46920513.jpg)

然后打开password.txt
在主函数有一个很重要的地方
就是如果staus==Y 那么会读取flag的内容
问题来怎么样staus才会等于`Y`
从伪代码中我们知道 `!verify()`的时候我们才能得到flag

[![](./images/03.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/83392328.jpg)

看看相关函数
只要编码后的结果覆盖后面的标志位为Y即可，所以发送一堆X就可获得flag

EOFCHECKSUM_OK
