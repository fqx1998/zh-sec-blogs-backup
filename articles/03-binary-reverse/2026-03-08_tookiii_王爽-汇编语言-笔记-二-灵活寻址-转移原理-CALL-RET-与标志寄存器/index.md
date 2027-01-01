---
title: 王爽《汇编语言》笔记（二）：灵活寻址、转移原理、CALL/RET 与标志寄存器
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/wangshuang-asm-part2-addressing-jmp-call-flags
published_at: '2026-03-08'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 王爽《汇编语言》第 7~11 章核心笔记：从 [bx+si+idata] 看懂数组与结构体内存形状，吃透数据位置与尺寸、相对位移转移、call/ret 栈机制，以及逆向读懂条件分支必备的标志寄存器
license: 版权归原作者所有
content_hash: sha256:b8a4113ca4ad122a371172ce0e1c1bdad4cda9593a1410428fb3bb90242f08fe
---

> **原文标题**：王爽《汇编语言》笔记（二）：灵活寻址、转移原理、CALL/RET 与标志寄存器
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/wangshuang-asm-part2-addressing-jmp-call-flags>
> **发布日期**：2026-03-08 ｜ **归档日期**：2027-01-02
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

>_📑 本篇目录 (15)▸

- [一、把扁平内存看成“数组和结构体”：灵活寻址（第 7 章）](#一把扁平内存看成数组和结构体灵活寻址第-7-章)
- [1.1 and / or 与 ASCII 大小写位魔法](#11-and--or-与-ascii-大小写位魔法)
- [1.2 从 [bx] 进化到 [bx+si+idata]](#12-从-bx-进化到-bxsiidata)
- [二、机器指令的两个终极问题：数据在哪？有多长？（第 8 章）](#二机器指令的两个终极问题数据在哪有多长第-8-章)
- [2.1 8086 的四个寻址寄存器与 BP 硬规则](#21-8086-的四个寻址寄存器与-bp-硬规则)
- [2.2 数据长度声明、div 与 dup](#22-数据长度声明div-与-dup)
- [三、程序为什么会跳？转移指令的底层原理（第 9 章）](#三程序为什么会跳转移指令的底层原理第-9-章)
- [3.1 offset 与四种目标地址来源](#31-offset-与四种目标地址来源)
- [四、带着返程票去跳：CALL、RET 与子程序（第 10 章）](#四带着返程票去跳callret-与子程序第-10-章)
- [4.1 call 和 ret 拆成原子动作](#41-call-和-ret-拆成原子动作)
- [4.2 mul 与子程序的寄存器现场保护](#42-mul-与子程序的寄存器现场保护)
- [五、逆向读分支的命门：标志寄存器（第 11 章）](#五逆向读分支的命门标志寄存器第-11-章)
- [5.1 五个最核心的标志位](#51-五个最核心的标志位)
- [5.2 多精度加减 adc / sbb 与比较指令 cmp](#52-多精度加减-adc--sbb-与比较指令-cmp)
- [5.3 方向标志 DF、串传送与 pushf/popf](#53-方向标志-df串传送与-pushfpopf)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)

CTF 安全笔记 / 逆向体系·2026-03-08·约 13 分钟阅读

王爽《汇编语言》第 7~11 章核心笔记：从 [bx+si+idata] 看懂数组与结构体内存形状，吃透数据位置与尺寸、相对位移转移、call/ret 栈机制，以及逆向读懂条件分支必备的标志寄存器

[#Reverse](/posts?tag=Reverse)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)

如果说王爽前六章解决的是“内存怎么分段、数据怎么放、栈怎么长”，那第 7 到第 11 章就是整本书里**和后来做逆向工程贴得最紧的黄金五章**

这五章把高级语言里最核心的四样东西——**数组/结构体、循环分支、函数调用、有符号与无符号比较**——全拆成了最赤裸的机器动作

---

## 一、把扁平内存看成“数组和结构体”：灵活寻址（第 7 章）

### 1.1 `and` / `or` 与 ASCII 大小写位魔法

`and` 按位与用来**清零指定位**，`or` 按位或用来**置 1 指定位**

英文字母的 ASCII 码设计得极巧：大写 `'A'`（`41h = 0100 0001b`）和小写 `'a'`（`61h = 0110 0001b`）之间，**永远只差第 5 位（`0x20`）这一个比特**！

所以不用写什么 `if (c >= 'a' && c <= 'z') c -= 32`，一条位运算就能暴力统一大小写：

```asm
and al, 11011111b      ; 第 5 位清 0 -> 强制转大写
or  al, 00100000b      ; 第 5 位置 1 -> 强制转小写
```

（注意这招只对纯英文字母安全，直接扫到数字或标点会把符号改串，做题时看到代码对着一串字节疯狂 `and 0DFh` / `or 20h`，第一反应就该想到它在做大小写归一化或者权限标志位处理）

### 1.2 从 `[bx]` 进化到 `[bx+si+idata]`

只用一个 `[bx]` 只能应付一维扁平数组；一旦碰上二维数组或者 C 语言里的结构体数组，光靠一个寄存器加加减减很快就会乱成麻

于是 `SI`（源变址）和 `DI`（目的变址）登场了，把寻址方式扩成了**“基址 + 变址 + 常量位移”**的三层结构：

```
[bx + idata]       -> 结构体首地址 bx + 固定字段偏移 idata（或者数组名 idata[bx]）
[bx + si]          -> 二维表：bx 定位行，si 定位列
[bx + si + idata]  -> 结构体数组：bx 定位第几条记录，idata 定位字段，si 定位字段内第几个字符
```

写个最小例子感受一下——假设 `BX` 指向某条员工记录的首地址，字段 `name` 在偏移 `+3` 处，`SI` 当下标扫字符：

```asm
and byte ptr [bx + si + 3], 11011111b
```

这一刻内存不再是一维流水账，高级语言的**结构化视图**直接在汇编里立起来了

---

## 二、机器指令的两个终极问题：数据在哪？有多长？（第 8 章）

第 8 章像一次中场总收束，直接点破了看任何一条陌生汇编时必须先问自己的两个问题：

1. **要处理的数据在什么位置？**（立即数 / 寄存器 / 内存段:偏移）
2. **要处理的数据有多长？**（8 位 `byte` 还是 16 位 `word`）

### 2.1 8086 的四个寻址寄存器与 `BP` 硬规则

在 8086 实模式下，能放进方括号 `[...]` 里做内存寻址的通用寄存器**只有四个**：`BX`、`BP`、`SI`、`DI`（你写 `[ax]` 或 `[cx]` 汇编器直接报错！），而且只能成对组合：`bx/bp` 选一个配 `si/di` 选一个（不能 `[bx+bp]` 或 `[si+di]`）

这里藏着一条全书最高频也最容易忘的铁律：

- 只要方括号里出现 **`BP`**（且没写显式段前缀），**默认段寄存器是栈段 `SS`，不是 `DS`！**
- 其余只用 `BX/SI/DI` 时，默认段寄存器是 `DS`

这其实就是后来 32 位 x86 用 `[ebp+8]`、`[ebp-4]` 直接寻址栈帧参数和局部变量的祖宗规则

### 2.2 数据长度声明、`div` 与 `dup`

- **显式指明宽度**：像 `mov ax, [bx]` 靠 `ax` 就能推导出是字操作；但 `mov [bx], 1` 或 `inc [bx]` 两侧都没给寄存器，汇编器根本不知道要改 1 字节还是 2 字节，必须写 `mov byte ptr [bx], 1` 或 `word ptr`
- **`div` 除法指令的死约定**：被除数和结果位置完全写死，不能自己乱选寄存器：

| 除数宽度 | 指令形式 | 被除数位置 | 商存放处 | 余数存放处 |
| --- | --- | --- | --- | --- |
| 8 位 | `div r/m8` | `AX`（16 位） | `AL` | `AH` |
| 16 位 | `div r/m16` | `DX:AX`（32 位，高 16 位在 `DX`） | `AX` | `DX` |

用 16 位除法时千万记住清零 `DX`（如果被除数本身放得进 16 位），不然 `DX` 里残留的垃圾值会让 `DX:AX` 瞬间变成天文数字，直接触发除零/除法溢出中断！

- **`dd` 与 `dup`**：`dd` 定义 4 字节双字；`db 32 dup (0)` 批量重复定义 32 个 0，开数组和栈段再也不用手动敲几十个逗号了

---

## 三、程序为什么会跳？转移指令的底层原理（第 9 章）

第 9 章把前面零散的 `jmp` 和 `loop` 拎到一起，捅破了一层特别重要的窗户纸：**所有转移指令的本质都是修改 `IP`（段内转移）或同时修改 `CS:IP`（段间转移）**

### 3.1 `offset` 与四种目标地址来源

`offset 标号` 是给汇编器用的操作符，在**编译期**直接算出该标号相对于所在段开头的偏移地址（相当于立即数）

而看懂 `jmp` 家族，不要死背语法格式，要盯住**“目的地址是怎么放进机器码里的”**：

1. **段内短转移（`jmp short s`，机器码 `EB xx`）**：机器码里存的**不是目标地址，而是 8 位有符号相对位移**（`-128 ~ +127`），执行时 `IP = IP + 位移`
2. **段内近转移（`jmp near ptr s`，机器码 `E9 xxxx`）**：存 16 位有符号相对位移（`-32768 ~ +32767`），同样只改 `IP`
3. **段间远转移（`jmp far ptr s`，机器码 `EA 偏移 段地址`）**：机器码里直接硬写目的偏移和目的段地址，同时改 `CS` 和 `IP`
4. **间接转移**：目标地址来自寄存器（`jmp ax`）或内存单元（`jmp word ptr [bx]` 只改 `IP`；`jmp dword ptr [bx]` 低字给 `IP`、高字给 `CS`）

> 为什么短跳和近跳偏要存“相对位移”而不是绝对地址？因为只要用的是相对位移，整段机器码就算被搬到内存里另一处地方照样能正确跳转——这正是逆向里 **Position-Independent Code（PIC）** 和 **Shellcode 能在任意栈/堆地址直接开跑**的底层原因！

回头看之前的 `jcxz`（若 `CX == 0` 则跳）和 `loop`（`CX--` 不为 0 则跳），它们全都是**基于 8 位相对位移的段内短转移**——所以循环体写太长超过 128 字节时汇编器才会报跳距超界

在逆向里，一旦看到 `jmp word ptr [...]` / `jmp dword ptr [...]`，立刻警觉：**十有八九撞上 `switch` 跳转表、虚函数表或者 VM 分发器了**

---

## 四、带着返程票去跳：`CALL`、`RET` 与子程序（第 10 章）

第 9 章的 `jmp` 是单程票，跳过去就忘了自己从哪来；第 10 章把第 3 章的**栈**拉进来配合，瞬间诞生了现代编程的基石——**子程序（函数）调用**

### 4.1 `call` 和 `ret` 拆成原子动作

其实根本没有什么魔法，硬件只是把两步打包成了一条指令：

- **段内近调用 `call 标号`**：
  1. `push IP`（把 `call` 下一条指令的偏移压栈当返程票）
  2. `jmp near ptr 标号`
- **段内近返回 `ret`**：直接 `pop IP`（撕下栈顶返程票装回 `IP`）
- **段间远调用 `call far ptr 标号`**：依次 `push CS`、`push IP`，再修改 `CS:IP`
- **段间远返回 `retf`**：依次 `pop IP`、`pop CS`（注意与压栈严格逆序！）

所以写汇编最忌讳两件事：一是近调用配 `retf` 或远调用配 `ret`，二是子程序里 `push` 和 `pop` 没配平导致 `ret` 弹出一个莫名其妙的数据当返回地址直接跑飞（Pwn 里经典的**覆盖返回地址劫持控制流**，原理就赤裸裸摆在这里）

逆向里还有个极其骚气的 `call` 变体：有时你会看到 `call $+5`（或跳到紧挨着的下一行）紧跟一条 `pop eax`——它根本不是调函数，只是白嫖 `call` 自动压栈的特性，把当前指令的真实运行时地址弹进寄存器（Shellcode 自定位的祖传招式！）

### 4.2 `mul` 与子程序的寄存器现场保护

- **`mul` 无符号乘法**：同样位置写死——8 位乘法 `AL × r/m8 -> AX`；16 位乘法 `AX × r/m16 -> DX:AX`（高位在 `DX`，低位在 `AX`）
- **模块化与寄存器冲突**：子程序如果自己要用 `CX`、`BX`、`SI` 干活，极容易把调用者外层循环正在用的 `CX` 踩烂，标准规范就是**进子程序开头统一 `push` 保存用到的寄存器，`ret` 前逆序 `pop` 恢复现场**：

```asm
capital:
    push cx
    push si
change:
    mov cl, [si]
    mov ch, 0
    jcxz ok
    and byte ptr [si], 11011111b
    inc si
    jmp short change
ok:
    pop si
    pop cx
    ret
```

---

## 五、逆向读分支的命门：标志寄存器（第 11 章）

在 IDA 里盯着满屏 `cmp`、`test`、`jb`、`jl`、`jge` 时，第 11 章的知识几乎每分钟都在救命

### 5.1 五个最核心的标志位

8086 的 `FLAG`（标志寄存器）不是用来存普通数字的，它按比特位记录**上一条算术/逻辑指令留下的状态副作用**（注意 `mov`/`push`/`pop` 这类传送指令一般不影响标志位！）：

| 标志位 | 含义 | 什么时候置 1？ | 常见用途 |
| --- | --- | --- | --- |
| **`ZF`** | 零标志（Zero） | 运算结果为 `0` | 判断相等（`je`/`jz`）或是否为零 |
| **`PF`** | 奇偶标志（Parity） | 结果低 8 位里 `1` 的个数为**偶数** | 奇偶校验 |
| **`SF`** | 符号标志（Sign） | 结果最高位为 `1`（按有符号看为负） | 有符号正负判断 |
| **`CF`** | 进位标志（Carry） | **无符号**加减产生向更高位的进位/借位 | 多精度运算、无符号大小比较 |
| **`OF`** | 溢出标志（Overflow） | **有符号**运算超出补码表示范围 | 有符号大小比较、溢出检测 |

这里一定要把 **`CF` 和 `OF` 彻底分清**：同一条 `add al, bl` 跑完，CPU 不知道你把它当有符号还是无符号，它**同时**按无符号算一遍填 `CF`，再按有符号补码算一遍填 `OF`，至于你到底信哪一个，全看你后面跟哪条条件跳转指令！

### 5.2 多精度加减 `adc` / `sbb` 与比较指令 `cmp`

- **`adc`（带进位加）**：`目标 = 目标 + 源 + CF`，用来把两个 16 位寄存器拼成 32 位、64 位甚至任意长度的大数加法（低位用 `add` 产生 `CF`，高位用 `adc` 接住进位）
- **`sbb`（带借位减）**：`目标 = 目标 - 源 - CF`，同理用于大数减法
- **`cmp a, b`**：本质就是算一遍 `a - b`，**但不保存结果，只刷新标志寄存器**

紧跟在 `cmp ax, bx` 后面的条件跳转，直接把源码里的类型暴露得一干二净：

- **看相等**：`je`/`jz`（`ZF = 1`），`jne`/`jnz`（`ZF = 0`）
- **无符号比较（Above / Below）**：`jb`（`CF = 1`）、`jnb`（`CF = 0`）、`ja`（`CF = 0 && ZF = 0`）
- **有符号比较（Greater / Less）**：`jl`（`SF != OF`）、`jge`（`SF == OF`）、`jg`（`ZF = 0 && SF == OF`）

逆向里只要瞟一眼 `cmp` 后面接的是 `jb/ja` 还是 `jl/jg`，就能立刻判断出原 C 代码里这个变量是 `unsigned int` 还是 `int`

### 5.3 方向标志 `DF`、串传送与 `pushf/popf`

- **`DF`（Direction Flag）**：控制 `movsb` / `movsw` 批量拷贝内存时指针 `SI`、`DI` 的移动方向
  - `cld` 把 `DF` 清 `0`：每次传送后 `SI/DI` **递增**（正向拷贝）
  - `std` 把 `DF` 置 `1`：每次传送后 `SI/DI` **递减**（反向拷贝，防止源与目的内存重叠时互相踩踏）
  - 配合 `rep` 前缀（按 `CX` 重复执行），`cld; rep movsb` 就是 C 语言 `memcpy` 在汇编里最经典的三行真身！
- **`pushf` / `popf`**：显式把整个标志寄存器压栈或弹栈恢复（下一篇讲中断时你会发现，`int` 指令硬件内部就会偷偷替你先做一次 `pushf`）

啃完这五章再回头看 IDA 里的反汇编，以前觉得像天书的 `[ebp+esi*4-8]`、`cmp + jbe`、`cld + rep movsd` 全都一下子有了血肉；剩下第 12~17 章，就是真正往硬件更深处走——看看中断、端口和外设到底是怎么和 CPU 握手的

[← PREV · 同目录上一篇

王爽汇编（一）：内存、段与栈](/posts/wangshuang-asm-part1-memory-segments-stack)[同目录下一篇 · NEXT →

王爽汇编（三）：中断、端口与定址表](/posts/wangshuang-asm-part3-interrupts-ports-bios)

## >_RELATED NOTES

[逆向体系07-29

C++ 反汇编（下）：对象与虚表

#Reverse#汇编](/posts/cpp-assembly-oop-this-vtable "C++ 反汇编笔记（下）：对象内存布局、this 指针、构造析构与虚表")[逆向体系07-18

C++ 反汇编（中）：数组、结构体与 x64

#Reverse#汇编](/posts/cpp-assembly-scope-arrays-structs-x64 "C++ 反汇编笔记（中）：变量作用域、数组寻址、结构体对齐与 x64 调用约定")[逆向体系07-11

C++ 反汇编笔记（上）

#Reverse#汇编](/posts/cpp-assembly-data-types-and-memory "C++ 反汇编笔记（上）：数据类型、启动函数、流程控制与栈帧")

## >_COMMENTS
