---
title: AES 与 DES：分组密码原理与逆向识别
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/aes-des
published_at: '2026-05-13'
archived_at: '2027-01-02'
category: 12-cryptography
tags: []
summary: 从 CTF 逆向实战出发梳理 AES 与 DES 的结构差异、库调用识别、工作模式、Padding 与脚本复现要点
license: 版权归原作者所有
content_hash: sha256:355a1c78e6f99559556f978bf99c4c0da6900efb0cf3526f5a4380ba63dec6bb
---

> **原文标题**：AES 与 DES：分组密码原理与逆向识别
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/aes-des>
> **发布日期**：2026-05-13 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

>_📂 知识库目录树 (46)▸

>_KNOWLEDGE

展开/收起

[📚全部知识库索引46](/posts)

🚩CTF 安全笔记41

🌱入门历程9

[Python 入门与 C 对比小记](/posts/from-c-to-python-first-reverse-scripts "Python 学习：和 C 对比领悟到的一点小看法和这周的进度")[IDA 刷题入门与迷宫踩坑](/posts/ida-beginner-pitfalls-and-maze-extraction "这周刷了几道入门逆向题，顺便被 IDA 插件和迷宫折腾麻了")[安卓初见、Base64、TEA 与 RC4 动调](/posts/reverse-toolbox-upx-base64-rc4-android "这周开了不少新地图：安卓初见、UPX、Base64、TEA 倒灌和 RC4 动态调试")[去符号函数识别与数独逆向](/posts/stripped-binary-function-recognition "遇到一道去符号的题被震撼到了：靠代码骨架盲认常见函数，外加一道数独逆向")[手动 Patch、E8 偏移与 IDA 快捷键](/posts/ida-patching-e8-offset-and-shortcuts "被一道难度 1 的题按着摩擦了一整周：小端序、手动 Patch 机器码和我的 IDA 快捷键表")[ISCTF 复盘：PyInstaller 与 ESP 脱壳](/posts/isctf-pyinstaller-and-esp-unpacking "打完 ISCTF 坐牢一周的小复盘：PyInstaller 解包和 ESP 定律脱壳初体验")[输入缓冲区、大整数与 Z3 入门](/posts/z3-solver-and-input-buffer-notes "寒假第一周小记：getchar 输入缓冲区、大整数转十六进制和 Z3 求解器入门")[初识栈帧、SMC 与多线程逆向](/posts/week8-stack-frame-smc-and-cpp-reverse "开始刷攻防世界难度 2 了：初识栈帧、第一次 C++ 逆向、静态拆 SMC 和多线程消元")[8086 汇编起步与 secret-galaxy](/posts/week9-8086-asm-start-and-secret-galaxy "正式开始啃 8086 汇编基础，外加 secret-galaxy-300 和三道每日杂项")

🎯逆向体系13

[王爽《汇编语言》内存形状与主线](/posts/wangshuang-asm-memory-shape-and-core "先把内存的形状立起来：王爽《汇编语言》整书主线与底层速查笔记")[王爽汇编（一）：内存、段与栈](/posts/wangshuang-asm-part1-memory-segments-stack "王爽《汇编语言》笔记（一）：总线、分段内存形状、栈与多段程序")[王爽汇编（二）：寻址、调用与标志位](/posts/wangshuang-asm-part2-addressing-jmp-call-flags "王爽《汇编语言》笔记（二）：灵活寻址、转移原理、CALL/RET 与标志寄存器")[王爽汇编（三）：中断、端口与定址表](/posts/wangshuang-asm-part3-interrupts-ports-bios "王爽《汇编语言》笔记（三）：中断向量表、端口 CMOS、外中断与直接定址表")[学完汇编重看调试器与断点策略](/posts/relearning-debugger-after-assembly "学完了汇编，觉得得重新认识一下调试器：寄存器、常用指令与三类断点怎么选")[SMC、脱壳修 IAT 与反调试绕过](/posts/reverse-smc-unpack-iat-antidebug "逆向进阶整理（上）：SMC 自修改代码、脱壳修 IAT 与常规反调试绕过")[SEH、Shellcode 与 VM 骨架初探](/posts/reverse-seh-shellcode-and-vm-intro "逆向进阶整理（下）：SEH 异常隐藏控制流、Shellcode 与 VM 保护骨架")[VM 虚拟机保护逆向进阶](/posts/vm-protection-reverse-deep-dive "VM 虚拟机保护逆向进阶：手写极简栈 VM、Handler 混淆与追踪分析思路")[Android 正向开发与逆向视角](/posts/android-dev-to-reverse-notes "正向写了点 Android 之后回头看逆向：三层项目骨架与踩坑整理")[C++ 反汇编笔记（上）](/posts/cpp-assembly-data-types-and-memory "C++ 反汇编笔记（上）：数据类型、启动函数、流程控制与栈帧")[C++ 反汇编（中）：数组、结构体与 x64](/posts/cpp-assembly-scope-arrays-structs-x64 "C++ 反汇编笔记（中）：变量作用域、数组寻址、结构体对齐与 x64 调用约定")[C++ 反汇编（下）：对象与虚表](/posts/cpp-assembly-oop-this-vtable "C++ 反汇编笔记（下）：对象内存布局、this 指针、构造析构与虚表")

🛠️逆向实践1

[NW.js 整合包卡密验证分析](/posts/nwjs-key-vault-verification-analysis "一次真实的逆向排查：Princess Synergy 整合包卡密验证层的启动链溯源")

🔐密码学5

[密码算法逆向识别总纲](/posts/crypto-algorithm-recognition-guide "逆向里的密码算法识别总纲：先认轮廓，再抓魔改")[AES 与 DES：分组密码原理与逆向识别](/posts/aes-des "AES 与 DES：分组密码原理与逆向识别")[RC4 / ARC4 算法原理与逆向拆解](/posts/rc4 "RC4 / ARC4 算法原理与逆向拆解")[SM4 国密分组算法整理与逆向定位](/posts/sm4 "SM4 国密分组算法整理与逆向定位")[TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别](/posts/tea-family "TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别")

🌐Web 与杂项4

[日志指纹与 SSRF 流量分析实战](/posts/week8-forensics-logs-and-ssrf-pcap "寒假每日杂项与流量分析记：Apache 浏览器指纹、Brainfuck、图片修复和 SSRF 时间盲注")[Web 安全（上）：协议与信息收集](/posts/web-security-protocols-and-recon "Web 安全入门笔记（上）：HTTP/HTTPS 协议、基础靶场技巧与信息收集")[Web 安全（下）：SQL 注入与靶场复盘](/posts/web-security-sqli-and-xway-wp "Web 安全入门笔记（下）：SQL 注入核心原理、无回显思维与 XWAY 靶场复盘")[Wireshark 与 TCP/HTTP 抓包拆解](/posts/wireshark-tcp-http-packet-analysis "Wireshark 抓包实战拆解：从 DNS 解析到 TCP 握手、HTTP 响应与四次挥手")

🤖AI 安全1

[玩酒馆摸到的 AI 安全与协议逆向](/posts/llm-security-from-sillytavern "玩 AI 酒馆顺手摸到的安全边界：LLM 三大漏洞、生成参数与协议逆向")

🏆比赛与刷题 WP3

[4.15 特长班赛 CTF Writeup](/posts/wp-2026-04-special-class-ctf "4.15 校内特长班赛 WP 复盘：逆向回老家、双网关路由分流与 Misc 杂项")[初夏五道逆向实战 WP](/posts/wp-2026-06-five-reverse-challenges "初夏五道逆向实战 WP：ez_tea、de_Shell、brainfrick、v.AppImage 与 ezaim")[长城杯 2026 RE 题解](/posts/wp-2026-12-ccb-ciscn-prelim-reverse "2026 长城杯初赛 Reverse 题解：七道逆向与一扇差点推开的迷宫门")

✍️招新与命题官解4

[ZYPC×ADCTF 新生赛 RE & Mobile](/posts/wp-2026-freshman-reverse-mobile "ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解")[ZYPC×ADCTF 新生赛 Misc & 音频](/posts/wp-2026-freshman-misc-audio "ZYPC × ADCTF 2026 新生赛 Misc 与音频隐写官解与格式讲解")[ZYPC-SEC 2026 一面官解](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")[ZYPC-SEC 2026 二面官解](/posts/wp-2026-10-lab-second-interview "ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解")

📚附录与速查2

[逆向速查：机器码与 ASCII 表](/posts/appendix-reverse-cheatsheet-ascii-opcodes "逆向常用速查表：x86 机器码、文件魔数、脚本随手记与完整 ASCII 表")[汇编一页速查卡](/posts/appendix-8086-x86-assembly-quickref "8086 / x86 汇编一页速查卡：公式、寄存器、条件跳转与中断端口")

🛠️开发与折腾5

⚡建站与工程1

[从零重造「千里山中」：一次推倒重来的建站、逆向与骨骼精修实录](/posts/building-senrizan-blog "从零重造「千里山中」：一次推倒重来的建站、逆向与骨骼精修实录")

🎧AI 音频翻唱2

[让喜多郁代开口唱歌：MSST、RVC 与 GPT-SoVITS 音频工作流折腾记](/posts/msst-rvc-gpt-sovits-audio-pipeline "让喜多郁代开口唱歌：MSST、RVC 与 GPT-SoVITS 音频工作流折腾记")[把 56.5GB 翻唱工作室搬上云端：Colab GPU 踩坑、波形破案与跨代 PK Seed-VC 实录](/posts/colab-cloud-rvc-msst-seedvc-debugging "把 56.5GB 翻唱工作室搬上云端：Colab GPU 踩坑、波形破案与跨代 PK Seed-VC 实录")

✨AI Agent & Bot1

[养一只会看气氛的「强化版喜多郁代」：我的 QQ AI Bot 半年架构演进记](/posts/qq-ai-bot-kita-evolution "养一只会看气氛的「强化版喜多郁代」：我的 QQ AI Bot 半年架构演进记")

🔧系统与驱动排障1

[合盖醒来锁死 60Hz ？九日控制变量法精彩追凶，应用层 1Hz 绝杀内核驱动 !](/posts/windows-60hz-sleep-lock-debugging "合盖醒来锁死 60Hz ？九日控制变量法精彩追凶，应用层 1Hz 绝杀内核驱动 !")

>_📑 本篇目录 (38)▸

- [实战识别](#实战识别)
- [1. 总览对照](#1-总览对照)
- [2. 算法详解：分组密码共同框架](#2-算法详解分组密码共同框架)
- [3. DES 原理](#3-des-原理)
- [3.1 DES 参数](#31-des-参数)
- [3.2 Feistel 结构](#32-feistel-结构)
- [3.3 DES 轮函数 F](#33-des-轮函数-f)
- [3.4 DES 密钥调度](#34-des-密钥调度)
- [3.5 3DES](#35-3des)
- [4. AES 原理](#4-aes-原理)
- [4.1 AES 参数](#41-aes-参数)
- [4.2 AES 加密流程](#42-aes-加密流程)
- [4.3 SubBytes](#43-subbytes)
- [4.4 ShiftRows](#44-shiftrows)
- [4.5 MixColumns](#45-mixcolumns)
- [4.6 AddRoundKey](#46-addroundkey)
- [4.7 AES 密钥扩展](#47-aes-密钥扩展)
- [5. DES 与 AES 的结构关联](#5-des-与-aes-的结构关联)
- [5.1 Feistel vs SPN](#51-feistel-vs-spn)
- [5.2 AES 为什么替代 DES](#52-aes-为什么替代-des)
- [6. 工作模式](#6-工作模式)
- [6.1 ECB](#61-ecb)
- [6.2 CBC](#62-cbc)
- [6.3 CTR](#63-ctr)
- [6.4 GCM](#64-gcm)
- [7. Padding](#7-padding)
- [8. 代码实现：Python 调用](#8-代码实现python-调用)
- [8.1 AES-CBC](#81-aes-cbc)
- [8.2 DES-CBC](#82-des-cbc)
- [8.3 AES-GCM](#83-aes-gcm)
- [9. 代码实现：C 语言 OpenSSL EVP 调用](#9-代码实现c-语言-openssl-evp-调用)
- [10. 代码实现：AES/DES 离线工具脚本](#10-代码实现aesdes-离线工具脚本)
- [11. 魔改与做题时怎么想](#11-魔改与做题时怎么想)
- [11.1 ECB 识别](#111-ecb-识别)
- [11.2 CBC bit flipping](#112-cbc-bit-flipping)
- [11.3 Padding oracle](#113-padding-oracle)
- [11.4 CTR/GCM nonce 复用](#114-ctrgcm-nonce-复用)
- [11.5 key/iv 编码坑](#115-keyiv-编码坑)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🔐密码学](/posts?cat=ctf%2Fcrypto)

![AES 与 DES：分组密码原理与逆向识别](./images/01.webp)

CTF 安全笔记 / 密码学·2026-05-13·约 26 分钟阅读

从 CTF 逆向实战出发梳理 AES 与 DES 的结构差异、库调用识别、工作模式、Padding 与脚本复现要点

[#Crypto](/posts?tag=Crypto)[#Reverse](/posts?tag=Reverse)

AES 和 DES 都是分组密码，但它们不是母子关系，更像前后两个时代的标准，DES 是 1970s 的产物，AES 是 2000s 后真正大量使用的主力，把它们放在一起讲，是因为逆向里很多工作不是“手推 AES”，而是识别程序用了什么库、什么模式、key/iv 从哪来，然后把同样的流程搬到 Python 里复现

> DES 现在更像一个经典教材例子，有点像学汇编时绕不开 16 位实模式：不一定天天用，但很适合拿来理解结构，它是 Feistel 网络，64 bit 分组，16 轮，有效密钥 56 bit
>
> AES 则是现代标准里的主力，SPN 结构，128 bit 分组，密钥可以是 128/192/256 bit，把它们放在一起看，不是为了少写一篇，虽然也确实少写了一篇（），而是因为很多 CTF 坑都不在算法核心，而在“分组密码怎么被拿来用”这一层

## 实战识别

如果是普通 Windows/Linux 程序，先看导入表和字符串，看到 `AES_set_encrypt_key`、`EVP_aes_128_cbc`、`CryptEncrypt`、`BCryptEncrypt`、`javax.crypto.Cipher`、`AES/CBC/PKCS5Padding` 这类东西，比去找 S 盒快得多，很多题根本不是自己实现 AES，而是调用库；这时重点就是往上追 key、iv、mode、padding 从哪来

如果没有明显库调用，再考虑搜常量，AES 自实现里可能有 S 盒表，开头常见 `63 7c 77 7b f2 6b 6f c5 ...`；DES 自实现会有一堆 IP、E、P、S-box 表，数字表很多，看着像“密密麻麻的置换表”，新手不需要一眼认完所有表，能判断“这里大概率是 AES/DES 自实现”就够了，后面可以先动态调试看输入输出

实际做题时最重要的是复现链路，比如程序先 `md5(password)` 得到 16 字节 key，再从文件头取 16 字节 IV，最后 AES-CBC 解密资源，那脚本里也必须一模一样，少一步 hash、hex 解码方向错、IV 少截一字节，结果都会像“算法不对”，但其实只是参数没对齐

所以 AES/DES 逆向题的优先级一般是：先判断是不是库调用，再找模式字符串和 key/iv，再看 padding，最后才考虑算法内部，如果只是普通 CTF crackme，很多时候根本不需要手搓 AES 轮函数，能把参数追出来就已经赢一半了

## 1. 总览对照

| 特性 | DES (Data Encryption Standard) | AES (Advanced Encryption Standard) |
| --- | --- | --- |
| 网络结构 | Feistel 网络 | SPN (Substitution-Permutation Network) |
| 分组长度 | 64 bit (8 字节) | 128 bit (16 字节) |
| 密钥长度 | 64 bit 输入 (实际有效 **56 bit**) | 128 / 192 / 256 bit |
| 轮数 | 16 轮 | 10 / 12 / 14 轮 |
| 非线性来源 | 8 个 S 盒 (6 bit→4 bit6\text{ bit} \to 4\text{ bit}6 bit→4 bit) | 字节 S 盒 (8 bit→8 bit8\text{ bit} \to 8\text{ bit}8 bit→8 bit) |
| 扩散方式 | E 扩展、P 置换、多轮左右交换 | **ShiftRows** (行移位)、**MixColumns** (列混淆) |
| 解密方式 | 与加密相同，仅子密钥倒序使用 | 使用对应的**逆变换** |
| 安全状态 | 单 DES **已不安全** (易受暴力破解) | 正确使用时仍是**主流标准** |

它们的共同点其实很朴素：算法核心只管一个固定长度分组，DES 是 8 字节，AES 是 16 字节，真实消息一长，就必须靠工作模式把一块块串起来；ECB/CBC 这类模式还要处理 padding；只加密不认证时，密文被人改了也未必能发现，所以 CTF 里很少让你正面“打穿 AES”，更多是在模式、padding、nonce、IV、编码这些地方动手脚

## 2. 算法详解：分组密码共同框架

```
C = E(K, P)
P = D(K, C)
```

核心算法都只是处理一个 block，遇到很长的内容时，通常会走这样一条路：

```
明文 -> padding -> 切块 -> 工作模式 -> 密文
```

所以 DES-CBC 和 AES-CBC 的很多解密思路是相通的，bit flipping 也好，padding oracle 也好，本质都来自 CBC 的结构，不是来自 AES 或 DES 哪个 S 盒更玄学，区别主要是分组大小：DES 8 字节，AES 16 字节

## 3. DES 原理

### 3.1 DES 参数

| 项目 | 内容 |
| --- | --- |
| 分组长度 | 64 bit |
| 输入密钥 | 64 bit |
| 有效密钥 | 56 bit |
| 轮数 | 16 |
| 结构 | Feistel |

DES 总流程：

```
64 bit 明文
 -> IP 初始置换
 -> L0 || R0，各 32 bit
 -> 16 轮 Feistel
 -> R16 || L16
 -> FP / IP^-1
 -> 64 bit 密文
```

### 3.2 Feistel 结构

第 i 轮：

```
Li = R(i-1)
Ri = L(i-1) XOR F(R(i-1), Ki)
```

Feistel 的关键是：`F` 函数不需要可逆，整体仍然能解密，解密时只要把子密钥倒序使用：

```
K16, K15, ..., K1
```

### 3.3 DES 轮函数 F

```
R(32)
 -> E 扩展置换，32 -> 48
 -> XOR 子密钥 Ki，48 bit
 -> S 盒替代，8 * (6 -> 4)
 -> P 置换，32 bit
```

S 盒输入 6 bit：

```
b1 b2 b3 b4 b5 b6
row = b1b6
col = b2b3b4b5
```

S 盒是 DES 的主要非线性来源

### 3.4 DES 密钥调度

1. 输入 64 bit key
2. PC-1 去掉奇偶校验位，得到 56 bit
3. 拆成 `C0`、`D0`，各 28 bit
4. 每轮循环左移 1 或 2 位
5. PC-2 选出 48 bit 轮密钥

DES key 看似 8 字节，实际上每个字节里有 1 bit 是校验位，有效安全强度只有 56 bit，这也是 DES 今天不能再当正常安全算法用的根本原因之一

### 3.5 3DES

3DES / DES-EDE：

```
C = E_K3(D_K2(E_K1(P)))
```

3DES 的 key 常见两种长度：16 字节时一般是两密钥形式，实际按 `K1,K2,K1` 跑；24 字节时是三密钥形式，也就是 `K1,K2,K3`

3DES 比 DES 强，但 block 仍然只有 64 bit，新系统也不建议继续使用

## 4. AES 原理

### 4.1 AES 参数

| 项目 | AES-128 | AES-192 | AES-256 |
| --- | --- | --- | --- |
| 分组长度 | 128 bit | 128 bit | 128 bit |
| 密钥长度 | 128 bit | 192 bit | 256 bit |
| Nk | 4 | 6 | 8 |
| Nr | 10 | 12 | 14 |

AES 状态是 4x4 字节矩阵

### 4.2 AES 加密流程

AES-128：

```
明文 state
 -> AddRoundKey(K0)
 -> 9 轮:
      SubBytes
      ShiftRows
      MixColumns
      AddRoundKey
 -> 最后一轮:
      SubBytes
      ShiftRows
      AddRoundKey
 -> 密文
```

最后一轮没有 `MixColumns`

### 4.3 SubBytes

每个字节通过 AES S 盒替换，作用是引入非线性，逆变换是 `InvSubBytes`

### 4.4 ShiftRows

状态矩阵按行循环左移：

```
row0: 左移 0
row1: 左移 1
row2: 左移 2
row3: 左移 3
```

它把字节打散到不同列，为 MixColumns 扩散做准备

### 4.5 MixColumns

每一列会按固定矩阵混合，资料里经常说这是在 `GF(2^8)` 上做乘法，新手第一次看不用急着深究有限域，先把它理解成“把一列 4 个字节搅在一起”的扩散步骤就行：

```
[02 03 01 01]
[01 02 03 01]
[01 01 02 03]
[03 01 01 02]
```

作用是列内扩散

### 4.6 AddRoundKey

轮密钥和状态 XOR：

```
state = state XOR round_key
```

### 4.7 AES 密钥扩展

AES 不直接重复使用原始 key，而是生成轮密钥，以 AES-128 为例，原始 key 是 16 字节，也就是 4 个 word；扩展后会得到 44 个 word，刚好够 11 组轮密钥使用，扩展时主要围着 `RotWord`、`SubWord` 和 `Rcon` 转，前者负责字节循环，后者负责过 S 盒和引入轮常量

## 5. DES 与 AES 的结构关联

### 5.1 Feistel vs SPN

| 对照 | DES | AES |
| --- | --- | --- |
| 结构 | Feistel | SPN |
| 状态 | L/R 两半 | 4x4 字节矩阵 |
| 轮函数是否必须可逆 | 不需要 | 需要可逆变换 |
| 解密 | 子密钥倒序 | 逆变换 |
| 非线性 | S 盒 | S 盒 |
| 扩散 | E/P 置换和多轮交换 | ShiftRows/MixColumns |

二者虽然结构不同，但都绕不开 Shannon 说的混淆和扩散，混淆主要靠 S 盒，让 key 和 ciphertext 的关系别那么线性；扩散则靠置换、行移位、列混合、多轮迭代，让明文里一点变化慢慢扩到很多位置

### 5.2 AES 为什么替代 DES

DES 被 AES 替代，不是因为 Feistel 这个想法突然不行了，而是参数撑不住了：56 bit 密钥太短，64 bit 分组也太小，暴力破解成本随着硬件发展越来越低，AES 把分组拉到 128 bit，密钥也给到 128/192/256 bit，同时软件和硬件实现都比较舒服，所以成了后来的主流

## 6. 工作模式

### 6.1 ECB

```
C_i = E_K(P_i)
```

ECB 的问题一句话就够：相同明文块会产生相同密文块，结构藏不住，看到密文里重复块很多，就该怀疑 ECB，后面常见玩法就是块替换、cut-and-paste token，AES 里还经常考 byte-at-a-time

### 6.2 CBC

```
C_i = E_K(P_i XOR C_{i-1})
P_i = D_K(C_i) XOR C_{i-1}
```

CBC 第一块用 IV，后面的每一块都会和上一块密文发生关系，也正因为这个结构，改 IV 可以影响第一块明文，改 `C_{i-1}` 可以影响 `P_i`，padding oracle 也是从这里长出来的：服务端把 padding 对错泄露出来，攻击者就能一点点逼出明文

### 6.3 CTR

```
keystream_i = E_K(nonce || counter_i)
C_i = P_i XOR keystream_i
```

CTR 不需要 padding，但 nonce/counter 不能复用，复用后：

```
C1 XOR C2 = P1 XOR P2
```

### 6.4 GCM

GCM 常用于 AES：

```
GCM = CTR 加密 + GHASH 认证
```

GCM 可以先理解成“加密的同时还带校验”，正常用的时候，它不只保护明文不被看见，也能发现密文有没有被改过；但它对 nonce 复用非常敏感，同一个 key 下 nonce 撞了，问题会比普通 CTR 复用还大

## 7. Padding

ECB/CBC 要求明文长度是分组长度倍数

PKCS#7：

```
缺 n 字节就补 n 个值为 n 的字节
```

AES block size 是 16，DES block size 是 8，padding 这里不用背太多花样，先把 PKCS#7 认准，零填充、ISO/IEC 7816-4、NoPadding 也会遇到，但多数时候是解密后末尾不对劲，才回头检查具体是哪一种

| padding | 特点 |
| --- | --- |
| PKCS#7 | 最常见 |
| Zero padding | 补 `\x00` |
| ISO/IEC 7816-4 | 先补 `0x80` 再补 `0x00` |
| NoPadding | 输入必须已对齐 |

逆向里最稳的路线是先把“调用点”找出来，库调用题可以在 `EVP_DecryptUpdate`、`CryptDecrypt`、`BCryptDecrypt`、`Cipher.doFinal` 这类函数附近下断，观察传进去的 key、iv、密文和返回后的明文，自实现题可以在最终比较前下断，看程序拿什么东西和你的输入结果比较，这样做不丢人，逆向本来就是能动态拿就别硬熬静态

## 8. 代码实现：Python 调用

安装：

```bash
pip install pycryptodome
```

### 8.1 AES-CBC

```python
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

key = b"0123456789abcdef"
iv = b"1234567890abcdef"
pt = b"flag{aes_demo}"

ct = AES.new(key, AES.MODE_CBC, iv).encrypt(pad(pt, 16))
got = unpad(AES.new(key, AES.MODE_CBC, iv).decrypt(ct), 16)
assert got == pt
```

### 8.2 DES-CBC

```python
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

key = b"8bytekey"
iv = b"12345678"
pt = b"flag{des_demo}"

ct = DES.new(key, DES.MODE_CBC, iv).encrypt(pad(pt, 8))
got = unpad(DES.new(key, DES.MODE_CBC, iv).decrypt(ct), 8)
assert got == pt
```

### 8.3 AES-GCM

```python
from Crypto.Cipher import AES

key = b"0123456789abcdef"
nonce = b"123456789012"
aad = b"header"
pt = b"flag{gcm_demo}"

cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
cipher.update(aad)
ct, tag = cipher.encrypt_and_digest(pt)

dec = AES.new(key, AES.MODE_GCM, nonce=nonce)
dec.update(aad)
assert dec.decrypt_and_verify(ct, tag) == pt
```

GCM 解密必须验证 tag，只 `decrypt()` 不 `verify()` 等于丢掉认证

## 9. 代码实现：C 语言 OpenSSL EVP 调用

EVP 接口统一，AES/DES 只需要换 `EVP_aes_128_cbc()` 或 `EVP_des_cbc()`

```c
#include <openssl/evp.h>
#include <stdio.h>
#include <string.h>

int evp_crypt(const EVP_CIPHER *cipher, int enc,
              const unsigned char *key, const unsigned char *iv,
              const unsigned char *in, int in_len,
              unsigned char *out, int *out_len) {
    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    int len = 0, total = 0, ok = 0;
    if (!ctx) return 0;
    if (EVP_CipherInit_ex(ctx, cipher, NULL, key, iv, enc) != 1) goto cleanup;
    if (EVP_CipherUpdate(ctx, out, &len, in, in_len) != 1) goto cleanup;
    total += len;
    if (EVP_CipherFinal_ex(ctx, out + total, &len) != 1) goto cleanup;
    total += len;
    *out_len = total;
    ok = 1;
cleanup:
    EVP_CIPHER_CTX_free(ctx);
    return ok;
}

int main(void) {
    const unsigned char aes_key[16] = "0123456789abcdef";
    const unsigned char aes_iv[16] = "1234567890abcdef";
    const unsigned char des_key[8] = "8bytekey";
    const unsigned char des_iv[8] = "12345678";
    const unsigned char msg[] = "flag{evp_demo}";
    unsigned char ct[128], pt[128];
    int ct_len = 0, pt_len = 0;

    if (!evp_crypt(EVP_aes_128_cbc(), 1, aes_key, aes_iv, msg, (int)strlen((const char *)msg), ct, &ct_len)) return 1;
    if (!evp_crypt(EVP_aes_128_cbc(), 0, aes_key, aes_iv, ct, ct_len, pt, &pt_len)) return 1;
    pt[pt_len] = 0;
    printf("AES plain: %s\n", pt);

    if (!evp_crypt(EVP_des_cbc(), 1, des_key, des_iv, msg, (int)strlen((const char *)msg), ct, &ct_len)) return 1;
    if (!evp_crypt(EVP_des_cbc(), 0, des_key, des_iv, ct, ct_len, pt, &pt_len)) return 1;
    pt[pt_len] = 0;
    printf("DES plain: %s\n", pt);
    return 0;
}
```

编译：

```bash
gcc aes_des_evp_demo.c -o aes_des_evp_demo -lcrypto
```

OpenSSL 3.x 中 DES 可能受 legacy provider 影响，如果报 `unsupported`，先检查 provider 配置

## 10. 代码实现：AES/DES 离线工具脚本

保存为 `aes_des_tool.py`，依赖 `pycryptodome`，支持 AES、DES、3DES 的 ECB/CBC/CTR，以及 AES-GCM

```python
#!/usr/bin/env python3
import argparse
from Crypto.Cipher import AES, DES, DES3
from Crypto.Util.Padding import pad, unpad

def get_module(algo):
    if algo == "aes":
        return AES, 16
    if algo == "des":
        return DES, 8
    return DES3, 8

def make_cipher(algo, mode, key, iv, nonce):
    mod, _ = get_module(algo)
    if mode == "ecb":
        return mod.new(key, mod.MODE_ECB)
    if mode == "cbc":
        if iv is None:
            raise ValueError("CBC needs --iv")
        return mod.new(key, mod.MODE_CBC, iv)
    if mode == "ctr":
        if nonce is None:
            raise ValueError("CTR needs --nonce (must be shorter than block size, e.g. 8~12B for AES)")
        if len(nonce) >= mod.block_size:
            raise ValueError(f"CTR nonce length must be < {mod.block_size} bytes (got {len(nonce)})")
        return mod.new(key, mod.MODE_CTR, nonce=nonce)
    if mode == "gcm":
        if algo != "aes":
            raise ValueError("GCM only supports AES here")
        if nonce is None:
            raise ValueError("GCM needs --nonce")
        return AES.new(key, AES.MODE_GCM, nonce=nonce)
    raise ValueError("bad mode")

def main():
    ap = argparse.ArgumentParser(description="AES/DES/3DES common mode tool")
    ap.add_argument("data", help="hex data")
    ap.add_argument("-a", "--algo", choices=["aes", "des", "3des"], required=True)
    ap.add_argument("-m", "--mode", choices=["ecb", "cbc", "ctr", "gcm"], default="cbc")
    ap.add_argument("-k", "--key", required=True, help="hex key")
    ap.add_argument("--iv", help="hex IV for CBC")
    ap.add_argument("--nonce", help="hex nonce for CTR/GCM")
    ap.add_argument("--tag", help="hex tag for GCM decrypt")
    ap.add_argument("--aad", default="", help="hex AAD for GCM")
    ap.add_argument("-d", "--decrypt", action="store_true")
    ap.add_argument("--no-pad", action="store_true")
    args = ap.parse_args()

    key = bytes.fromhex(args.key)
    data = bytes.fromhex(args.data)
    iv = bytes.fromhex(args.iv) if args.iv else None
    nonce = bytes.fromhex(args.nonce) if args.nonce else None
    cipher = make_cipher(args.algo, args.mode, key, iv, nonce)
    _, bs = get_module(args.algo)

    if args.mode == "gcm" and args.aad:
        cipher.update(bytes.fromhex(args.aad))

    if args.decrypt:
        if args.mode == "gcm":
            if not args.tag:
                raise ValueError("GCM decrypt needs --tag")
            out = cipher.decrypt_and_verify(data, bytes.fromhex(args.tag))
        else:
            out = cipher.decrypt(data)
            if args.mode in ("ecb", "cbc") and not args.no_pad:
                out = unpad(out, bs)
    else:
        if args.mode in ("ecb", "cbc") and not args.no_pad:
            data = pad(data, bs)
        if args.mode == "gcm":
            out, tag = cipher.encrypt_and_digest(data)
            print("tag=" + tag.hex())
        else:
            out = cipher.encrypt(data)
    print(out.hex())

if __name__ == "__main__":
    main()
```

示例：

```bash
python aes_des_tool.py 666c61677b6165737d -a aes -k 30313233343536373839616263646566 --iv 31323334353637383930616263646566
python aes_des_tool.py <cipher_hex> -a aes -k <key_hex> --iv <iv_hex> -d
python aes_des_tool.py 666c61677b6465737d -a des -k 38627974656b6579 --iv 3132333435363738
python aes_des_tool.py <cipher_hex> -a des -k 38627974656b6579 --iv 3132333435363738 -d
```

## 11. 魔改与做题时怎么想

### 11.1 ECB 识别

AES 按 16 字节切块，DES 按 8 字节切块：

```python
blocks = [ct[i:i+16] for i in range(0, len(ct), 16)]
print(len(blocks), len(set(blocks)))
```

重复块多就怀疑 ECB，AES 题按 16 字节切，DES 题按 8 字节切，切错了就会误判

### 11.2 CBC bit flipping

```
P_i = D_K(C_i) XOR C_{i-1}
```

修改 `C_{i-1}` 可以定点翻转 `P_i`，如果目标字段在第一块，就不要去动密文块，直接改 IV，很多权限伪造题就是把 `admin=0` 一类字段翻成 `admin=1`

### 11.3 Padding oracle

padding oracle 这个词听起来吓人，其实先记住一句话就行：程序如果把“padding 对”和“padding 错”表现得不一样，攻击者就可能拿这个差异反推 CBC 明文，HTTP 状态码、错误信息、响应长度、响应时间、连接是否断开，都可能成为这种差异，新手阶段不一定要马上手搓完整攻击，但看到 CBC + padding 报错不同，要知道这是危险信号

### 11.4 CTR/GCM nonce 复用

CTR 复用 nonce：

```
C1 XOR C2 = P1 XOR P2
```

CTR 复用 nonce 会复用密钥流，两个密文一 XOR 就会露出两个明文的 XOR，GCM 底层也用了 CTR 思路，所以 nonce 复用同样很危险；至于更深入的 tag 伪造，先知道“会比 CTR 更严重”就够了，后面遇到专题题再展开

### 11.5 key/iv 编码坑

```python
key = b"00112233445566778899aabbccddeeff"              # 32 字节 ASCII，AES-256
key = bytes.fromhex("00112233445566778899aabbccddeeff") # 16 字节，AES-128
```

DES key 必须 8 字节，AES key 必须 16/24/32 字节，长度不对时，先查 MD5/SHA256/base64/hex

[← PREV · 同目录上一篇

密码算法逆向识别总纲](/posts/crypto-algorithm-recognition-guide)[同目录下一篇 · NEXT →

RC4 / ARC4 算法原理与逆向拆解](/posts/rc4)

## >_RELATED NOTES

[密码学05-13

TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别

#Crypto#Reverse](/posts/tea-family "TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别")[密码学05-13

SM4 国密分组算法整理与逆向定位

#Crypto#Reverse](/posts/sm4 "SM4 国密分组算法整理与逆向定位")[比赛与刷题 WP12-30

长城杯 2026 RE 题解

#Reverse#Crypto](/posts/wp-2026-12-ccb-ciscn-prelim-reverse "2026 长城杯初赛 Reverse 题解：七道逆向与一扇差点推开的迷宫门")

## >_COMMENTS
