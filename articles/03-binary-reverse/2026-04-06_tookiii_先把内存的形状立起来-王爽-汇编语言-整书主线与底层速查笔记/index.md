---
title: 先把内存的形状立起来：王爽《汇编语言》整书主线与底层速查笔记
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/wangshuang-asm-memory-shape-and-core
published_at: '2026-04-06'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 把王爽《汇编语言（第4版）》整本书啃完之后按自己的思路重新压成一份总览笔记：先画清程序内存的整体形状与字节/栈的联系，再沿「分段 → 寻址 → 栈 → 转移 → 子程序 → 标志位 → 中断 → I/O」主线把全书核心压成一张随时能翻的底层地图
license: 版权归原作者所有
content_hash: sha256:58a8e8300e4efeb7a9cf2b1bc7f02e4594e50dcfded450795e618c6c8da2cad3
---

> **原文标题**：先把内存的形状立起来：王爽《汇编语言》整书主线与底层速查笔记
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/wangshuang-asm-memory-shape-and-core>
> **发布日期**：2026-04-06 ｜ **归档日期**：2027-01-02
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

>_📑 本篇目录 (12)▸

- [先把整张地图摆出来：程序内存的形状 + 全书一条主线](#先把整张地图摆出来程序内存的形状--全书一条主线)
- [一、字节排布、小端序与栈的直接联系](#一字节排布小端序与栈的直接联系)
- [1. 小端序（Little-Endian）：低字节落低地址](#1-小端序little-endian低字节落低地址)
- [2. 把字节排布和栈连起来看 push / pop](#2-把字节排布和栈连起来看-push--pop)
- [二、寄存器分工与数据处理的两个基本问题](#二寄存器分工与数据处理的两个基本问题)
- [1. 8086 核心寄存器速查](#1-8086-核心寄存器速查)
- [2. 数据处理的两个基本问题（第 8 章核心）](#2-数据处理的两个基本问题第-8-章核心)
- [三、控制流、子程序与标志寄存器（逆向读逻辑的核心）](#三控制流子程序与标志寄存器逆向读逻辑的核心)
- [1. 转移与子程序：jmp、loop、call、ret](#1-转移与子程序jmploopcallret)
- [2. 标志寄存器 FLAGS：分清有符号还是无符号！](#2-标志寄存器-flags分清有符号还是无符号)
- [四、系统层全景：中断、端口、直接定址表与 0:7C00](#四系统层全景中断端口直接定址表与-07c00)
- [必背公式与看汇编时的“十秒三问”](#必背公式与看汇编时的十秒三问)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)

CTF 安全笔记 / 逆向体系·2026-04-06·约 12 分钟阅读

把王爽《汇编语言（第4版）》整本书啃完之后按自己的思路重新压成一份总览笔记：先画清程序内存的整体形状与字节/栈的联系，再沿「分段 → 寻址 → 栈 → 转移 → 子程序 → 标志位 → 中断 → I/O」主线把全书核心压成一张随时能翻的底层地图

[#Reverse](/posts?tag=Reverse)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)

断断续续把王爽《汇编语言（第 4 版）》从头到尾啃了一遍，最大的感受是：**学汇编最怕一头扎进几百条指令里死记硬背**——如果不先把整个程序在内存里的形状、字节怎么排布、栈怎么生长这些总概念摆在最前面，学到后面全是散沙，刷逆向题还是发懵

趁着二刷复盘，我把整本书按自己的理解压成了一份总览主线和速查，目标是建立**机器级视角**，而不是背指令大全

---

## 先把整张地图摆出来：程序内存的形状 + 全书一条主线

在看任何一条具体汇编指令之前，先把一个程序装进内存之后的整体形状刻在脑子里：

*(注：下面这张 32 位进程地址空间图用来建立现代系统的直觉模型；8086 实模式本身只有 20 位地址线、1 MB 物理分段内存)*

```
==== 高地址 (0xFFFFFFFF) ====

【内核空间】（系统占用的神圣区域，平时碰不到）

【栈区 Stack】（从这里开始，向低地址方向生长 👇）

......（巨大的未分配空地）......

【堆区 Heap】（用 malloc 或 new 申请的动态内存，向高地址生长 👆）

【数据段】（存放全局变量、静态变量）

【代码段】（存放编译好的程序机器码，通常只读）

==== 低地址 (0x00000000) ====
```

再把王爽全书 17 章加上课程设计压成**唯一一条主线**：

> **`分段 → 寻址 → 栈 → 转移 → 子程序 → 标志位 → 中断 → I/O`**

或者更直白一点，整本书讲的其实就是下面这 **8 句话**：

1. CPU 永远从 `CS:IP` 指向的位置取指令执行
2. 8086 访问内存时，用 `物理地址 = 段地址 × 16 + 偏移地址`（即 `(段地址 << 4) + 偏移地址`）把 16 位拼成 20 位（实模式下若 `FFFF0h + FFFFh` 超过 20 位 `FFFFFh` 会回绕到低端，直到 286+ 引入 A20 Gate 才放开）
3. 数据要么在寄存器里、要么在内存里、要么就是立即数，指令最核心的事就是“怎么找到它、它有多长”
4. 栈不是独立硬件，只是 CPU 借助 `SS:SP` 对一段内存的特殊玩法，`push / pop / call / ret / int / iret` 全都绑在栈上
5. 改变程序控制流的本质就是改 `IP`，跨段就是改 `CS:IP`
6. 条件跳转看的从来不是高级语言里的“谁大谁小”，而是标志寄存器 `FLAGS` 里那几个比特位
7. **指令和数据在机器底层没有天然边界**，全是比特流，谁被当代码执行纯粹看 `CS:IP` 有没有指过去（这也直接解释了代码段藏数据、SMC 自修改代码和 Shellcode）
8. 把 BIOS、DOS、中断向量表、端口、CMOS、键盘缓冲区连起来，才是程序跑在真实机器上的完整图景

---

## 一、字节排布、小端序与栈的直接联系

刚学第 3 章的时候，我特意把“内存中字节怎么排”和“栈怎么入栈出栈”放在一起对照着看，很多以前看调试器窗口迷糊的地方一下就通了

### 1. 小端序（Little-Endian）：低字节落低地址

8086 内存按字节（8 bit）编址，一个字（16 bit）占两个连续地址，遵循**小端存储：低位字节在低地址，高位字节在高地址**

比如把 `1234h` 存进 `0000h` 和 `0001h`：

```
地址低 ──▶ 0000h : 34h  (低位字节)
地址高 ──▶ 0001h : 12h  (高位字节)
```

这条规则往后看内存 Dump、调试器十六进制窗、逆向结构体时天天都要用

### 2. 把字节排布和栈连起来看 `push` / `pop`

8086 的栈靠 `SS:SP` 指向栈顶、**向低地址生长**，且基本以字（2 字节）为单位操作：

- **`push ax`**：先让 `SP = SP - 2` 往下腾出 2 字节格子，再把 `AX` 按小端序写进去（`AL` 落在新的 `SP`，`AH` 落在 `SP + 1`）
- **`pop dx`**：先把当前 `SS:SP` 处的 2 字节按小端序读进 `DX`，再让 `SP = SP + 2` 往上收回来

举个最小例子：假如原来 `SP = 0010h`，`AX = 1234h`，执行 `push ax` 后：

```
000Eh : 34h  ◀── 新的 SP = 000Eh（低字节落低地址）
000Fh : 12h  （高字节落高地址）
0010h : 原先栈顶
```

顺便记住三条高频易错点：

- 访问普通内存前别忘了先装 `DS`
- 8086 不会自动替你检查栈是否越界，栈段和栈顶合法性全靠程序员自己兜底
- 见到 `[xxx]` 先问默认段是谁；见到 `push/pop/call/ret` 先问 `SP` 往哪边挪了几字节；见到字数据先问高低字节落在哪两个地址

---

## 二、寄存器分工与数据处理的两个基本问题

### 1. 8086 核心寄存器速查

| 类别 | 寄存器 | 常见分工与实战关注点 |
| --- | --- | --- |
| **通用寄存器** | `AX` / `BX` / `CX` / `DX` | `AX` 累加器与乘除默认；`BX` 基址寻址；`CX` 供 `loop`/`rep` 计数；`DX` 乘除高位与端口 I/O 端口号（>255 时；数据本身在 `AL`/`AX`）（均可拆 `H/L` 高低 8 位） |
| **指针与变址** | `SP` / `BP` / `SI` / `DI` | `SP` 栈顶指针；**`BP` 基址指针（默认段寄存器是 `SS`！）**；`SI/DI` 源/目的变址（串操作高频） |
| **段寄存器** | `CS` / `DS` / `SS` / `ES` | 代码段 / 数据段 / 栈段 / 附加段（普通 `mov` 不能直接改 `CS`） |
| **指令指针** | `IP` | 永远指向下一条待执行指令的偏移地址 |

### 2. 数据处理的两个基本问题（第 8 章核心）

机器指令干活前必须先回答两个问题：**① 数据在哪里？ ② 数据有多长？**

- **数据在哪（寻址与默认段硬规则）**：
  - 常见合法组合：`[idata]`、`[bx]`、`[si]`、`[di]`、`[bp]`、`[bx+idata]`、`[bp+idata]`、`[bx+si+idata]` 等（注意在 MASM 语法里不加段前缀的 `[idata]` 会被当成立即数而非内存引用）
  - **死记默认段**：只要括号里用了 **`BP`**，默认段寄存器就是 **`SS`**；其余 `BX / SI / DI` 默认段全走 **`DS`**
  - 需要强行换段就用**段超越前缀**（如 `mov ax, es:[di]`），逆向里这是判断数据来源的重要线索
- **数据多长（宽度匹配）**：
  - 有寄存器参与时宽度由寄存器决定（如 `al` 是 1 字节、`ax` 是 2 字节）；没有寄存器暗示时必须显式写 `byte ptr` 或 `word ptr`（如 `mov byte ptr [bx], 12h`）
- **固定寄存器约定的乘除法（极易写错）**：
  - `div r/m8`：被除数默认在 `AX`，商进 `AL`，余数进 `AH`
  - `div r/m16`：被除数默认拼成 32 位 `DX:AX`，商进 `AX`，余数进 `DX`
  - `mul r/m8`：`AL * r/m8 -> AX`；`mul r/m16`：`AX * r/m16 -> DX:AX`

---

## 三、控制流、子程序与标志寄存器（逆向读逻辑的核心）

### 1. 转移与子程序：`jmp`、`loop`、`call`、`ret`

- **`loop label`**：等价于 `CX = CX - 1`，只要 `CX != 0` 就跳回 `label`
- **`jmp`**：分 `jmp short`（8 位相对短跳）、`jmp near`（段内跳）、`jmp far`（同时改 `CS:IP` 的段间跳）
- **`call` 和 `ret` 本质上是建在栈上的控制流**：
  - `call near` 把下一条指令的 `IP` 压栈后跳转；`ret` 从栈顶弹回 `IP`
  - `call far` 把 `CS` 和 `IP` 都压栈；`retf` 依次弹回 `IP` 和 `CS`
  - 进入子程序后的经典现场保护与栈帧骨架（逆向里认函数边界全靠它）：

    ```asm
    push bp
    mov  bp, sp
    sub  sp, N      ; 辟出局部变量空间
    ...             ; call near 场景下参数常通过 [bp+4]、[bp+6] 访问（call far 会多压 CS，首参顺移到 [bp+6]）
    mov  sp, bp
    pop  bp
    ret
    ```
  - *(逆向小意识：看到 `call` 别只当成普通函数调用，有时候它还会被用来取当前 `IP` 位置、当跳板或者间接调用表；看到子程序开头成排 `push`，优先分清是在保护现场还是在传参)*

### 2. 标志寄存器 `FLAGS`：分清有符号还是无符号！

- `cmp a, b` 本质就是算 `a - b`，**不保存结果，只改标志位**
- `test a, b` 本质是按位与 `a & b`，**不保存结果，只改标志位**（最常见 `test ax, ax` 判零）
- 五个高频标志位：
  - **`ZF`**：结果是否为 `0`
  - **`CF`**：**无符号**运算的进位 / 借位
  - **`SF`**：结果最高位（符号位）
  - **`OF`**：**有符号**运算是否溢出
  - **`DF`**：串操作方向标志（`cld` 清零正向递增，`std` 置 1 反向递减，配合 `rep movsb` / `cmpsb` / `scasb` 使用）

看条件跳转时最容易踩的坑，就是把 `CF` 当成通用小于标志——**必须把无符号和有符号拆成两套记**：

| 比较语义 | 无符号跳转（看 `CF` / `ZF`） | 有符号跳转（看 `SF` / `OF` / `ZF`） |
| --- | --- | --- |
| 相等 / 为零 | `je` / `jz`（`ZF=1`） | `je` / `jz`（`ZF=1`） |
| 不等 / 非零 | `jne` / `jnz`（`ZF=0`） | `jne` / `jnz`（`ZF=0`） |
| 大于 | **`ja`**（`CF=0 && ZF=0`） | **`jg`**（`ZF=0 && SF=OF`） |
| 小于 | **`jb`**（`CF=1`） | **`jl`**（`SF != OF`） |
| 大于等于 / 小于等于 | `jae`（`CF=0`） / `jbe`（`CF=1 || ZF=1`） | `jge`（`SF=OF`） / `jle`（`ZF=1 || SF!=OF`） |

*(顺便一提：逆向里如果发现程序校验长度时错用了有符号的 `jl` 而不是无符号的 `jb`，传入负数补码就可能直接绕过长度上限检查！)*

---

## 四、系统层全景：中断、端口、直接定址表与 `0:7C00`

后半本书从 CPU 内部走向外设和系统服务，把这四块串起来看才像一台真正跑起来的机器：

1. **中断向量表（IVT）与 `int` / `iret`**：
   - 位于物理内存最底端 `00000h ~ 003FFh`，共 256 项，每项占 **4 字节**（2 字节 `IP` + 2 字节 `CS`），第 `n` 号中断的入口地址就在 **`n * 4`**
   - 触发中断时依次压栈 **`FLAGS` → `CS` → `IP`**，并由硬件自动清零 `IF=0, TF=0` 后跳进中断处理程序；结束用 **`iret`** 按相反顺序全弹回来
   - 高频 BIOS/DOS 中断：`int 10h`（显示）、`int 13h`（磁盘读写）、`int 16h`（键盘输入）、`int 19h`（引导装载）、`int 21h`（DOS 系统调用，如 `AH=09h` 打印 `$` 结尾串、`AH=4Ch` 正常退出）
2. **端口 I/O（`in` / `out`）**：CPU 通过 `in al/ax, dx` / `out dx, al/ax`（0~255 号端口也可直接用 8 位立即数寻址）直接和键盘控制器、CMOS、时钟芯片等硬件对话，逆向固件或 Bootloader 时常见“端口轮询 + 状态位判断”
3. **直接定址表（查表法 / 跳表）**：第 16 章把数据表和子程序入口地址做成表直接索引，在逆向里特别对应 `switch-case` 跳表、菜单分发和状态机
4. **为什么 `0000:7C00` 这么有名**：经典开机启动流程里，BIOS 会把主引导扇区（MBR）装进物理地址 `07C00h`（常见段:偏移写法 `0000:7C00`，部分 BIOS 也用 `07C0:0000`）然后跳过去执行，老式引导区题和裸机分析基本都从这儿起步

---

## 必背公式与看汇编时的“十秒三问”

把最容易忘的硬数字压成几行放文末备忘：

- 物理地址 = `段地址 * 16 + 偏移地址`（单段最大 `64 KB`）
- 中断向量表项地址 = `中断类型码 * 4`（每项 `4` 字节）
- `BX / SI / DI` 默认段 = `DS`；**`BP` 默认段 = `SS`**
- `ret` 弹 `IP`；`retf` 弹 `IP + CS`；`iret` 弹 `IP + CS + FLAGS`
- 常用 ASCII 锚点：`'0' = 30h`，`'A' = 41h`，`'a' = 61h`（大小写差 `20h`），空格 `20h`，回车 `0Dh`，换行 `0Ah`

以后在逆向或调试器里看到一段生面孔汇编，不急着死背指令，先逼自己十秒内回答这三个问题：

1. **这条指令改了什么数据、什么标志位、有没有隐式动栈？**
2. **下一条指令会从哪儿执行？**
3. **这个条件跳转到底是按有符号还是无符号解释的？**

能稳稳答出这三问，绝大多数底层汇编逻辑就都能顺着摸下来了！

[← PREV

8086 汇编起步与 secret-galaxy](/posts/week9-8086-asm-start-and-secret-galaxy)[同目录下一篇 · NEXT →

王爽汇编（一）：内存、段与栈](/posts/wangshuang-asm-part1-memory-segments-stack)

## >_RELATED NOTES

[逆向体系07-29

C++ 反汇编（下）：对象与虚表

#Reverse#汇编](/posts/cpp-assembly-oop-this-vtable "C++ 反汇编笔记（下）：对象内存布局、this 指针、构造析构与虚表")[逆向体系07-18

C++ 反汇编（中）：数组、结构体与 x64

#Reverse#汇编](/posts/cpp-assembly-scope-arrays-structs-x64 "C++ 反汇编笔记（中）：变量作用域、数组寻址、结构体对齐与 x64 调用约定")[逆向体系07-11

C++ 反汇编笔记（上）

#Reverse#汇编](/posts/cpp-assembly-data-types-and-memory "C++ 反汇编笔记（上）：数据类型、启动函数、流程控制与栈帧")

## >_COMMENTS
