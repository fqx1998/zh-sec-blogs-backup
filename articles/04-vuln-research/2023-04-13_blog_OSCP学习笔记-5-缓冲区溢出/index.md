---
title: OSCP学习笔记（5）——缓冲区溢出
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/04/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%885%EF%BC%89-%E7%BC%93%E5%86%B2%E5%8C%BA%E6%BA%A2%E5%87%BA
published_at: '2023-04-13'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- OSCP
- 渗透
summary: 下面以x86架构为例 缓存结构 x86架构的计算机最多可管理4GB内存 堆栈 堆栈内存是以LIFO结构被CPU…
license: 版权归原作者所有
content_hash: sha256:b977fbc2f7f367942c3ea9b3b64e8404586f46eee59406ded1c98eb5dbf0f343
---

> **原文标题**：OSCP学习笔记（5）——缓冲区溢出
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/04/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%885%EF%BC%89-%E7%BC%93%E5%86%B2%E5%8C%BA%E6%BA%A2%E5%87%BA>
> **发布日期**：2023-04-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

下面以x86架构为例

### 缓存结构

[![](./images/01.webp)](/wp-content/uploads/2023/04/wp_editor_md_3c13e94fd56b3fbbfd5b3fb1072ebfc9.jpg)
x86架构的计算机最多可管理4GB内存

### 堆栈

堆栈内存是以LIFO结构被CPU访问（Last-In,First-Out）
函数返回时需要读取返回地址
会存在堆栈溢出操作

### CPU寄存器

x86寄存器指令为32位，4个字节，首个字节为操作符
EBP基指针（访问堆栈）<–一般来说程序访问临时变量就在这里
EIP指令指针（命令跳转）<–覆盖这个指令指针可以执行任意指令

### Immunity Debugger

一个二进制程序调试器
可以通过断点等方式，跟踪程序执行过程，利用某些EIP指针实现命令执行

TODO:实操

###
