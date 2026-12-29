---
title: 关于C++更换标准库
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/cpp-libc-change
published_at: '2020-03-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- C/C++
summary: 对之前“编译带debug_info的glibc”的补充，讲一下C++如何换库
license: 版权归原作者所有
content_hash: sha256:0badc72f893ee9e2f9006be4ce2103dc08c5aa24b6481f052fa272b6e91cbcf2
---

> **原文标题**：关于C++更换标准库
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/cpp-libc-change>
> **发布日期**：2020-03-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

（ 原文地址：https://0xffff.one/d/504 ）

关于C语言程序的换库很久以前在[编译带debug_info的glibc](https://0xffff.one/d/337)中也提到过一下，首先是用vim把程序的ld连接库更换掉，然后用LD_LIBRARY_PATH设置好libc的路径就可以了，但直到今天做了[CAOV](https://pwnable.tw/challenge/)这道C++题后才发现直接这样搞好像行不通。

![](./images/01.webp)

然后在打算重新编一个stdlibc++时发现，这个库在本地就有了，而且还是不受ld-linux的版本影响的，通过find命令可以找到，通常都在usr目录中可以找到。

![](./images/02.webp)

同样的方法也可以找到另一个缺的库libgcc_s.so.1，据说stdlibc是跟gcc版本有关的（好像是gcc自带的），不同版本的gcc要用对应的stdlibc库。

然后重新组织一下启动命令就可以运行起来了

![](./images/03.webp)

如果要运行题目给的libc库的话可以在重新组织一下启动命令，把题目给的库的路径（库名要跟ldd出来的名字一样）放在LD_LIBRARY_PATH的最前面，因为LD_LIBRARY_PATH的调用顺序是从前到后、从左到右的，因为程序还需要一个libm库，所以要把自己系统的libm路径也加上。

![](./images/04.webp)

（据说用apt也可以下载到带debug_info的stdlibc++的🤔）
