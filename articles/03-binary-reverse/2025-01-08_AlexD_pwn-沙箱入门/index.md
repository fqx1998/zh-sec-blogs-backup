---
title: 'pwn: 沙箱入门'
author: AlexD
blog_name: Alex
blog_url: https://alexdkfighter.github.io/
source_url: https://alexdkfighter.github.io/2025/01/09/pwn/%E6%B2%99%E7%AE%B1%E5%85%A5%E9%97%A8
published_at: '2025-01-08'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- pwn基础
summary: 沙箱，用来控制shellcode的。在函数中会有sandbox函数。 我们用Newstar的一个题为例子讲解。 如何查看沙箱 检测工具seccomp-tools 安装： sudo apt install gcc ruby-dev
  sudo gem install seccomp-tools 使用： seccomp-to...
license: 版权归原作者所有
content_hash: sha256:d5669a374c7a6903aca84b96fd019ab4cb705c5a5924aaf91dee94ef3e80b268
---

> **原文标题**：pwn: 沙箱入门
> **作者 / 博客**：AlexD（[Alex](https://alexdkfighter.github.io/)）
> **原文链接**：<https://alexdkfighter.github.io/2025/01/09/pwn/%E6%B2%99%E7%AE%B1%E5%85%A5%E9%97%A8>
> **发布日期**：2025-01-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

沙箱，用来控制shellcode的。在函数中会有sandbox函数。
我们用Newstar的一个题为例子讲解。

## 如何查看沙箱

### 检测工具seccomp-tools

#### 安装：

sudo apt install gcc ruby-dev
sudo gem install seccomp-tools

#### 使用：

seccomp-tools dump ./pwn
[![2024-12-25-164132.png](./images/01.webp)](https://postimg.cc/7JY5dvB9)
这样可以看到我们被禁止使用的函数有3个：sendfile、execve、exeveat

## 题目例子

[Easy_Shellcode](https://github.com/alexdkfighter/CTFblog-challenge/tree/main/shellcode/Easy_Shellcode)

```
┌──(kali㉿Alex-KaliServer)-[/mnt/c/Users/Lenovo/Downloads]
└─$ seccomp-tools dump ./Easy_Shellcode
Welcome to Shellcode World!

 line  CODE  JT   JF      K
=================================
 0000: 0x20 0x00 0x00 0x00000004  A = arch
 0001: 0x15 0x00 0x07 0xc000003e  if (A != ARCH_X86_64) goto 0009
 0002: 0x20 0x00 0x00 0x00000000  A = sys_number
 0003: 0x15 0x00 0x01 0x0000003b  if (A != execve) goto 0005
 0004: 0x06 0x00 0x00 0x00000000  return KILL
 0005: 0x15 0x00 0x01 0x00000142  if (A != execveat) goto 0007
 0006: 0x06 0x00 0x00 0x00000000  return KILL
 0007: 0x15 0x00 0x01 0x00000002  if (A != open) goto 0009
 0008: 0x06 0x00 0x00 0x00000000  return KILL
 0009: 0x15 0x00 0x01 0x00000101  if (A != 257) goto 0011 //openat
 0010: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0011: 0x15 0x00 0x01 0x000001b5  if (A != 437) goto 0013
 0012: 0x06 0x00 0x00 0x00000000  return KILL
 0013: 0x15 0x00 0x01 0x00000000  if (A != 0) goto 0015 //read
 0014: 0x06 0x00 0x00 0x00000000  return KILL
 0015: 0x15 0x00 0x01 0x00000013  if (A != 19) goto 0017 //readv
 0016: 0x06 0x00 0x00 0x00000000  return KILL
 0017: 0x15 0x00 0x01 0x00000127  if (A != 295) goto 0019 //preadv
 0018: 0x06 0x00 0x00 0x00000000  return KILL
 0019: 0x15 0x00 0x01 0x00000147  if (A != 327) goto 0021
 0020: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0021: 0x15 0x00 0x01 0x00000011  if (A != 17) goto 0023 //pread64
 0022: 0x06 0x00 0x00 0x00000000  return KILL
 0023: 0x15 0x00 0x01 0x00000001  if (A != 1) goto 0025 //write
 0024: 0x06 0x00 0x00 0x00000000  return KILL
 0025: 0x15 0x00 0x01 0x00000014  if (A != 20) goto 0027 //writev
 0026: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0027: 0x06 0x00 0x00 0x7fff0000  return ALLOW
```

> 直接看系统调用表找到对应的函数（本人为了方便，已经手动添加）

我们可以看到我们被禁用了`execve` 和 `execveat`
所以我们只能使用ORW（open read write）来得到 flag
同时，程序也禁用了常规的 `open` `read` `write`，需要我们找到他们的替代品

- 对于 `open`，我们可以选择使用 `openat` 或者 `openat2`（本题已禁用）
- 对于 `read`，我们可以选择使用 `readv`、`preadv`、`preadv2`（本题可用），`pread64` 或者 `mmap`（本题可用）
- 对于 `write`，我们可以选择使用 `writev`（本题可用），`sendfile`（本题可用，且能省略`read`）等
  关于orw：[Seccomp学习(2) | D0wnBe@t](https://downbeat.top/2024/11/14/Seccomp%E5%AD%A6%E4%B9%A0-2/)
  本处使用了原题解的函数openat和sendfile

> 如果你需要运行成功的回应，请使用root用户在根目录新建flag文件，写入一个伪造的flag即可。（大概率你以后也会用的上。）
