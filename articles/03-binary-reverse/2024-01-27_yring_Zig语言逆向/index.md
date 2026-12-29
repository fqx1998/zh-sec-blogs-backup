---
title: Zig语言逆向
author: yring
blog_name: yring
blog_url: https://yring-me.com/
source_url: https://yring-me.com/2024/01/28/zig
published_at: '2024-01-27'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- reverse
summary: 一种黑盒处理的思路
license: 版权归原作者所有
content_hash: sha256:f1c6d26e30aed8ae189146f32f4be68f63696e31773c4f66fb1ef717d92525c6
---

> **原文标题**：Zig语言逆向
> **作者 / 博客**：yring（[yring](https://yring-me.com/)）
> **原文链接**：<https://yring-me.com/2024/01/28/zig>
> **发布日期**：2024-01-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一种黑盒处理的思路

题目给了两个文件

![](./images/01.webp)

其中`elf`是由`zig`语言编写的程序，`secret.enc`就应该是这个程序的加密输出，可以先看看这个加密文件

![](./images/02.webp)

很明显的一个图片格式，那么猜测这个程序就是把输入转化为图像。

做个测试

![](./images/03.webp)

自定义一个文件，并写入内容，然后运行程序加密得到`1.txt.enc`，然后再读一读像素

![](./images/04.webp)

发现就是把输入当作像素值而已，并没有做什么中间加密过程，那么同样解密就可以了

![截屏2024-01-28 02.11.01](./images/05.webp)

`MAPNA{__ZiG__JOEG_!M39e_2nC1DeR^rEv3R5e"! }`

后记：如果选择使用IDA打开ELF文件，那么应该也是能做的，不过`zig`的汇编并不好看，这样做耗时但并不讨好
