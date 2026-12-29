---
title: UPX动态脱壳
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/11/17/UPX%E5%8A%A8%E6%80%81%E8%84%B1%E5%A3%B3
published_at: '2023-11-17'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: UPX动态脱壳 找壳的入口点，即xdbg的EntryPoint，会发现有pushad或4个push。 F8过所有push，在栈窗口中ESP右键打硬件访问断点4Bytes。F9过。 打开Scylla并附加进程。 一般pop后离真正的OEP不远了，找跳转较远的jmp，跳转地址即为真正的OEP。Scylla中输入OEP，du...
license: 版权归原作者所有
content_hash: sha256:eb51ddaf4dfd41ac731ffb39d68c9ccde52a54fdbee2446d35f8c83ad0d4603e
---

> **原文标题**：UPX动态脱壳
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/11/17/UPX%E5%8A%A8%E6%80%81%E8%84%B1%E5%A3%B3>
> **发布日期**：2023-11-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

- 找壳的入口点，即xdbg的EntryPoint，会发现有pushad或4个push。
- F8过所有push，在栈窗口中ESP右键打硬件访问断点4Bytes。F9过。
- 打开Scylla并附加进程。
- 一般pop后离真正的OEP不远了，找跳转较远的jmp，跳转地址即为真正的OEP。Scylla中输入OEP，dump到本地。
- 此时程序无法运行，但可IDA分析，因为IAT损坏。
- Scylla使用IAT Autosearch，不要选择高级搜索。再Get Imports，再Fix Dump选择刚才dump的文件。
