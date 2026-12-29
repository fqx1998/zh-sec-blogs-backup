---
title: 近期有关linux的CVE
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/05/18/jin-qi-you-guan-linux-de-cve
published_at: '2026-05-18'
archived_at: '2026-12-29'
category: 04-vuln-research
tags: []
summary: web-清屿 本周原来的计划： 1.复现ACTF（仓库刚刚开放） 2.学习nod…
license: 版权归原作者所有
content_hash: sha256:2419d20a5a7db52a339117029049ede2f2fd21986db088d36216c4a2c112858d
---

> **原文标题**：近期有关linux的CVE
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/05/18/jin-qi-you-guan-linux-de-cve>
> **发布日期**：2026-05-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年5月18日2026年5月18日[漏洞研究](https://grrchmy.cn/category/%e6%bc%8f%e6%b4%9e%e7%a0%94%e7%a9%b6/)

# web-清屿

本周原来的计划：

1.复现ACTF（仓库刚刚开放）

2.学习nodejs和flask框架

3.了解一下最近有关提权的CVE

已经完成：

3.了解最近有关提权的CVE

未能完成的反思：

本周是双周，课程比较多，在打ISCC，下周要大学物理，概率论与数理统计，信息安全数学基础的期中考试，正在复习。占去了大部分时间。当然，这不能完全是不能完成的理由，下周是单周，课程相对少了几节课。

下周计划：

1.完成上周没有完成的任务（1.复现ACTF，2.学习nodejs和flask框架）两个必须完成。

2.还不知道有没有国际比赛，暂且确定为进行基础补足和复现比赛或者参加国际比赛，然后复现。

​ 基础补足就是对应漏洞做相应的题目，提示对于漏洞的敏感度。

个人对于现在比赛的输出少的原因：

1.Actf 的web题目利用连很长，人工审计很费时间，而且我不一定能找到漏洞点，所以目前基础有待加强，特别是代码审计能力，但是这个能力需要积累，需要时间的积累，所以接下来需要静下心来去锻炼这个能力。

# 近期有关linux的CVE

## 前言

有目的地去了解一些高危CVE能够在红队过程起到极大的作用，渗透提权等。

# CVE-2026-46333 ssh-keysign-pwn

Github: https://github.com/0xdeadbeefnetwork/ssh-keysign-pwn

ssh-keysign-pwn以其CVSS 3.1评分9.8分（Critical）的最高危险等级、长达6年的潜伏周期、普通用户即可利用的低门槛，以及直接窃取系统核心敏感数据的致命危害，成为了这一系列漏洞中最危险的一个。

### 产生原因

该漏洞源于`Linux内核`ptrace访问控制逻辑中的`__ptrace_may_access()`函数缺陷。这套机制本应限制进程间的相互检视与交互，但内核”dumpability”检查存在的逻辑缺陷会引发危险的竞态条件。

当特权进程（如`ssh-keysign`或`chage`）关闭时，会存在短暂的时间窗口——其内存上下文已被清除`（mm = NULL）`但文件描述符仍未关闭。攻击者可在此期间利用`pidfd_getfd()`窃取文件描述符，从而绕过权限检查获取敏感文件访问权

**Linux 内核在判断一个进程能不能通过 ptrace/pidfd 访问另一个进程时，对“目标进程正在退出”的特殊状态处理不严，导致权限检查被绕过。**

具体是：

目标进程退出时，内核会先释放内存描述符 `mm`，后关闭文件描述符。也就是说，中间会出现一个短暂窗口：

```
task->mm == NULL
但目标进程打开的 fd 还没关闭
```

而漏洞点在 `__ptrace_may_access()`：当它看到目标进程 `task->mm == NULL` 时，可能跳过本该做的 **dumpable 权限检查**。于是低权限本地用户可以借助 `pidfd_getfd()`，在这个退出窗口里复制目标进程已经打开的敏感文件句柄。腾讯云通告也把原因描述为 `task->mm == NULL` 时跳过 dumpable 检查，加上 `do_exit()` 中 `exit_mm()` 早于 `exit_files()`，从而留下可竞争利用窗口。

### 如何利用

```bash
git colne https://github.com/0xdeadbeefnetwork/ssh-keysign-pwn.git
```

```bash
make
./sshkeysign_pwn          # host keys
./chage_pwn root          # /etc/shadow content
```

![image-20260517141426618](./images/02.webp)

成功拿到ssh_key，在渗透可以当中可以作本地越权读取敏感 root-only 文件的方法。这边kali用户不是root，但是拿到了敏感文件。所以可以用于地权限用户读取高权限用户的文件，但是有条件：这个CVE偷的是“别的高权限进程已经打开的文件描述符”，不是“按写的路径去替你打开任意文件”

更详细地说：它不是“任意路径文件读取”，而是**在目标进程退出时，窃取它已经打开的敏感文件 fd**。公开 PoC 的 `README` 直接把原理写成：`__ptrace_may_access()` 在 `task->mm == NULL` 时跳过了 dumpable 检查；而 `do_exit()` 里 `exit_mm()` 先于 `exit_files()`，于是出现“没有 mm，但 fd 还活着”的短窗口，`pidfd_getfd()` 就可能在这个窗口里成功。README 还明确说，这种成功依赖“调用者 uid 与目标 uid 匹配”。当高权限进程已经打开了敏感文件时，如何在它退出的短窗口里窃取那个已打开 fd。

## Copy Fail (CVE-2026-31431)

[Copy Fail: 732 Bytes to Root on Every Major Linux Distribution. – Xint](https://xint.io/blog/copy-fail-linux-distributions)

[CVE-2026-31431 (Copy Fail) 漏洞,绝对史诗级，用起来不要太爽（含复现过程） – FreeBuf网络安全行业门户](https://www.freebuf.com/articles/vuls/479383.html)

该漏洞允许本地普通用户向任意可读文件的 page cache（页缓存） 中写入4个受控字节，从而篡改 setuid 程序（如 /usr/bin/su）获得 root 权限。其利用过程无需竞争条件，一个仅 732 字节的 Python 脚本就能在所有受影响系统上稳定提权

自 2017 年以来几乎所有主流 Linux 发行版的高危本地提权漏洞。

### 产生原因

AF_ALG 把内核 crypto 子系统以 socket 形式暴露给用户态；`splice()` 又可以把文件页缓存“按引用”送进 pipe，再送进 AF_ALG，而不是拷贝出一份新数据。Xint 的说明里说得很直白：当用户把文件 splice 到 AF_ALG socket 时，输入 scatterlist 里会直接引用那个文件的 page-cache pages。
`algif_aead` 在 AEAD 解密路径里把同一条 scatterlist 同时当输入和输出；而 `authencesn` 这个 AEAD 包装器会把调用者的目标缓冲区当临时 scratch 空间来改写，其中有一步会在 `assoclen + cryptlen` 这个位置写 4 个字节。正常 AEAD 语义里，输出只该覆盖 `AAD || plaintext` 那一段；但这里的第三次写越过了边界。由于 in-place 设计把“输出尾部”接到了仍然指向原文件页缓存的 tag pages 上，这 4 字节最终会落到目标文件的 page cache 里。Xint 文中把这一点总结得很清楚：**page cache pages 被放进了一个可写 scatterlist，而 `authencesn` 恰好会向边界外写 4 字节**

简言说：该漏洞允许本地普通用户向任意可读文件的 page cache（页缓存） 中写入4个受控字节，从而篡改 setuid 程序（如 /usr/bin/su）获得 root 权限。其利用过程无需竞争条件，一个仅 732 字节的 Python 脚本就能在所有受影响系统上稳定提权

### 漏洞利用

Proc链接：https://github.com/theori-io/copy-fail-CVE-2026-31431

![image-20260517164058266](./images/03.webp)

强强，root给你了。这个渗透可以用，一旦拿到地权限用户就爽了。

## Dirty Frag (CVE-2026-43284 CVE-2026-43500)

鸡汤来喽：https://github.com/V4bel/dirtyfrag

该漏洞和Copy Fail关系很近

*[图片缺失: demo]*

### 产生原因

https://nvd.nist.gov/vuln/detail/CVE-2026-43284

[RHSB-2026-003 Networking subsystem Privilege Escalation – Linux Kernel (CVE-2026-43284, CVE-2026-43500, CVE-2026-46300) – Dirty Frag | Red Hat Customer Portal](https://access.redhat.com/security/vulnerabilities/RHSB-2026-003)

[CVE-2026-43500 | Ubuntu](https://ubuntu.com/security/CVE-2026-43500)

**CVE-2026-43284 的成因（xfrm / ESP / IPsec 路径）**
这一处问题出在 **ESP-in-UDP** 处理链。NVD 的描述是：`MSG_SPLICE_PAGES` 能把来自 pipe 的页直接挂到 `skb` 上；TCP 会把这种 skb 标成 `SKBFL_SHARED_FRAG`，这样后续若要修改包内容，就会先做私有拷贝。但 **IPv4/IPv6 的 UDP datagram append 路径在把 splice 页拼进 UDP skb 时没有设置这个标志**。结果就是：一个实际引用了共享 pipe 页的 UDP/ESP 数据包，看起来却像“普通、未克隆、可原地修改”的 skb，ESP 输入路径于是走了 no-COW fast path，直接在并非 skb 私有拥有的数据上原地解密。官方修复思路也正对应这个根因：给这类 UDP splice frags 补上 `SKBFL_SHARED_FRAG`，并在 ESP 输入侧看到该标志时退回到 `skb_cow_data()`，不再对外部支撑的分页片段做原地解密。

**CVE-2026-43500 的成因（RxRPC 路径）**
这一处问题和上面属于同一漏洞家族，但落在 **RxRPC**。Ubuntu 的 CVE 页面写得很清楚：`rxrpc_input_call_event()` 和 `rxrpc_verify_response()` 在进入 security ops 之前，**只在 `skb_cloned()` 为真时** 才把 skb 复制成线性缓冲。问题在于，**skb 即便没有被 clone，也仍然可能携带“外部拥有”的分页片段**，例如经由 `splice()` 进入 UDP socket 后带有 `SKBFL_SHARED_FRAG`，或者带有 `frag_list`。这种情况下，代码仍然会掉进 **in-place decryption path**，并通过 `skb_to_sgvec()` 把这些 frag 页直接绑定进 AEAD/skcipher 的 scatter-gather 列表里。官方修复就是把判断条件扩展为：只要有 `skb_has_frag_list()` 或 `skb_has_shared_frag()`，也必须先 unshare，而不是只看 `skb_cloned()`。

被合称为 Dirty Frag是因为它们的“错误模式”非常一致：**都不是传统越界/竞态先行，而是“共享分页片段的所有权语义被误判”**。内核本来想保留零拷贝/快速路径，但前提应当是这些 frags 由内核私有掌控；一旦这些 frags 实际来自 pipe、frag_list 或其他外部共享来源，仍按“可原地写”处理，就会把“优化”变成“写到不该写的共享页上”。Ubuntu 和 Red Hat 都把这组问题定性为本地提权风险，Ubuntu 还说明两者是**独立漏洞**：只屏蔽 `esp4/esp6` 或只屏蔽 `rxrpc`，都不能覆盖另一半风险。

### 如何利用

https://github.com/V4bel/dirtyfrag

改仓库提供了利用脚本。

## Fragnesia (CVE-2026-46300)

### 产生原因

Fragnesia 是一个通用的 Linux 端口本地特权提升漏洞，由 [V12](https://v12.sh/) 由 [William Bowling](https://x.com/wcbowling?lang=en) 与 [V12 团队](https://x.com/v12sec) 发现。Fragnesia 是 [Dirty Frag](https://github.com/V4bel/dirtyfrag) 漏洞类别的成员。这是 **独立的 bug**，在 ESP/XFRM 中，与 dirtyfrag 的漏洞相关，已收到 [自己的补丁](https://lists.openwall.net/netdev/2026/05/13/79) 。然而，它位于同一表面，且缓解措施与 dirtyfrag 相同。它利用 Linux XFRM ESP-in-TCP 子系统中的逻辑错误，实现对只读文件内核页面缓存的任意字节写入，而无需任何竞争条件。该技术扩展了页面缓存写入错误类，包括 Dirty Pipe：当 TCP 网络套接字在文件中已插入数据后切换到 `espintcp` ULP 模式时，内核会将队列中的文件页面处理为 ESP 加密密文。在第 2 个计数器块位置的 AES-GCM 加密流字节 0 直接与缓存的文件页面进行 XOR 操作。通过选择 IV 非常，可以生成所需加密流字节，文件中的任何目标字节都可以设置为任何值 – 每次触发调用一个字节。

该漏洞构建了一个 256 个条目查找表，将每个可能的键盘流字节映射到其对应的非线性代数，然后迭代 payload，为每个需要更改的字节调用 splice/ULP 比赛。它在页面缓存中的 /usr/bin/su 的前 192 个字节上写入一个小的、位置独立的 ELF 标头（setresuid/setresgid/execve `/bin/sh`），然后调用 execve（“/usr/bin/su”）以获取一个根 shell。页面缓存的修改不会写入磁盘；磁盘上的二进制文件是未修改的。

### 如何利用

公开利用仓库：

https://github.com/HORKimhab/CVE-2026-46300/tree/main/pocs/fragnesia

该漏洞可以提权。

2026 Linux 重置密码教程大全

- Dirty Cow (CVE-2016-5195)
- Dirty Pipe (CVE-2022-0847)
- io_uring UAF (CVE-2022-2602)
- Copy Fail (CVE-2026-31431)
- io_uring ZCRX freelist (CVE-2026-43121)
- Dirty Frag (CVE-2026-43284 CVE-2026-43500)
- Fragnesia (CVE-2026-46300)

对于

Fragnesia (CVE-2026-46300)

io_uring ZCRX freelist (CVE-2026-43121)

我这边还没找到相应的运用脚本。

对于在渗透过程中，当了解到网站应用的版本，想知道有没有可以利用的漏洞可以考虑：

[GTFOBins](https://gtfobins.org/)

该网站能搜索到公开的利用

还有：`searchsploit`

当你得知网站应用及其版本，可以这样搜索公开利用：

```bash
searchsploit roundcube 1.2.2
```

参考：

https://cloud.tencent.com/announce/detail/2291

https://www.openwall.com/lists/oss-security/2026/05/15/2

https://github.com/0xdeadbeefnetwork/ssh-keysign-pwn

[近期有关linux的CVE](https://grrchmy.cn/2026/05/18/jin-qi-you-guan-linux-de-cve/)
<https://grrchmy.cn/2026/05/18/jin-qi-you-guan-linux-de-cve/>

作者
:   清屿

发布于
:   2026年5月18日

更新于
:   2026年5月18日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#Linux](https://grrchmy.cn/tag/linux/)
