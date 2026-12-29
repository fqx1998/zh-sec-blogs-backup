---
title: 解决升级pwntools gdb.attach不能弹起gdb // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/after-upgrade-gdb-wont-attach-to-process.html
published_at: '2017-04-22'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: RT
license: 版权归原作者所有
content_hash: sha256:7b8a7f5caea649475d1e5e6b53d01e3d6f3da1b1d79f9291f179c30ba70e7a0e
---

> **原文标题**：解决升级pwntools gdb.attach不能弹起gdb // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/after-upgrade-gdb-wont-attach-to-process.html>
> **发布日期**：2017-04-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20170423

问题

[![](./images/01.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/fix-gdb-01.jpg)

发现 `gdb.attach`弹不出gdb窗口了…

后来发现问题出在ubuntu身上，

Ubuntu引入了一个补丁来禁止非root用户对非子进程的追踪 - 即。只有作为另一个进程的父进程的进程可以为普通用户追踪它，而root仍然可以追踪每个进程。所以为什么你可以使用gdb来通过sudo来附加。

所以我们需要使用root权限，来运行我们的`gdb.attach`

# 解决

但是，我们不也非得用`sudo`

## 临时解决方案

`echo 0 | sudo tee /proc/sys/kernel/yama/ptrace_scope`

# 长久解决方案

修改 `/etc/sysctl.d/10-ptrace.conf`

​ 修改内容 `kernel.yama.ptrace_scope = 1`

​ 结果为 `kernel.yama.ptrace_scope = 0`

EOFCHECKSUM_OK
