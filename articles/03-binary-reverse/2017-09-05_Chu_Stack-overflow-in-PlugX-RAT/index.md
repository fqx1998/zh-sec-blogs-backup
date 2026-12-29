---
title: Stack overflow in PlugX RAT
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/plugx-stackoverflow
published_at: '2017-09-05'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:5903fd6f7ee31da48805679e8c7fe84d33ae7474ca8bdc289214123aeeabfe66
---

> **原文标题**：Stack overflow in PlugX RAT
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/plugx-stackoverflow>
> **发布日期**：2017-09-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2017-09-05 18:19
更新时间: 2017-09-05 18:19

Black Hat USA 2017 上 @professor__plum 分享了几款常见RAT（Xtreme、PlugX、Gh0st）中存在的漏洞，利用这些漏洞可以反向攻击 C&C Server，本文以 PlugX RAT 为例进行漏洞分析。

## 1. 漏洞分析

### 1.1 Delphi

![](./images/01.webp)

PlugX RAT 由 Delphi 语言开发，直接使用 IDA 对其分析会因缺少符号表导致系统库函数无法识别，分析起来非常不方便。可以使用 IDR 加载 bin 文件，导出 IDC 脚本供 IDA 使用，如下：

![](./images/02.webp)

逆向 Delphi 程序时还需要注意的一点就是传参方式，Delphi 中默认的传参方式是前 3 个参数通过寄存器 eax、edx、ecx 传递，其余参数通过堆栈传递，如上图中 `ShowMessage`、`MoveMemory` 的调用。

### 1.2 漏洞成因

漏洞出现在 Server 与 Client 的通信中：

![](./images/03.webp)

Server 在接收到客户端的请求包后首先对包头进行解析，而后将整个包完整地拷贝到栈上 (0x00549D51 MoveMemory)，典型的栈溢出。有趣的是，在内存拷贝操作的之后开发者再一次对包进行解析 (0x00549D93 DecodePacket_)，在其中判断包的大小并且如果数据过大会进行弹框提示：

![](./images/04.webp)

但此时上层栈帧已被破坏，再做检查为时已晚。

## 2. 漏洞利用

### 2.1 加解密函数

目前市面的 PlugX RAT 大概有 3 个版本，对此漏洞而言区别主要在于它们对流量加解密方式的不同：

![](./images/05.webp)

以 Type I 为例可编写如下加解密函数：

![](./images/06.webp)

### 2.2 保护机制的绕过

![](./images/07.webp)

No GS、NO PIE，只需要考虑 DEP，而程序中存在丰富的 Gadgets，例如 `CreateProcess`、`WinExec`、`VirtualAlloc`、`VirtualProtect` 等，这使得通过 ROP 绕过 DEP 变得十分简单。

基于 `VirtualProtect` 可编写如下 ROP：

![](./images/08.webp)

### 2.3 利用截图

![](./images/09.webp)

可下载样本、IDB 及完整的 exploit：[GitHub](https://github.com/chu1337/bh17-plugx-stack-overflow)

## 3. 参考

- <https://www.blackhat.com/docs/us-17/thursday/us-17-Grange-Digital-Vengeance-Exploiting-The-Most-Notorious-C&C-Toolkits.pdf>
- <https://www.blackhat.com/docs/asia-14/materials/Haruyama/Asia-14-Haruyama-I-Know-You-Want-Me-Unplugging-PlugX.pdf>
