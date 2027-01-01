---
title: IDA Pro 9.0 Beta2 Local Windows Debugger Crash
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/ida-pro-9-0-beta2-local-windows-debugger-crash
published_at: '2024-08-14'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- IDA Pro
- 逆向工程
summary: 问题描述在使用 Local Windows Debugger 时，通过终止程序的方式结束调试会导致 IDA 发生 Crash. 问题分析通过查看 dmp 文件，可以找到 Crash 发生的地方为 0x10B953 对 IDA
  Pro Crash 处进行调试发现，原因为 (dbg + 0x38) 处的堆块已经被释放，(*...
license: 版权归原作者所有
content_hash: sha256:362f27344a173bac996aa834229a50b1dae5ee5489e7b4bd39f2330ea3365783
---

> **原文标题**：IDA Pro 9.0 Beta2 Local Windows Debugger Crash
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/ida-pro-9-0-beta2-local-windows-debugger-crash>
> **发布日期**：2024-08-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## **问题描述**

在使用 Local Windows Debugger 时，通过终止程序的方式结束调试会导致 IDA 发生 Crash.

## **问题分析**

通过查看 dmp 文件，可以找到 Crash 发生的地方为 `0x10B953`

![image-20240815203808698.png](./images/01.webp)

对 IDA Pro Crash 处进行调试发现，原因为 *(dbg + 0x38) 处的堆块已经被释放，*(*(dbg + 0x38) + rax)又被别的地方申请后设置成了 0，导致 rdx 取到的值为 0，进而导致 rdx - rbx + rbx 为 0，出现空指针异常，显然这是一个典型的 UAF 漏洞。

![image-20240815204349563.png](./images/02.webp)

### **临时修复**

在 free 函数下条件断点，发现 *(dbg + 0x38) 是在下图所示位置 free 的，在 win32_user64.dll 中的 RVA: 0x3A1C，把此处 free 调用 NOP 掉即可修复。

![image-20240815210322725.png](./images/03.webp)
