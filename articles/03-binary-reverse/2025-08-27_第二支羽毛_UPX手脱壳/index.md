---
title: UPX手脱壳
author: 第二支羽毛
blog_name: Born to Shine
blog_url: https://seeker-fang.github.io/
source_url: https://seeker-fang.github.io/2025/08/27/UPX%E6%89%8B%E8%84%B1%E5%A3%B3
published_at: '2025-08-27'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- upx
summary: UPX手脱壳寻找OEPESP 定律法是脱壳的利器, 是应用频率最高的脱壳方法之一，它的原理在于利用程序中堆栈平衡来快速找到 OEP。 由于在程序自解密或者自解压过程中，不少壳会先将当前寄存器状态压栈，如使用 pushad，在解压结束后会将之前的寄存器值出栈，如使用
  popad。因此在寄存器出栈时，往往程序代码被恢复，此...
license: 版权归原作者所有
content_hash: sha256:5ad086547eaea0da81a6b51fddc258add52ad266dfabf2bc3552f409cef623d4
---

> **原文标题**：UPX手脱壳
> **作者 / 博客**：第二支羽毛（[Born to Shine](https://seeker-fang.github.io/)）
> **原文链接**：<https://seeker-fang.github.io/2025/08/27/UPX%E6%89%8B%E8%84%B1%E5%A3%B3>
> **发布日期**：2025-08-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 寻找OEP

**ESP 定律法**是脱壳的利器, 是应用频率最高的脱壳方法之一，它的原理在于利用程序中堆栈平衡来快速找到 OEP。

由于在程序自解密或者自解压过程中，不少壳会先将当前寄存器状态压栈，如使用 pushad，在解压结束后会将之前的寄存器值出栈，如使用 popad。因此在寄存器出栈时，往往程序代码被恢复，此时硬件断点触发。然后在程序当前位置，只需要少许单步操作，就很容易到达正确的 OEP 位置。

1. 程序刚载入开始 pushad/pushfd
2. 将寄存器压栈后就在 ESP/RSP 寄存器所在地址处设硬件访问断点
3. 运行程序，触发断点

找到 pushad 。`pushad` = 一次性保存所有通用寄存器到栈。有的时候不是pushad，而是一连串的 push 将通用寄存器入栈也是一样的。

![](./images/01.webp)

然后在这个地址处设硬件断点，**硬件断点，访问 -> 4字节**

![](./images/02.webp)

然后直接运行，看到程序跳到 popad，显而易见的程序进行弹栈操作后又进行了jmp 跳转，跳到了比较远的位置，进行大跳转的jump地址就是OEP的所在地址。在这里打上断点直接跟进去，里面就是程序的OEP。

![](./images/03.webp)

## Dump 及 IAT 修复

找到 OEP 后，通过 x64dbg 自带的 Scylla 插件即可完成 Dump 及 IAT 修复。在弹出的窗口中点击 Dump，并设置保存路径。

![](./images/04.webp)

dump 的默认文件名为 原文件名_dump.exe，之后点击 IAT Autosearch，会弹出一个警告：

![](./images/05.webp)

选择 **是** 后，会显示找到的 IAT 地址及大小：

![](./images/06.webp)

此时再点击 Get Imports，插件会列出找到的所有导入信息，如果有红叉需要手动删除：

![](./images/07.webp)

接着点击 Fix Dump，选择刚才 dump 的 exe，插件会在同级目录下生成一个新程序 原文件名_dump_SCY.exe。

![](./images/08.webp)

## 去重定位

但此时该 exe 可能仍旧不能运行，我们需要修改其 PE 结构中的两个字段值：

**File Header 的 Charateristics**

**Optional Header 的 DllCharateristics**

我们可以使用 **CFFExplorerVII (小辣椒)** 等工具来进行编辑。

首先修改 File Header 的 Charateristics，勾选 Relocation info stripped from file。

![](./images/09.webp)

然后修改 Optional Header 的 DllCharateristics，取消勾选 DLL can move。

![](./images/10.webp)

最后保存就好了，这样UPX壳就去除成功了，使用IDA打开，也能找到main函数

![](./images/11.webp)
