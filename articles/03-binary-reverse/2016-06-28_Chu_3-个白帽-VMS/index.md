---
title: 3 个白帽 - VMS
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/baimao-vms
published_at: '2016-06-28'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:f78df3833f749816152a9cede1ba0e2c222e15dadce2ba334de83b2c2e1c581c
---

> **原文标题**：3 个白帽 - VMS
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/baimao-vms>
> **发布日期**：2016-06-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2016-06-28 21:23
更新时间: 2016-06-28 21:23

rss 里面落下好多文章没有看，看到这道题的时候已经过去了近一个月 :(。来来回回搞了一个星期，真是菜。

## 逆向

程序相对简单，逆向中碰到的唯一略微难理解的地方可能就是堆指针的加密，这个在我以前做过的题目中是没有遇到过的。

## 漏洞

### UAF

这个 UAF 很容易就能看出来，程序在 Edit 漏洞信息时，没有判断漏洞是否在使用中，只是根据漏洞名称进行遍历，导致可以修改已经删除漏洞的 Rank、Detail。

![](./images/01.png)

### 信息泄露

程序中编写了函数 StdRead，为从 STDIN 中读到的数据后添加 “\x00”，导致没有办法通过 read 来进行信息泄露。但是程序中在 Add 和 Edit 时，如果 Rank 不大于 0，则不会去设置它。结合 fastbins 的特性，可以用来泄露堆地址。

![](./images/02.png)

（这个点感觉真的很隐晦，我自己看的时候完全没有注意到，看了 Drops 中的 writeup 才了解到的，看来还是不够细心。）

## 防护措施

为了增大漏洞利用的难度，出题者开启了一些安全措施并自己编写了 Check 函数。

### FULL RELRO

checksec 可以看到程序开了 RELRO，以前没有接触过这个防护措施，Google 了下发现主要的影响是 got 表只读。

> On current Linux, your binaries are often compiled with RELRO. So that mean that following sections are mapped as read-only:
> .ctors .dtors .jcr .dynamic .got

这个 UAF 漏洞最后能达到的效果是任意地址写，如果 got 只读对利用会有很大影响。继续 Google，找到了两个绕过的方式：

- fini()
- __free_hook()

Drops 上的 writeup 也是利用的 __free_hook 这种方式。

### 堆指针加密

作者很“心机”，为了防止直接通过 UAF 修改 DetailAddr 指针，将堆地址异或后放入表/结构体中。如果想要修改指针就必须泄露出异或的 key。

### HeapPointerCheck

在 Add、Edit、Delete 功能中，程序会首先对堆地址进行 check。这个 check 最终我也没有绕过，看 writeup 上讲是因为 check 不严谨，多次尝试是有一定几率绕过的，糖果师傅也这样说。在 writeup 的评论中作者回复说可以通过将全局变量重写为无穷大进行绕过，但是我并没有想到办法去重写。

## 问题

### x64 下 fastbins 的大小限制是？

这道题目最开始时我完全没有想到 fastbin，因为 Vuln 的结构体是 104，按照市面上大部分文章所讲，fastbin 的大小限制应该是 16-64，它是不属于其中的。但是实际调试过程中发现这个大小是与系统位数有关的，x64 下相应的限制应该是 32-128。

### fastbins 真的不合并？

在写 exp 的过程中遇到了一个问题：泄露堆地址时如果先删除 Vuln0 再删除 Vuln1，会导致 fastbins 中的 chunk 合并，但是同样的在目前大家写的文章中都是说 fastbins 是不合并的。深究下发现了这篇文章：[ptmalloc中的fastbin chunk的合并过程](http://blog.chinaunix.net/uid-27767798-id-4107020.html) 解决了我的疑惑。这道题目中的情景是系统在 free 的 chunk 如果与 top chunk 相邻，那么当它与 top chunk 合并时系统回去尝试合并 fastbin 中的 chunk，减少碎片化。

## 利用

直接贴 EXP 出来吧，思路通了结合注释还是比较容易理解的：https://gist.github.com/chuhades/73b1237c1429f384f980d7bb0328fa9c

其实基本与 Drops 上面是一样的 :D

## References

- [三个白帽-来 PWN 我一下好吗 writeup](http://drops.wooyun.org/binary/16257)
- [The Art Of ELF: Analysis and Exploitations](http://fluxius.handgrep.se/2011/10/20/the-art-of-elf-analysises-and-exploitations/)
- [RELRO & ASLR & NX](http://users.suse.com/~krahmer/relro.txt)
- [Malloc 碎碎念](http://www.cnblogs.com/wangaohui/p/5190889.html)
- [ptmalloc 中的 fastbin chunk 的合并过程](http://blog.chinaunix.net/uid-27767798-id-4107020.html)
