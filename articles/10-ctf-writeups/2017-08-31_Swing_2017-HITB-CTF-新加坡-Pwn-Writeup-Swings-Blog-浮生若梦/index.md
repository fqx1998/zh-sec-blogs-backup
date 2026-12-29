---
title: 2017 HITB CTF 新加坡 Pwn Writeup // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/2017-HITB-CTF-Pwn.html
published_at: '2017-08-31'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 一个参数未初始化造成的问题
license: 版权归原作者所有
content_hash: sha256:8fd2d2bdd41b9494a73467852ae275721437459d463ad3e2a0612317fb332177
---

> **原文标题**：2017 HITB CTF 新加坡 Pwn Writeup // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/2017-HITB-CTF-Pwn.html>
> **发布日期**：2017-08-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20170901

程序分析

这是一个菜单程序。
[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-01.jpg)
其有三个主要功能

### 功能一 go

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitc-pwn-02.jpg)

首先，其会询问你要挑战的总关卡
之后会再一次询问，是否要增加关卡

[![](./images/03.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitbctf-pwn-03.jpg)

有一个地方值得注意，如果我们在询问level的时候 输入 负数，那么程序将打印出Coward，然后继续询问因此，这一次无论大小，Any more后输入的值都将直接加在v5上， 然而现在的v5还没有进行初始化。

以及，第二次询问的时候没有判断是否小于0.
我们可以看到 level 函数 如图

[![](./images/04.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-04.jpg)

往buf 读入了0x400的数据，有一个明显的栈溢出。

[![](./images/05.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-05.jpg)

检查一下程序开启的保护。

### 功能二 Hint

[![](./images/06.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-06.jpg)

从汇编代码中，我们可以看到，当执行 hint后，无论在哪个分支上，system函数地址都被放到了栈上。

### 功能三 give up

退出程序，

## 利用思路

我们在调试的时候会发现，未初始化的v5 和 system的地址复用了，这就意味着我们已经得到了一个地址，但是由于开启了pie，我们还是不不能完全的控制这个地址去getshell。

题目给了libc 那么我是否能利用libc？
[![](./images/07.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-07.jpg)

[![](./images/08.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-08.jpg)

在libc中，我们发现，system的地址和one gadget rce 的地址 相差0x4526a-0x45390

那么如果我们对那个未初始化的参数进行减法运算最后是不是就而已调用到one gadget rce了呢？

那么接下来的另外一个问题，就是如何控制eip，跳转到这个参数地址了

[![](./images/09.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-09.jpg)

vmmp中存在 vsyscall

[![](./images/10.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/17-hitb-pwn-10.jpg)

构造一个ret rop链，不断的去接近目标地址即可。

EOFCHECKSUM_OK
