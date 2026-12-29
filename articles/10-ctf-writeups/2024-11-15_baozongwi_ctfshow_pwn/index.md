---
title: ctfshow_pwn
author: baozongwi
blog_name: baozongwi's blog
blog_url: https://baozongwi.xyz/
source_url: https://baozongwi.xyz/p/ctfshow-pwn
published_at: '2024-11-15'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 买了个会员
license: 版权归原作者所有
content_hash: sha256:368c2c3fd346c03959541a9ce940112fb76ae86cdc358038ef5ffe34717c94a0
---

> **原文标题**：ctfshow_pwn
> **作者 / 博客**：baozongwi（[baozongwi's blog](https://baozongwi.xyz/)）
> **原文链接**：<https://baozongwi.xyz/p/ctfshow-pwn>
> **发布日期**：2024-11-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0x01 前言

听大菜鸡师傅说要涨价了，赶紧入手了一个会员，慢慢打吧，不想学web的时候就看一下

# 0x02 question

## Test_your_nc

### pwn0

![image](./images/01.webp)

盯着然后拿flag

### pwn1

这里就要用IDA了，找找教程，OK看不懂找不到。找的师傅们要的

F5跟进

![image](./images/02.webp)

不知道怎么搞的，乱按看到直接给flag，链接就好了

### pwn2

![image](./images/03.webp)

这是什么好像是直接给shell?，链接就有shell，RCE就可以了

### pwn3

![image](./images/04.webp)

这不就搞到了

### pwn4

![image](./images/05.webp)

输入就给shell
