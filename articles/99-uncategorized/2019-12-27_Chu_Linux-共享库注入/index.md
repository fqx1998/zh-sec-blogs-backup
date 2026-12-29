---
title: Linux 共享库注入
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/linux-inject-so
published_at: '2019-12-27'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:bd0dc79d15b2093dc3ff28c1ea46a9b411d0b8b4dcea4a8a814e3fe1983fad2d
---

> **原文标题**：Linux 共享库注入
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/linux-inject-so>
> **发布日期**：2019-12-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2019-12-27 10:43
更新时间: 2019-12-27 15:16

读《Learning Linux Binary Analysis》时了解到的「老技术」，自己实践了下。

整体思路：

1. 查找 libc.so 加载基址
2. 解析 libc.so 查找 `__libc_dlopen_mode` 地址
3. 向目标进程写入需要注入的 so 的路径、调用 `__libc_dlopen_mode` 的 shellcode
4. 设置参数，远程调用 shellcode
5. 恢复目标进程

具体实现见代码：

<http://git.sh3ll.me/chu/linux-library-inject>
