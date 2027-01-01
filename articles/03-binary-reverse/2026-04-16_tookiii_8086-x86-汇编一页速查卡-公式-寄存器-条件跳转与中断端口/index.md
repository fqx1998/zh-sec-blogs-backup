---
title: 8086 / x86 汇编一页速查卡：公式、寄存器、条件跳转与中断端口
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/appendix-8086-x86-assembly-quickref
published_at: '2026-04-16'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 面向线下赛与逆向临场查阅的 8086 / 实模式汇编一页速查卡：涵盖分段公式、寄存器职责、寻址与默认段规则、FLAGS 与条件跳转表、串指令、BIOS/DOS 中断及 Debug 命令
license: 版权归原作者所有
content_hash: sha256:f8770ca07daa3876b1b62f6dba9cf282dadf36154ab1e364ff00ddfff8e4711e
---

> **原文标题**：8086 / x86 汇编一页速查卡：公式、寄存器、条件跳转与中断端口
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/appendix-8086-x86-assembly-quickref>
> **发布日期**：2026-04-16 ｜ **归档日期**：2027-01-02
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

>_📑 本篇目录 (7)▸

- [一、必背公式与核心事实](#一必背公式与核心事实)
- [二、寄存器职责与默认段规则](#二寄存器职责与默认段规则)
- [三、FLAGS 标志位与条件跳转对照](#三flags-标志位与条件跳转对照)
- [四、串操作指令、BIOS/DOS 中断与端口](#四串操作指令biosdos-中断与端口)
- [4.1 串传送与方向标志 DF](#41-串传送与方向标志-df)
- [4.2 高频 BIOS / DOS 中断与端口](#42-高频-bios--dos-中断与端口)
- [五、DOS Debug 常用命令与临场三问](#五dos-debug-常用命令与临场三问)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[📚附录与速查](/posts?cat=ctf%2Fappendix)

CTF 安全笔记 / 附录与速查·2026-04-16·约 6 分钟阅读

面向线下赛与逆向临场查阅的 8086 / 实模式汇编一页速查卡：涵盖分段公式、寄存器职责、寻址与默认段规则、FLAGS 与条件跳转表、串指令、BIOS/DOS 中断及 Debug 命令

[#速查](/posts?tag=%E9%80%9F%E6%9F%A5)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)[#调试](/posts?tag=%E8%B0%83%E8%AF%95)

> 基于王爽《汇编语言（第 4 版）》与日常逆向/引导区题经验浓缩而成，专门留作临场速查卡

主线永远只记一条：

```
分段 -> 寻址 -> 栈 -> 转移 -> 子程序 -> 标志位 -> 中断 -> 端口 I/O
```

---

## 一、必背公式与核心事实

- **物理地址换算**：`物理地址 = (段地址 << 4) + 偏移地址`（例：`1234:5678 -> 12340h + 5678h = 179B8h`）
- **单段上限**：`64KB`（`0000h ~ FFFFh`），同一物理地址可有多种 `段:偏移` 表达
- **小端序（Little-Endian）**：低字节放低地址，高字节放高地址（如 `1234h` 存为 `34h 12h`）
- **栈机制（`SS:SP`）**：向低地址生长，`push` 先 `SP -= 2` 再写，`pop` 先读再 `SP += 2`
- **返回三兄弟**：
  - `ret`：弹 `IP`
  - `retf`：弹 `IP`、`CS`
  - `iret`：弹 `IP`、`CS`、`FLAGS`
- **中断向量表（IVT）**：位于 `00000h ~ 003FFh` 共 256 项，第 `N` 号表项在 `0000:(N*4)`（前 2B `IP`，后 2B `CS`）
- **三条本质理解**：
  - `cmp a, b` = 计算 `a - b`，只改标志位，不写回结果
  - `test a, b` = 计算 `a & b`，只改标志位，不写回结果
  - `loop label` = 先 `CX -= 1`，若 `CX != 0` 则短跳

---

## 二、寄存器职责与默认段规则

| 寄存器 | 常见职责 | 备注 |
| --- | --- | --- |
| `AX` (`AH/AL`) | 累加器、乘除默认寄存器、返回值 | `in/out` 数据必走 `AL/AX` |
| `BX` (`BH/BL`) | 基址寻址寄存器 | `[bx]` 默认段为 `DS` |
| `CX` (`CH/CL`) | 循环与串操作计数器 | `loop` / `rep` / 多位移位用 `CL` |
| `DX` (`DH/DL`) | 乘除高位、端口地址寄存器 | 端口 `> 255` 时放 `DX` |
| `SI` / `DI` | 源 / 目的变址寄存器 | 数组与字符串指令默认搭配 `DS:SI`、`ES:DI` |
| `BP` | 栈帧基址指针 | **`[bp...]` 默认段是 `SS`，不是 `DS`！** |
| `SP` | 栈顶指针 | 与 `SS` 配合指向当前栈顶 |
| `CS` / `DS` / `SS` / `ES` | 代码 / 数据 / 栈 / 附加段寄存器 | 不可直接 `mov ds, 1000h`，不可 `mov cs, ...` |
| `IP` | 下一条待执行指令偏移 | 由 `jmp/call/ret/int/iret` 间接修改 |

**常用合法寻址组合**：`[idata]`、`[bx]`、`[si]`、`[di]`、`[bp]`、`[bx+idata]`、`[bp+idata]`、`[bx+si]`、`[bx+di]`、`[bp+si]`、`[bp+di]`、`[bx+si+idata]`；需要强行换段时加段前缀（如 `es:[di]`）；两侧都不含寄存器时用 `byte ptr` / `word ptr` 指明宽度

---

## 三、FLAGS 标志位与条件跳转对照

高频五位：`ZF`（结果为 0）、`CF`（无符号进位/借位）、`SF`（符号位）、`OF`（有符号溢出）、`PF`（低 8 位 1 的个数为偶）

| 指令 | 语义 | 依赖标志位 | 适用类型 |
| --- | --- | --- | --- |
| `je` / `jz` | 相等 / 为零 | `ZF = 1` | 通用 |
| `jne` / `jnz` | 不等 / 非零 | `ZF = 0` | 通用 |
| `jb` / `jc` / `jnae` | 小于（Below） | `CF = 1` | 无符号 |
| `jnb` / `jae` / `jnc` | 大于等于 | `CF = 0` | 无符号 |
| `ja` / `jnbe` | 大于（Above） | `CF = 0 && ZF = 0` | 无符号 |
| `jbe` / `jna` | 小于等于 | `CF = 1 || ZF = 1` | 无符号 |
| `jl` / `jnge` | 小于（Less） | `SF != OF` | 有符号 |
| `jge` / `jnl` | 大于等于 | `SF == OF` | 有符号 |
| `jg` / `jnle` | 大于（Greater） | `ZF = 0 && SF == OF` | 有符号 |
| `jle` / `jng` | 小于等于 | `ZF = 1 || SF != OF` | 有符号 |
| `jcxz` | `CX == 0` 时跳转 | 看 `CX` | 计数判零 |

---

## 四、串操作指令、BIOS/DOS 中断与端口

### 4.1 串传送与方向标志 `DF`

- `cld` 置 `DF = 0`（`SI/DI` 正向递增），`std` 置 `DF = 1`（`SI/DI` 反向递减）
- `rep movsb / movsw`：从 `DS:SI` 向 `ES:DI` 批量搬运 `CX` 次
- `repe cmpsb`（相等继续比较）、`repne scasb`（不等继续扫描 `AL`）、`lodsb`（装入 `AL`）、`stosb`（存入 `ES:DI`）

### 4.2 高频 BIOS / DOS 中断与端口

- `int 10h`：BIOS 显示服务
- `int 13h`：BIOS 磁盘扇区读写（缓冲区 `ES:BX`，扇区号从 `1` 起，看 `CF` 判成败）
- `int 16h`：`AH=00h` 阻塞读取键盘缓冲区（`AH` 扫描码，`AL` ASCII）
- `int 19h`：引导装载（把引导扇区装入 `0000:7C00` 并跳转）
- `int 21h`：DOS 系统调用（`AH=09h` 打印 `$` 结尾字符串；`AH=4Ch` 退出程序）
- 常见端口：`70h / 71h`（CMOS RAM 索引与数据）、`60h`（键盘扫描码）

---

## 五、DOS Debug 常用命令与临场三问

| 命令 | 功能 | 命令 | 功能 |
| --- | --- | --- | --- |
| `r` | 查看 / 修改寄存器 | `t` | 单步步入（Step Into） |
| `d` | 查看内存十六进制 | `p` | 单步步过（Step Over） |
| `e` | 直接改写内存字节 | `g` | 运行到指定地址或结束 |
| `u` | 反汇编指定区域 | `a` | 现场输入汇编指令 |

临场看任何一段陌生汇编时，10 秒内逼自己答出三件事就稳了：

1. **这条指令改了什么寄存器、内存或标志位？**
2. **下一条指令会从哪儿取指（`CS:IP` / `EIP` / `RIP`）？**
3. **后面的条件跳转到底是在按有符号还是无符号解释数据？**

[← PREV · 同目录上一篇

逆向速查：机器码与 ASCII 表](/posts/appendix-reverse-cheatsheet-ascii-opcodes)[NEXT →

从零重造「千里山中」：一次推倒重来的建站、逆向与骨骼精修实录](/posts/building-senrizan-blog)

## >_RELATED NOTES

[逆向体系04-10

学完汇编重看调试器与断点策略

#汇编#调试](/posts/relearning-debugger-after-assembly "学完了汇编，觉得得重新认识一下调试器：寄存器、常用指令与三类断点怎么选")[招新与命题官解10-18

ZYPC-SEC 2026 二面官解

#汇编](/posts/wp-2026-10-lab-second-interview "ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解")[招新与命题官解09-21

ZYPC-SEC 2026 一面官解

#汇编](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")

## >_COMMENTS
