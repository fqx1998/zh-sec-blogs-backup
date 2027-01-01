---
title: 逆向进阶整理（下）：SEH 异常隐藏控制流、Shellcode 与 VM 保护骨架
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/reverse-seh-shellcode-and-vm-intro
published_at: '2026-04-18'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 接着整理另外三类不按常理出牌的逆向结构：借 Windows 异常处理 SEH 偷偷拐弯的控制流、脱离文件外壳的裸机器码 Shellcode，以及把业务逻辑藏进自定义字节码的简单 VM 虚拟机保护骨架
license: 版权归原作者所有
content_hash: sha256:72d083144ac91ef96b57f6cf2ad09775c858992c6313c20c4bcfa4b8528adb7a
---

> **原文标题**：逆向进阶整理（下）：SEH 异常隐藏控制流、Shellcode 与 VM 保护骨架
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/reverse-seh-shellcode-and-vm-intro>
> **发布日期**：2026-04-18 ｜ **归档日期**：2027-01-02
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

>_📑 本篇目录 (10)▸

- [一、SEH 异常处理：看着像崩了，其实是在拐弯](#一seh-异常处理看着像崩了其实是在拐弯)
- [1. 原理：线程里的“应急联系人链表”](#1-原理线程里的应急联系人链表)
- [2. 常见触发花样与逆向抓手](#2-常见触发花样与逆向抓手)
- [二、怎么看懂一段裸 Shellcode？先立四步分析框架](#二怎么看懂一段裸-shellcode先立四步分析框架)
- [1. 第一步：先定架构和平台（猜错位数全乱套）](#1-第一步先定架构和平台猜错位数全乱套)
- [2. 第二步：分清哪些是代码、哪些是夹在中间的数据](#2-第二步分清哪些是代码哪些是夹在中间的数据)
- [3. 第三步：认出“自定位”和“动态找 API”](#3-第三步认出自定位和动态找-api)
- [三、初探 VM 虚拟机保护：在程序里用软件造一台假 CPU](#三初探-vm-虚拟机保护在程序里用软件造一台假-cpu)
- [1. 拆穿一个简单 VM 的五脏六腑](#1-拆穿一个简单-vm-的五脏六腑)
- [2. 遇到简单 VM 题的极简拆解三步曲](#2-遇到简单-vm-题的极简拆解三步曲)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)

CTF 安全笔记 / 逆向体系·2026-04-18·约 8 分钟阅读

接着整理另外三类不按常理出牌的逆向结构：借 Windows 异常处理 SEH 偷偷拐弯的控制流、脱离文件外壳的裸机器码 Shellcode，以及把业务逻辑藏进自定义字节码的简单 VM 虚拟机保护骨架

[#Reverse](/posts?tag=Reverse)[#反调试](/posts?tag=%E5%8F%8D%E8%B0%83%E8%AF%95)[#VM](/posts?tag=VM)

上一篇理完了 SMC、脱壳修 IAT 和常规反调试，最近又顺手摸了另外三种“长得不太像正常程序”的逆向套路：**SEH 异常控制流、裸 Shellcode 和简单 VM 保护**

三块东西看着挺唬人，但把外壳剥掉、先画出它们的整体骨架之后，其实逻辑都特别清晰，趁热压成一份清爽的自用笔记

---

## 一、SEH 异常处理：看着像崩了，其实是在拐弯

平时看反汇编，脑子里默认控制流都是老老实实走正门：`CALL` 进函数、`JMP` 跳去别处、`RET` 返回，但有些题目不爱走正门，它会**故意制造一次异常（比如除零、访问空指针），借操作系统的异常分发机制偷偷拐进另一段代码**

### 1. 原理：线程里的“应急联系人链表”

SEH（Structured Exception Handling，结构化异常处理）原本是 Windows 给程序留的容错机制：程序出事时系统不会立刻杀进程，而是先顺着线程的 SEH 链表问一圈——“有没有人注册过处理这个异常的函数？”

在经典 32 位 Windows 下，SEH 链表头就挂在 **`FS:[0]`** 里，汇编里注册新处理器的招牌三连写长这样：

```asm
push offset handler     ; 1. 把自定义异常处理函数地址压栈
push dword ptr fs:[0]   ; 2. 保存原来的链表头指针
mov  dword ptr fs:[0], esp ; 3. 让当前栈顶成为新的 SEH 链表头

xor  eax, eax
div  eax                ; 故意触发除零异常 ──▶ 系统把控制权交给上面的 handler！
```

退出时常见还原链表头的动作：`mov eax, [esp]; mov fs:[0], eax; add esp, 8`

### 2. 常见触发花样与逆向抓手

除了 `xor eax, eax; div eax` 除零，还常见 `mov eax, [0]`（非法读零地址）、塞非法指令、或者故意触发 `int 3` 软中断

逆向里撞见 SEH 别被带偏，记住三件事就行：

1. **静态看到 `FS:[0]` 注册就立刻警觉**：直接点进被 `push` 进去的那个 `handler` 地址看，真逻辑八成藏在那里
2. **动态调试别让调试器把异常吞了**：调试器默认遇到异常会自己先拦下来停住，想看程序自己的 `handler` 怎么跑，得把异常放行递给程序（如 x64dbg 里的 `Shift + F9`），同时在 `handler` 入口提前下好断点接住它
3. **重点看 `handler` 里有没有改 `CONTEXT.Eip`**：很多 SEH 题会在异常回调函数里悄悄修改线程上下文里的 `EIP`（跳过紧跟在异常后面的垃圾字节，直接飞去真正的解密逻辑）

---

## 二、怎么看懂一段裸 Shellcode？先立四步分析框架

平时逆 PE 或 ELF，至少还有 `main`、导入表、节区和字符串帮着指路；可碰到一段裸 Shellcode（就像前几天特长班赛 `CrackMe3` 里解密出来的那 128 字节），扔进 IDA 连函数名、入口点、导入表全没有

别一上来就对着裸字节硬翻译，先把视角从普通程序切过来：

```
普通程序：文件头/节区 ──▶ 导入表/函数 ──▶ 业务逻辑
Shellcode：确认架构平台 ──▶ 代码与数据分离 ──▶ 自定位 ──▶ 动态找 API / syscall ──▶ 真实行为
```

### 1. 第一步：先定架构和平台（猜错位数全乱套）

同一串字节按 32 位和 64 位反汇编能拆出完全不同的东西，先看几个典型味道：

| 平台与架构 | 常见一眼特征 |
| --- | --- |
| **Windows x86** | 常见 `fs:[30h]` 找 PEB、`push ebp; mov ebp, esp` |
| **Windows x64** | 常见 `gs:[60h]` 找 PEB、大量 `48/49` 前缀与 `RIP` 相对寻址 |
| **Linux x86** | 常见 `int 0x80` 系统调用 |
| **Linux x64** | 常见 `syscall` 指令、参数走 `rdi/rsi/rdx` |

### 2. 第二步：分清哪些是代码、哪些是夹在中间的数据

Shellcode 经常把字符串、密钥或哈希直接塞在指令流旁边，如果看到一片莫名其妙的 `add byte ptr [eax], al` / `outsd` / `das`，多半是工具把数据误当成代码拆了，先顺着真正的 `call` / `jmp` 控制流理出代码边界

### 3. 第三步：认出“自定位”和“动态找 API”

- **位置无关自定位**：Shellcode 不知道自己会被加载到内存哪个地址，x86 最经典的自定位手法就是 **`call / pop`**——利用 `call` 会把下一条指令地址压栈的特性，紧接着 `pop esi` 就能把当前运行地址（或紧跟在 `call` 后面的内嵌数据地址）抓到手里！

  ```asm
  call next
  next:
  pop  esi    ; esi 现在就拿到了当前代码的真实内存地址
  ```

  *(x64 下因为原生支持 `lea rax, [rip + offset]`，自定位会清爽很多)*
- **没导入表怎么调系统函数**：Linux 下通常直接把系统调用号塞进 `eax/rax` 走 `int 0x80` / `syscall`；Windows 下则是顺着 **`PEB -> Ldr -> 模块链表`** 找到 `kernel32.dll` 基址，再翻它的导出表（常配一段 API 名称哈希比对）自己定位 `LoadLibraryA` 和 `GetProcAddress`

把这四步套上去，原本像天书的一坨裸字节很快就能拆出清晰层次

---

## 三、初探 VM 虚拟机保护：在程序里用软件造一台假 CPU

传统的花指令、控制流平坦化不管怎么绕，底层跑的还是原生 x86/x64 指令；而 **VM 保护** 换了个维度——**作者自己定义一套只有自己认识的字节码（Bytecode），在程序里塞一个虚拟机解释器，运行时一条条读字节码来模拟执行原逻辑**

```
传统执行：原生机器码 ──▶ 物理 CPU 直接执行
VM 保护后：自定义字节码 ──▶ 内嵌 VM 解释器循环解析 ──▶ 间接完成原逻辑
```

### 1. 拆穿一个简单 VM 的五脏六腑

要逆向 CTF 里的自定义 VM，先在脑子里把它和真实 CPU 一一对应起来，立马就不神秘了：

| VM 组件 | 对应物理 CPU 角色 | 在反编译代码里的长相 |
| --- | --- | --- |
| **`VMContext`** | 寄存器组 + 标志位 | 一个结构体或全局数组，存 `vR0/vR1...`、`vESP`、`vFlags` |
| **`VPC` / `VIP`** | `EIP` / `RIP` 指令指针 | 指向当前正在读的字节码数组下标（常见 `bytecode[vip++]`） |
| **`VmStack`** | 堆栈段 | 单独开的一块数组，供 `vPUSH`/`vPOP` 压栈弹栈 |
| **`Dispatcher`** | 控制器（译码分发） | 最显眼的 **`while (running) { switch (opcode) { ... } }`** 大循环 |
| **`Handlers`** | 运算器与指令执行 | `switch` 底下每一个 `case` 对应的具体加减、异或、比较、跳转小逻辑 |

按操作数传递方式，常见分**基于栈的 VM**（`PUSH b; PUSH c; ADD; POP a`）和**基于寄存器的 VM**（`MOV vR1, b; ADD vR0, vR1, vR2`）两类

### 2. 遇到简单 VM 题的极简拆解三步曲

1. **先抓 `while-switch` 调度器和字节码数组**：在 IDA 里一眼找到那个不断递增下标、拿字节码进 `switch` 的大循环，把那整串 `bytecode` 用 `Shift + E` 提出来
2. **挨个翻译每个 `case`（Handler）的语义**：不用被变量名唬住，给每个 `opcode` 建一张小映射表（比如 `0x11 = PUSH imm`、`0x22 = ADD`、`0x33 = XOR`、`0xFF = EXIT`），顺手标清每条指令后面要吃几个字节的操作数
3. **写几十行 Python 反汇编器把字节码翻回人话**：按刚才整理出来的 `opcode -> 语义` 映射表遍历 `bytecode`，直接打印出一份干净的伪指令清单——翻译完一看，里面藏着的十有八九还是老熟人（异或、RC4、TEA 或线性方程），剩下的就彻底回到熟悉的主场了！

[← PREV · 同目录上一篇

SMC、脱壳修 IAT 与反调试绕过](/posts/reverse-smc-unpack-iat-antidebug)[同目录下一篇 · NEXT →

VM 虚拟机保护逆向进阶](/posts/vm-protection-reverse-deep-dive)

## >_RELATED NOTES

[比赛与刷题 WP12-30

长城杯 2026 RE 题解

#Reverse#VM](/posts/wp-2026-12-ccb-ciscn-prelim-reverse "2026 长城杯初赛 Reverse 题解：七道逆向与一扇差点推开的迷宫门")[招新与命题官解10-18

ZYPC-SEC 2026 二面官解

#Reverse#反调试](/posts/wp-2026-10-lab-second-interview "ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解")[招新与命题官解09-18

ZYPC×ADCTF 新生赛 RE & Mobile

#Reverse#反调试](/posts/wp-2026-freshman-reverse-mobile "ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解")

## >_COMMENTS
