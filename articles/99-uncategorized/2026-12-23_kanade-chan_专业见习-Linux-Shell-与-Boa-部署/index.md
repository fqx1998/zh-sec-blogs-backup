---
title: 专业见习：Linux、Shell 与 Boa 部署
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/misc/jianxi
published_at: '2026-12-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Boa
- C
- Shell
- WSL2
- Linux
summary: 槽点满满的“专业见习”三天课程期间的一些杂记。 三天里从在 Windows 上装 Linux 开始，写了几个 Shell 脚本，摸了一遍 Linux 系统调用，最后从源码编译并部署了一个 Boa 0.94.13 服务器，还研究了一下怎么接
  C 语言 CGI。内容不算深，但把“环境搭建 → 脚本 → 系统调用 → 网络编...
license: 版权归原作者所有
content_hash: sha256:69d1dfaad63c137bafae3b4c7ca5a9ead90c312fbc8f26fab3940402f5dc438f
---

> **原文标题**：专业见习：Linux、Shell 与 Boa 部署
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/misc/jianxi>
> **发布日期**：2026-12-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/12/23大约 1 分钟专业见习LinuxLinuxWSL2ShellCBoa

---

槽点满满的“专业见习”三天课程期间的一些杂记。

三天里从在 Windows 上装 Linux 开始，写了几个 Shell 脚本，摸了一遍 Linux 系统调用，最后从源码编译并部署了一个 Boa 0.94.13 服务器，还研究了一下怎么接 C 语言 CGI。内容不算深，但把“环境搭建 → 脚本 → 系统调用 → 网络编程 → Web 服务器”这条链路完整走了一遍。

##

| 项目 | 版本 / 参数 |
| --- | --- |
| 宿主机 | Windows 11（x86_64） |
| Linux 环境 | WSL2 + Ubuntu 26.04.1 LTS（resolute） |
| 内核 | 6.18.33.2-microsoft-standard-WSL2 |
| 编译器 | GCC 15.2.0 |
| Shell | GNU Bash 5.3.9（`/bin/bash`） |
| Web 服务器 | Boa 0.94.13（源码编译） |
| 版本管理 | Git 仓库 `~/jianxi` |

##

1. [环境搭建：WSL2 + Ubuntu 26.04](/study/misc/jianxi/linux-env.html)
2. [Shell 编程：从语法到三个练习脚本](/study/misc/jianxi/shell-prog.html)
3. [Linux 系统调用与文件 I/O](/study/misc/jianxi/syscall.html)
4. [网络编程基础：从主机内通信到 TCP/IP](/study/misc/jianxi/network-basics.html)
5. [Boa 0.94.13 源码编译与部署](/study/misc/jianxi/boa.html)
6. [Boa CGI 接入原理与实现](/study/misc/jianxi/cgi.html)
7. [实训总结：踩过的坑与后续改进](/study/misc/jianxi/summary.html)

## 目录

- [环境搭建：WSL2 + Ubuntu 26.04](/study/misc/jianxi/linux-env.html)
- [Shell 编程：从语法到三个练习脚本](/study/misc/jianxi/shell-prog.html)
- [Linux 系统调用与文件 I/O](/study/misc/jianxi/syscall.html)
- [网络编程基础：从主机内通信到 TCP/IP](/study/misc/jianxi/network-basics.html)
- [Boa 0.94.13 源码编译与部署](/study/misc/jianxi/boa.html)
- [Boa CGI 接入原理与实现](/study/misc/jianxi/cgi.html)
- [实训总结：踩过的坑与后续改进](/study/misc/jianxi/summary.html)

最近更新: 2026/12/23 14:03

贡献者: kanaDE

[上一页

手写一个 Brainfuck 虚拟机](/study/misc/brainfuck-vm.html)
