---
title: Volatility初探
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/19/Volatility%E5%88%9D%E6%8E%A2
published_at: '2024-01-19'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- 取证
summary: Volatility初探寻找profile： 1vol -f mem.vmem imageinfo 查看进程： 1vol -f mem.vmem --profile=XXX pslist 进程转储： 1vol -f mem.vmem
  --profile=XXX memdump -p 2012 -D ./ 查看用户密码：...
license: 版权归原作者所有
content_hash: sha256:f5a00929de9e3bbeb559387bb8b743a69f97c418853e3e8dbfb5847b97349c02
---

> **原文标题**：Volatility初探
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/19/Volatility%E5%88%9D%E6%8E%A2>
> **发布日期**：2024-01-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

寻找profile：

```bash
vol -f mem.vmem imageinfo
```

查看进程：

```bash
vol -f mem.vmem --profile=XXX pslist
```

进程转储：

```bash
vol -f mem.vmem --profile=XXX memdump -p 2012 -D ./
```

查看用户密码：

```bash
vol -f mem.vmem --profile=XXX hashdump
```

查看cmd进程：

```bash
vol -f mem.vmem --profile=XXX cmdscan
```

查找flag关键词：

```bash
vol -f mem.vmem --profile=XXX filescan | grep flag
```

文件转储：

```bash
vol -f mem.vmem --profile=XXX dumpfiles -Q 0X00000123456 -D ./
```

查看Windows窗口程序，显示10行内容：

```bash
vol -f mem.vmem --profile=XXX windows | grep flag -A 10
```

从注册表中提取LSA密钥信息：

```bash
vol -f mem.vmem --profile=XXX lsadump
```

列出注册表信息：

```bash
vol -f mem.vmem --profile=XXX hivelist
```

查看进程树：

```bash
vol -f mem.vmem --profile=XXX pstree
```

查看某个进程DLL：

```bash
vol -f mem.vmem --profile=XXX dlllist -p 1234
```

查看notepad文本：

```bash
vol -f mem.vmem --profile=XXX notepad
```

查看有关编辑控件：

```bash
vol -f mem.vmem --profile=XXX editbox
```

保存基于GDI窗口的伪截屏：

```bash
vol -f mem.vmem --profile=XXX screenshot
```

查看剪贴板：

```bash
vol -f mem.vmem --profile=XXX clipboard
```

查看IE浏览器历史记录：

```bash
vol -f mem.vmem --profile=XXX iehistory
```

查看linux_bash命令：

```bash
vol -f mem.vmem --profile=XXX linux_bash
```

分析linux系统的进程和环境：

```bash
vol -f mem.vmem --profile=XXX linux_psaux
```

查看linux的dmesg缓冲区日志消息：

```bash
vol -f mem.vmem --profile=XXX linux_dmesg
```

检查linux系统调用表是否被修改过：

```bash
vol -f mem.vmem --profile=XXX linux_check_syscall | grep HOOKED
```

检查分析内存中恶意软件特征：

```bash
vol -f mem.vmem --profile=XXX malfind
```
