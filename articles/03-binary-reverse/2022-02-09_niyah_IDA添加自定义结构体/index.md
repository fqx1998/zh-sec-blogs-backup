---
title: IDA添加自定义结构体
author: niyah
blog_name: -NIYAH-
blog_url: http://niyah.cn/
source_url: http://niyah.cn/CTF/IDA%E6%B7%BB%E5%8A%A0%E8%87%AA%E5%AE%9A%E4%B9%89%E7%BB%93%E6%9E%84%E4%BD%93
published_at: '2022-02-09'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- IDA
- PWN
- BUUCTF
- CTF
- C语言
- DASCTF
- Das
- IO_FILE
- LLVM
- PWNHUB
- UAF
- kernel
summary: 在使用 IDA 进行程序分析的时候，通常改变简单数据类型也不能让程序变得可读性更好，这个时候我们就需要简单猜测并恢复一下结构体，让反编译出来的程序可读性更好 在 IDA 选项卡里有这样一个 Structures 结构体选项卡存放了全局的结构体，我们可以在这里添加定义结构体
  使用 Insert 插入一个结构体 在 end...
license: 版权归原作者所有
content_hash: sha256:7ecf4f51b2b3201fdbef9253329142085a3ff12b24d591f020368e4045baadce
---

> **原文标题**：IDA添加自定义结构体
> **作者 / 博客**：niyah（[-NIYAH-](http://niyah.cn/)）
> **原文链接**：<http://niyah.cn/CTF/IDA%E6%B7%BB%E5%8A%A0%E8%87%AA%E5%AE%9A%E4%B9%89%E7%BB%93%E6%9E%84%E4%BD%93>
> **发布日期**：2022-02-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> IDA

# [#](#ida添加自定义结构体) IDA 添加自定义结构体

在使用 IDA 进行程序分析的时候，通常改变简单数据类型也不能让程序变得可读性更好，这个时候我们就需要简单猜测并恢复一下结构体，让反编译出来的程序可读性更好

在 IDA 选项卡里有这样一个 `Structures` 结构体选项卡存放了全局的结构体，我们可以在这里添加定义结构体

![image-20220210164026393](./images/01.webp)

使用 `Insert` 插入一个结构体

![image-20220210164244940](./images/02.png)

在 ends 处按 `D` 可以添加数据结构，不断按 `D` 可以改变数据结构

![image-20220210164505161](./images/03.webp)

在该变量处按 `A` 可以改变成字符串

![image-20220210164613364](./images/04.png)

如果要添加字符类型数组可以在某一个类型的变量处按 `小键盘*` ，这样就会设置成该类型的数组

![image-20220210164839419](./images/05.png)

在设置好结构体之后就可以去程序里对符号按 `Y` 进行类型转化了

![image-20220210165347953](./images/06.png)
