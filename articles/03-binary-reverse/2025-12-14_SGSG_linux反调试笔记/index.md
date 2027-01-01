---
title: linux反调试笔记
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/re-hints/linux%E5%8F%8D%E8%B0%83%E8%AF%95
published_at: '2025-12-14'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- Reverse
summary: 查漏补缺
license: 版权归原作者所有
content_hash: sha256:4864ce79e035b7602f2c20be4aad05d971ca116ec76873968957e0ad8252288e
---

> **原文标题**：linux反调试笔记
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/re-hints/linux%E5%8F%8D%E8%B0%83%E8%AF%95>
> **发布日期**：2025-12-14 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-12-14Updated 2025-12-14[Reverse](/categories/Reverse/) / [basic](/categories/Reverse/basic/)4 minutes read (About 536 words)

查漏补缺

#### SIGTRAP SIGSTOP

传统调试的原理就是在cpu运行到断点所在的指令时触发`SIGTRAP`，然后由调试器接管进程，可以利用`signal.h`中的`signal`函数自己注册对`SIGTRAP`的回调，不过现在的调试器都能自己选择是否接管信号了
对于`SIGSTOP`同理，刚附加上去时可能会`SIGSTOP`

#### ppid

可以利用`getppid`函数获取父进程的`pid`,通常父进程一定是`sh`或者`init`之类的，再读取`proc/pid/cmdline`下的启动参数，匹配进程名

#### sid

> ##### sid和gid
>
> `gid`是进程组组长的`pid`，也就是执行一组相关进程（比如管道调用）时第一个命令的进程`pid`
> `sid`是当前`session`的第一个进程的`pid`，多数情况下就是`bash`或`shell`的`pid`

正常情况下程序的父进程当然是`shell` (安卓是`zygote`)，也就是说`getsid(getpid())`不等于`getppid`时可以认为程序被调试了

#### getenv

`bash`中有一个环境变量`_`(`$_`)，保存的是上一个命令的最后一条参数
通过`getenv`获取到上一个命令不是程序自己的最后一个参数，那可能说明有调试器

#### ptrace

`ptrace`的`PTRACE_TRACEME`表示指示本进程正在被调试，如果本程序已经被调试，则会返回错误，如果没被调试，后续调试器想加也加不上去

#### sysctl

`sysctl`会返回当前进程的一系列信息，有点类似win中的`PEB`头，这里面有一个标志位`P_TRACED`，检查其是否为1判断是否被调试了

#### proc/self/status

这个文件中记录了当前进程的一些情况，里面一个信息就是`TracerPid`，可以根据这个进行判断

#### 扫端口

通过扫`proc/net/tcp`或者`netstat -apn`，去看一些常见的远程调试端口

#### /proc/self/stat

被调试时这个文件的内容中会多一个`t`符号

#### /proc/self/wchan

被调试时这个文件的内容为`ptrace_stop`

linux反调试笔记

<https://sgsgsama.github.io/ctf/re-hints/linux反调试/>

###### Author

SGSG

###### Posted on

2025-12-14

###### Updated on

2025-12-14

###### Licensed under

#[Reverse](/tags/Reverse/)
