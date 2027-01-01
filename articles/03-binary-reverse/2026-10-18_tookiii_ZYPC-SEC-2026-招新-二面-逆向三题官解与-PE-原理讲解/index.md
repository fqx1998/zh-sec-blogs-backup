---
title: ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/wp-2026-10-lab-second-interview
published_at: '2026-10-18'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags: []
summary: ZYPC-SEC 2026 招新二面三道逆向题（01_upx_z3、02_tea、03_debug）的官解与原理讲解：从 Windows PE 结构、区段（.text/.rdata/.data/.bss/.idata）与信息熵讲起，逐题拆解
  UPX 加壳原理与 Z3 位向量建模、GCC 模减法优化下的错位 TEA 逆推...
license: 版权归原作者所有
content_hash: sha256:0d5c54d9b01426bf2efc27313f16dcd6b177aa68835f3eea9d31efe2315dbc44
---

> **原文标题**：ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/wp-2026-10-lab-second-interview>
> **发布日期**：2026-10-18 ｜ **归档日期**：2027-01-01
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

- [零、先立架构观：拿到一个 .exe，PE 结构里藏着哪些秘密？](#零先立架构观拿到一个-exepe-结构里藏着哪些秘密)
- [一、01_upx_z3：UPX 加壳原理与 Z3 位向量精确建模](#一01_upx_z3upx-加壳原理与-z3-位向量精确建模)
- [1.1 先体检 PE：一眼认出 UPX 压缩壳](#11-先体检-pe一眼认出-upx-压缩壳)
- [1.2 实拆脱壳后的 main 汇编与 .rdata 常量](#12-实拆脱壳后的-main-汇编与-rdata-常量)
- [1.3 从 C 位运算到 Z3 建模的三个铁律](#13-从-c-位运算到-z3-建模的三个铁律)
- [1.4 完整 EXP 与唯一解闭环验证](#14-完整-exp-与唯一解闭环验证)
- [二、02_tea：看破编译器“负常数优化”与错位 sum += DELTA](#二02_tea看破编译器负常数优化与错位-sum--delta)
- [2.1 先查长度、结构与真实汇编证据](#21-先查长度结构与真实汇编证据)
- [2.2 为什么背标准 TEA 模板会解出一坨乱码？](#22-为什么背标准-tea-模板会解出一坨乱码)
- [2.3 完整 EXP 与实测验收](#23-完整-exp-与实测验收)
- [三、03_debug：导入表侦察、反调试、DEP/W^X 与动静双破](#三03_debug导入表侦察反调试depwx-与动静双破)
- [3.1 未看代码先看表：.idata 与 .rdata 已经剧透全局](#31-未看代码先看表idata-与-rdata-已经剧透全局)
- [3.2 底层前置知识：为什么程序要走 VirtualAlloc → 解密 → VirtualProtect？](#32-底层前置知识为什么程序要走-virtualalloc--解密--virtualprotect)
- [3.3 解法 A（出题预期主线）：绕过反调试 + call rbx 动调截胡](#33-解法-a出题预期主线绕过反调试--call-rbx-动调截胡)
- [3.4 解法 B（硬核彩蛋）：纯静态手撕 991 字节 LCG + 5 指令状态机 VM + 29 字节 SMC](#34-解法-b硬核彩蛋纯静态手撕-991-字节-lcg--5-指令状态机-vm--29-字节-smc)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[✍️招新与命题官解](/posts?cat=ctf%2Fofficial)

CTF 安全笔记 / 招新与命题官解·2026-10-18·约 31 分钟阅读

ZYPC-SEC 2026 招新二面三道逆向题（01_upx_z3、02_tea、03_debug）的官解与原理讲解：从 Windows PE 结构、区段（.text/.rdata/.data/.bss/.idata）与信息熵讲起，逐题拆解 UPX 加壳原理与 Z3 位向量建模、GCC 模减法优化下的错位 TEA 逆推，以及 IsDebuggerPresent/PEB、DEP/W^X 与 03_debug 的动静双解法

[#Writeup](/posts?tag=Writeup)[#Reverse](/posts?tag=Reverse)[#Z3](/posts?tag=Z3)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)[#反调试](/posts?tag=%E5%8F%8D%E8%B0%83%E8%AF%95)[#出题](/posts?tag=%E5%87%BA%E9%A2%98)

实验室 2026 招新二面的三道逆向题（`01_upx_z3.exe`、`02_tea.exe`、`03_debug.exe`）告一段落，原本留档里的简版 WP 主要讲了做题捷径，这次趁着给新生做系统复盘，我干脆把三个二进制重新真刀真枪拆了一遍——**不仅把三道题的做法和底层汇编证据补齐，更把刚学逆向时最容易一头雾水的 Windows PE 基本结构、`.text`/`.rdata`/`.idata` 这些段名到底代表什么、加壳前后长什么样、Windows x64 调用约定和内存可执行权限一次性讲透**

三道题的梯度其实是照着“逆向入门三板斧”铺的：

- **第一题 `01_upx_z3.exe`**：认壳脱壳 + 读懂位运算语义 + 用 Z3 位向量精确建模
- **第二题 `02_tea.exe`**：读 `.rdata` 与优化后的汇编 + 识破魔改分组密码时不瞎套模板的定力
- **第三题 `03_debug.exe`**：看导入表预判战术 + 绕过反调试 + 顺着信息流在 `call rbx` 动调截胡（顺手附赠完整**纯静态拆穿 LCG + 小型 VM + 29 字节 SMC** 的硬核解法）

---

## 零、先立架构观：拿到一个 `.exe`，PE 结构里藏着哪些秘密？

很多新生刚打开 IDA 或 DIE（Detect It Easy）就看见满屏的 `ImageBase`、`RVA`、`.text`、`.rdata`、`.idata`、`.bss`，觉得像天书，其实把 Windows **PE（Portable Executable，可移植可执行文件）**想象成一本书就秒懂了：

```
+----------------------------------------------------------+
| DOS Header ("MZ") + DOS Stub                             |  ← 兼容远古 DOS 的历史外壳，e_lfanew 指向真正的 PE 头
+----------------------------------------------------------+
| PE Signature ("PE\0\0") + File Header (COFF)             |  ← 架构(0x8664=x64)、区段总数、时间戳
+----------------------------------------------------------+
| Optional Header                                          |  ← ImageBase(默认装载基址 0x140000000)
|                                                          |    AddressOfEntryPoint(入口 RVA)、DataDirectory(导入/导出/重定位目录)
+----------------------------------------------------------+
| Section Table (区段表 / 节表)                             |  ← 整本书的目录：每个区段的名称、文件偏移、内存 VA、R/W/X 权限
+----------------------------------------------------------+
| .text  (R-X)  |  .rdata (R--)  |  .data (RW-)  |  .idata |  ← 真正装代码、常量、变量、导入表的正文页
+----------------------------------------------------------+
```

拿这次二面里没加壳的 `02_tea.exe` / `03_debug.exe`（64 位 MinGW 编译，ImageBase 均为 `0x140000000`，默认入口 `RVA = 0x1400`）真实区段表当活教材，每个常见区段的职责一目了然：

| 区段名 | 典型权限 | 它到底装什么？做逆向时去这儿找啥？ |
| --- | --- | --- |
| **`.text`** | `R-X`（可读可执行、不可写） | **代码段**：所有编译后的机器指令全在这里，IDA 反汇编和 F5 看的就是它 |
| **`.rdata`** | `R--`（只读） | **只读数据段**：字符串字面量（`"flag: "`、`"accepted"`）、`const` 常量数组（如 `SALT`、`TARGET`、加密密文表）全躺在这里，IDA 按 `Shift+F12` 搜字符串主要翻的就是它 |
| **`.data`** | `RW-`（可读可写、不可执行） | **已初始化全局变量段**：有非零初值的全局变量和 `static` 变量 |
| **`.bss`** | `RW-`（磁盘 `RawSize = 0`） | **未初始化（默认清零）全局变量段**：为了省体积，文件里不存一堆零，操作系统加载进内存时才按 `VSize` 划一块全零内存 |
| **`.idata`** | `R--` | **导入表（Import Table / IAT）**：记录程序向 `KERNEL32.dll`、CRT 等系统 DLL 借用了哪些 API，**扫一眼导入表往往就能提前猜出程序有没有反调试、加解密或动态申请内存** |
| **`.pdata` / `.xdata`** | `R--` | Windows x64 专用的异常处理与栈展开元数据表（IDA 也靠它辅助识别函数边界） |
| **`.tls` / `.rsrc` / `.reloc`** | 视区段而定 | 线程局部存储（小心 TLS 回调可在 `main` 之前偷偷执行反调试）/ 图标与版本资源 / 开启 ASLR 时的地址重定位修正表 |

顺便记住两个高频概念：

- **文件偏移（Raw Offset）vs 虚拟地址（VA / RVA）**：文件在硬盘上按 `0x200` 字节对齐紧凑存放，加载进内存后按内存页 `0x1000`（4 KB）对齐展开；**`VA = ImageBase + RVA`**（例如 `.rdata` 的 `RVA = 0x4000`，加载到内存就在 `0x140004000`）
- **信息熵（Entropy，范围 `0.0 ~ 8.0`）**：普通代码熵值一般在 `5.5 ~ 6.3`，明文字符串/普通数据在 `3.0 ~ 5.0`；一旦某个区段熵值飙到 **`7.2` 以上**，几乎可以拍板里面装着压缩壳（如 UPX）或高强度加密数据！

---

## 一、`01_upx_z3`：UPX 加壳原理与 Z3 位向量精确建模

### 1.1 先体检 PE：一眼认出 UPX 压缩壳

先随手跑一下程序摸摸脾气：输入 `123` 回显 `wrong length`，输入 20 个 `A` 变成 `nope`，说明合法输入长度锁死在 **20 字节**

再看一眼加壳版 `01_upx_z3.exe`（9,768 字节）与 `upx -d` 脱壳后的 `01_plain.exe`（18,472 字节）的 PE 体检对比，加壳的秘密瞬间摊在阳光下：

| 对比项 | 加壳态 `01_upx_z3.exe` | 脱壳态 `01_plain.exe` |
| --- | --- | --- |
| **文件大小 / 区段数** | 9,768 B / 仅 3 个区段 | 18,472 B / 恢复全部 10 个标准区段 |
| **核心区段与权限** | `UPX0`（`VA=0x1000`, `VSize=0xB000`, **`RawSize=0`**, `RWX`, 熵 `0.00`） `UPX1`（`VA=0xC000`, `RawSize=0x1A00`, `RWX`, **熵 `7.70`**） | `.text`（`R-X`, 熵 `5.92`）、`.rdata`（`R--`, 熵 `4.49`）、`.data`、`.idata` 等齐齐整整 |
| **入口点 `EntryPoint`** | **`0xD6C0`**（落在 `UPX1` 里的解压 stub） | **`0x1400`**（真正的 CRT 启动入口 OEP） |
| **导入表（`.idata`）** | `KERNEL32.DLL` 只剩 **`LoadLibraryA`、`GetProcAddress`、`VirtualProtect`、`ExitProcess`** 四个极简 API | 恢复完整 CRT 与系统函数列表 |

这就是 **UPX 压缩壳的运行机理**：打包时它把原程序的 `.text`/`.rdata`/`.data` 全压扁塞进高熵的 `UPX1`，再在前面留一块磁盘占 0 字节、内存占 `0xB000` 字节的空壳区段 `UPX0`；双击运行时，CPU 先跑进 `UPX1` 末尾的解压代码（Stub），把压缩数据解压还原到 `UPX0`，靠 `LoadLibraryA` + `GetProcAddress` 重建原程序的 IAT 导入表，再用 `VirtualProtect` 调好内存权限，最后一条远跳转直奔原程序入口 **OEP（Original Entry Point）**

标准 UPX 壳没有魔改标志位，直接脱壳即可：

```bash
upx -l 01_upx_z3.exe
upx -d -o 01_plain.exe 01_upx_z3.exe
```

### 1.2 实拆脱壳后的 `main` 汇编与 `.rdata` 常量

脱壳后的 `01_plain.exe` 保留了 `main` 符号（位于 `0x140002870`），先校验 `strlen == 0x14`（20 字节），接着用 `r9` 遍历输入、每次按小端拼出 1 个 32 位整数送进核心变换循环（`0x1400028da ~ 0x14000292e`）：

```asm
0x1400028da: lea   rbx, [rip + 0x176f]     ; rbx -> .rdata 0x140004050 (SALT[5])
0x1400028e1: lea   r11, [rip + 0x1748]     ; r11 -> .rdata 0x140004030 (TARGET[5])
...                                        ; 循环把连续 4 字节按小端拼进 edx
0x140002908: xor   edx, dword ptr [rbx+r10]; x ^= SALT[i]
0x14000290c: add   edx, 0x6d2b79f5         ; x += 0x6D2B79F5u (32 位模加)
0x140002912: rol   edx, 5                  ; x = ROL32(x, 5)
0x140002915: mov   eax, edx
0x140002917: shr   eax, 0xb                ; x >> 11 (无符号逻辑右移)
0x14000291a: xor   edx, eax                ; x ^= (x >> 11)
0x14000291c: cmp   dword ptr [r11+r10], edx; 与 TARGET[i] 逐项比对
0x140002920: jne   0x14000295a             ; 不等则输出 "nope"
```

还原成 C 伪代码清清爽爽：

```c
for (int i = 0; i < 5; i++) {
    uint32_t x = load32_le(key + 4 * i);
    x ^= SALT[i];
    x += 0x6D2B79F5u;
    x = (x << 5) | (x >> 27);
    x ^= x >> 11;
    if (x != TARGET[i]) reject();
}
```

### 1.3 从 C 位运算到 Z3 建模的三个铁律

虽然这段 `mix32` 只有 4 行（其实也能手写逆函数：`x ^= x >> 11; x ^= x >> 22` 就能逆掉最后一步 Xorshift），但本题就是为了练 **Z3 精确建模**，新手写 Z3 最容易踩三个坑：

1. **必须用 `BitVec(name, 32)`，绝不能用 `Int`**：C 的 `uint32_t` 加法会自动对 2322^{32}232 取模截断，`BitVec(32)` 天然带固定位宽回绕语义；用无限精度的 `Int` 会算出根本不回绕的假解甚至 `unsat`
2. **明确区分逻辑右移与算术右移**：在 Z3 Python API 里，对 `BitVec` 直接写 `>>` 是**有符号算术右移**（最高位为 1 时左边补 1！），对应 C 的 `uint32_t` 必须显式调用 **`LShR(x, 11)`**（Logical Shift Right，高位补 0）；循环左移直接用 `RotateLeft(x, 5)`
3. **小端序还原字节**：汇编里 `shl r8d, cl; or edx, r8d` 把 `key[4*i]` 放在最低 8 位、`key[4*i+3]` 放在最高 8 位，拿到解出来的 32 位整数后必须用 `.to_bytes(4, "little")` 还原成字节流

### 1.4 完整 EXP 与唯一解闭环验证

```python
#!/usr/bin/env python3
from z3 import BitVec, BitVecVal, Solver, LShR, RotateLeft, sat, unsat, Or

# 从 .rdata 0x140004050 与 0x140004030 按小端读出的 5 组 32 位常量
SALT   = [0x13579BDF, 0x2468ACE0, 0x0F1E2D3C, 0x89ABCDEF, 0x55AA33CC]
TARGET = [0xA67343A6, 0x90FC0FD2, 0xAD86B2FC, 0x7DE9C6A7, 0xC3A3C6A4]

def mix32(x, salt):
    x = x ^ BitVecVal(salt, 32)
    x = x + BitVecVal(0x6D2B79F5, 32)
    x = RotateLeft(x, 5)
    return x ^ LShR(x, 11)

w = [BitVec(f"w{i}", 32) for i in range(5)]
solver = Solver()
for i in range(5):
    solver.add(mix32(w[i], SALT[i]) == BitVecVal(TARGET[i], 32))

assert solver.check() == sat
model = solver.model()
key = b"".join(model[x].as_long().to_bytes(4, "little") for x in w)
print("key =", key.decode("ascii"))

# 加阻塞子句验证解是否唯一
solver.add(Or(*[x != model[x] for x in w]))
print("UNIQUE" if solver.check() == unsat else "MULTIPLE")
```

把解出的唯一答案喂回**原始未脱壳的 `01_upx_z3.exe`** 实测闭环：

```
key: ZYPC{Z3333_w1th_UPX}
accepted
```

---

## 二、`02_tea`：看破编译器“负常数优化”与错位 `sum += DELTA`

### 2.1 先查长度、结构与真实汇编证据

试跑发现短输入报 `wrong length`，48 个 `A` 报 `nope`——对照 `main`（`0x140002880`），`cmp rax, 0x30` 确认长度为 **48 字节**，外层按 8 字节步进切成 **6 个独立分组**（纯 ECB 模式，无 IV、分组间无链式依赖），算完后调用 `memcmp` 与 `.rdata` `0x140004040` 处的 48 字节内置密文比对

直接把内层加密轮的**真实反汇编**（`0x140002910 ~ 0x140002966`）摊开看，这里藏着三个极其珍贵的实战细节：

```asm
; edx = v0, ecx = v1, r10d = sum (初始 xor r10d, r10d -> 0)
0x140002910: mov   eax, ecx
0x140002912: mov   r11d, ecx
0x140002915: shl   eax, 4
0x140002918: shr   r11d, 5
0x14000291c: sub   r11d, 0x25b84d70   ; ← 暗坑1: 等价于 + 0xDA47B290 (KEY[1])!
0x140002923: add   eax, 0x6c1f83a5    ; KEY[0] = 0x6C1F83A5
0x140002928: xor   eax, r11d
0x14000292b: lea   r11d, [r10 + rcx]  ; v1 + old_sum
0x14000292f: add   r10d, 0x7f4a7c15   ; ← 核心魔改: sum += DELTA 夹在两半更新正中间!
0x140002936: xor   eax, r11d
0x140002939: add   edx, eax           ; v0 += F(v1, KEY[0], KEY[1], old_sum)

0x14000293b: mov   eax, edx
0x14000293d: mov   r11d, edx
0x140002940: shl   eax, 4
0x140002943: shr   r11d, 5
0x140002947: sub   r11d, 0x47c59f29   ; ← 暗坑2: 等价于 + 0xB83A60D7 (KEY[3])!
0x14000294e: add   eax, 0x1e5c9f34    ; KEY[2] = 0x1E5C9F34
0x140002953: xor   eax, r11d
0x140002956: lea   r11d, [rdx + r10]  ; new_v0 + new_sum
0x14000295a: xor   eax, r11d
0x14000295d: add   ecx, eax           ; v1 += F(new_v0, KEY[2], KEY[3], new_sum)
0x14000295f: cmp   r10d, 0xeefba1f8   ; ← 暗坑3: 编译器直接拿终值 (24 * DELTA) mod 2^32 当循环终点!
0x140002966: jne   0x140002910
```

亲手看真实汇编的好处瞬间就体现出来了——**足足抓到三处编译器优化细节**：

1. **两把密钥都被 GCC 编成了 `sub`**：在 32 位模 2322^{32}232 算术下，凡是最高位为 `1`（即 `>= 0x80000000`）的无符号加法常量，GCC 经常改写成减去它的二进制补码：
   - `- 0x25B84D70 ≡ + (0x100000000 - 0x25B84D70) = + 0xDA47B290`（`KEY[1]`）
   - `- 0x47C59F29 ≡ + (0x100000000 - 0x47C59F29) = + 0xB83A60D7`（`KEY[3]`）
     抄常量时如果直接把 `0x25B84D70` 当正加数填进模板，解一辈子都是乱码！
2. **循环计数器被编译器优化掉了**：源码明明写着 `for (r = 0; r < 24; r++)`，但 GCC 发现 `sum` 每轮固定加 `0x7F4A7C15`，干脆删掉计数器变量 `r`，直接比对 `sum == 0xEEFBA1F8`（算一下 `(0x7F4A7C15 * 24) & 0xFFFFFFFF`，分毫不差正是 `0xEEFBA1F8`！）——以后在逆向里看到循环直接拿 `sum` 跟一个神秘大常数比较，不用懵，拿它除以 `DELTA`（或在模 2322^{32}232 下数步长）立刻知道精确轮数！

### 2.2 为什么背标准 TEA 模板会解出一坨乱码？

标准 TEA 是在**轮首**做 `sum += DELTA`，然后用同一个 `sum` 先更新 `v0` 再更新 `v1`；而本题把 `sum += DELTA` **硬塞在了 `v0` 和 `v1` 两次更新的正中间**：

```
正向一轮严格状态转移:
  1) new_v0  = old_v0 + F(old_v1, KEY[0], KEY[1], old_sum)
  2) new_sum = old_sum + DELTA
  3) new_v1  = old_v1 + F(new_v0, KEY[2], KEY[3], new_sum)
```

要写无损逆函数，**别背模板，只按正向的严格倒序一步步撤销**：

1. 初始令 `summation = (DELTA * 24) & 0xFFFFFFFF`（即汇编里见到的 `0xEEFBA1F8`）
2. 先用当前 `new_sum` 撤销第 3 步：`v1 -= F(v0, KEY[2], KEY[3], summation)`，恢复出 `old_v1`
3. 再撤销第 2 步：`summation -= DELTA`，恢复出 `old_sum`
4. 最后用刚恢复好的 `old_v1` 和 `old_sum` 撤销第 1 步：`v0 -= F(v1, KEY[0], KEY[1], summation)`

### 2.3 完整 EXP 与实测验收

```python
#!/usr/bin/env python3
import struct

MASK   = 0xFFFFFFFF
DELTA  = 0x7F4A7C15
ROUNDS = 24
KEY    = [0x6C1F83A5, 0xDA47B290, 0x1E5C9F34, 0xB83A60D7]

# 从 .rdata 0x140004040 提取的 48 字节密文
TARGET = bytes.fromhex(
    "8b8155392f536122540cbd96a76131e4c007eb249570951d"
    "aa0fb0cc57f8aed0f4be13cc5f8c0cc4a31bbad7a29d6aab"
)

def F(v, ka, kb, summation):
    a = (((v << 4) & MASK) + ka) & MASK
    b = (v + summation) & MASK
    c = ((v >> 5) + kb) & MASK
    return a ^ b ^ c

def decrypt_block(v0, v1):
    summation = (DELTA * ROUNDS) & MASK
    for _ in range(ROUNDS):
        v1 = (v1 - F(v0, KEY[2], KEY[3], summation)) & MASK
        summation = (summation - DELTA) & MASK
        v0 = (v0 - F(v1, KEY[0], KEY[1], summation)) & MASK
    return v0, v1

buf = bytearray(TARGET)
for blk in range(6):
    v0, v1 = struct.unpack_from("<II", buf, 8 * blk)
    v0, v1 = decrypt_block(v0, v1)
    struct.pack_into("<II", buf, 8 * blk, v0, v1)

print(bytes(buf).decode("ascii"))
```

喂回原版 `02_tea.exe` 实测通过：

```
flag: ZYPC{Red_TEA_is_More_delicious_than_binghongcha}
accepted
```

---

## 三、`03_debug`：导入表侦察、反调试、DEP/W^X 与动静双破

### 3.1 未看代码先看表：`.idata` 与 `.rdata` 已经剧透全局

还没反汇编一行代码，前面 PE 体检里的两条异常指标就已经把整道题的老底亮出来了：

1. **`.idata` 导入表**：`KERNEL32.dll` 里整整齐齐摆着 **`IsDebuggerPresent`**（反调试）、**`VirtualAlloc`**（向系统申请虚拟内存页）、**`VirtualProtect`**（修改内存页的读写执行权限）、**`VirtualFree`**（释放内存）——标准“反调试 + 运行时自解密代码（SMC）”四件套！
2. **`.rdata` 信息熵高达 `6.07`**（对比 `02_tea.exe` 的 `4.51`），说明只读常量段里塞了一大块加密数据（后来实测发现正是 `0x140004040` 处长 991 字节的加密 VM 字节码）

### 3.2 底层前置知识：为什么程序要走 `VirtualAlloc` → 解密 → `VirtualProtect`？

给新生补两块极关键的 Windows 底层概念：

- **`IsDebuggerPresent` 怎么查你在调试它？**：Windows 为每个进程维护一个叫 **PEB（Process Environment Block，进程环境块）** 的用户态结构体，64 位下位于 `gs:[0x60]`；`IsDebuggerPresent()` 底层几乎就三行汇编——读 `PEB + 0x02` 处的 `BeingDebugged` 字节并返回，调试器附加进程时系统会把它置 `1`
- **DEP / NX 保护与 W^X 原则**：现代操作系统默认开启 **DEP（Data Execution Prevention，数据执行保护）**——数据区（栈、堆、`.data`）不可执行，代码段（`.text`）不可写，防止溢出直接跑 shellcode；因此程序想在运行时现场解密出一段机器码执行（SMC），规范流程就是经典的 **W^X（Write XOR Execute）**：
  1. `VirtualAlloc(NULL, 0x1D, MEM_COMMIT|MEM_RESERVE (0x3000), PAGE_READWRITE (0x04))` —— 先要一块**可写不可执行**的内存
  2. 把加密机器码拷进去并逐字节 `^= 0xA5` 解密
  3. `VirtualProtect(ptr, 0x1D, PAGE_EXECUTE_READ (0x20), &oldProt)` —— 翻面改成**可执行不可写**
  4. `call rbx` 直接把那块内存当函数调用执行！
- **Windows x64 调用约定（Microsoft x64 ABI）**：前四个整数/指针参数依次放在 **`RCX`、`RDX`、`R8`、`R9`**，返回值放在 **`RAX`**（注意和 Linux System V AMD64 的 `RDI, RSI, RDX, RCX` 不同，千万别背串！）

### 3.3 解法 A（出题预期主线）：绕过反调试 + `call rbx` 动调截胡

顺着 `0x140001550` 往下看：

```asm
0x140001550: call  qword ptr [rip + 0x6d42] ; IAT:IsDebuggerPresent
0x140001556: test  eax, eax
0x140001558: jne   0x1400015cf              ; 机器码 75 75 -> 跳去打印 "[-] debugger detected"
```

1. **绕过反调试**：调试器里把 `0x140001558` 的两字节 `75 75` Patch 成 `90 90`（NOP），或者单步到 `test eax, eax` 前手动把 `EAX` 改 `0`（也可在执行完 `test eax, eax` **之后**、`jnz` 之前翻转 `ZF` 标志位，别在 `test` 前翻以免被覆盖），直接放行；随后 `cmp rax, 0x21` 要求输入长度为 **33 字节**（随便输 33 个 `A` 即可进入下一步）
2. **定位 SMC 间接调用点 `0x140001720`**：

   ```asm
   0x140001710: lea  rdx, [rsp + 0x410]     ; 参数2 (RDX) = 运行期算出来的正确 expected!
   0x140001718: lea  rcx, [rsp + 0x440]     ; 参数1 (RCX) = 我们输入的 33 字节 buffer
   0x140001720: call rbx                    ; 调用刚解出来的 29 字节逐字节比较函数
   ```
3. **直读信息流**：在 `0x140001720`（`call rbx`）下断点跑到这里，直接去内存转储窗口查看 **`RDX`** 指向的 33 字节——程序自己辛辛苦苦解密并跑完 VM 算好的明文答案正乖乖躺在栈上：

   ```
   ZYPC{Running_to_slove_everything}
   ```

   如果想顺手验证参数角色，也可以在断点处改写寄存器令 **`RCX := RDX`** 再放行，比较函数自己比自己立刻输出 `accepted`

这道题最想教新生的就是**信息流思维**：当最终校验在调用点前已经把“用户输入”和“正确答案”并排递到寄存器里时，先看数据流截胡永远比埋头手撕上千字节解码器快十倍

---

### 3.4 解法 B（硬核彩蛋）：纯静态手撕 991 字节 LCG + 5 指令状态机 VM + 29 字节 SMC

当然，为了满足“我想彻底搞明白里面到底藏了什么”的好奇心，我这次把 `0x1400015ed ~ 0x140001826` 整段代码也**零运行、纯静态**完整拆了一遍，里面其实是一个非常工整的三层流水线：

1. **第 1 层：LCG 滚动流密码解 991 字节字节码**（`0x1400015ed ~ 0x14000163b`）
   - 源密文在 `.rdata` `0x140004040`，长度 `0x3DF = 991` 字节
   - 初始密钥 `k = 0xD7`，每解码 1 字节就按线性同余迭代一次密钥：
     `vm[i] = enc[i] ^ k`，`k = (k * 0x5D + 0x37) & 0xFF`
2. **第 2 层：5 指令小型状态机 VM 吐出 33 字节明文**（`0x14000163d ~ 0x140001826`）
   - 维护 32 位累加状态寄存器 `state`（初值 `0xA1B2C3D4`），依次执行 6 条极简指令：
     - `0xA1 <u32>`：`state ^= imm32`（5 字节）
     - `0xB2 <u32>`：`state = (state + imm32) & 0xFFFFFFFF`（5 字节）
     - `0xC3 <u8>`：`state = ROL32(state, shift)`（2 字节）
     - `0xD4 <u32>`：`state = (state * imm32) & 0xFFFFFFFF`（5 字节）
     - `0xE5 <shift:u8> <mask:u8>`：输出 1 字节 `((state >> shift) ^ mask) & 0xFF`（3 字节）
     - `0xFF`：停机（1 字节）
3. **第 3 层：29 字节内联 SMC 校验壳**（`0x140001693 ~ 0x1400016ea`）
   - 编译器甚至没把 29 字节放进 `.rdata`，而是直接拆成 4 条重叠的 `movabs` 立即数写入堆页并逐字节 `^= 0xA5`，反汇编解出的 29 字节机器码干净得像模板：

   ```asm
   +0x00: 31 c0             xor   eax, eax                  ; i = 0
   +0x02: 44 0f b6 04 01    movzx r8d, byte ptr [rcx + rax] ; input[i]
   +0x07: 44 38 04 02       cmp   byte ptr [rdx + rax], r8b ; 与 expected[i] 比较
   +0x0b: 75 0d             jne   +0x1a                     ; 不等返回 0
   +0x0d: ff c0             inc   eax                       ; i++
   +0x0f: 83 f8 21          cmp   eax, 0x21                 ; 比满 33 字节
   +0x12: 75 ee             jne   +0x02
   +0x14: b8 01 00 00 00    mov   eax, 1                    ; 全部匹配返回 1
   +0x19: c3                ret
   +0x1a: 31 c0             xor   eax, eax                  ; 返回 0
   +0x1c: c3                ret
   ```

纯静态一键还原 `03_debug.exe` 的 Python 脚本（无需调试器，直接读原二进制解出答案）：

```python
import pefile, struct

pe = pefile.PE("03_debug.exe")
enc_vm = pe.get_data(0x4040, 0x3DF)  # .rdata RVA 0x4040

# 1. LCG 滚动解密 VM 字节码
k, vm = 0xD7, bytearray()
for b in enc_vm:
    vm.append(b ^ k)
    k = (k * 0x5D + 0x37) & 0xFF

# 2. 解释执行 5 指令状态机 VM
rol32 = lambda v, s: (((v << (s & 31)) | (v >> (32 - (s & 31)))) & 0xFFFFFFFF) if (s & 31) else v
state, pc, out = 0xA1B2C3D4, 0, bytearray()
while pc <= 0x3DE and len(out) < 33:
    op = vm[pc]
    if op == 0xA1:
        state ^= struct.unpack_from("<I", vm, pc + 1)[0]; pc += 5
    elif op == 0xB2:
        state = (state + struct.unpack_from("<I", vm, pc + 1)[0]) & 0xFFFFFFFF; pc += 5
    elif op == 0xC3:
        state = rol32(state, vm[pc + 1]); pc += 2
    elif op == 0xD4:
        state = (state * struct.unpack_from("<I", vm, pc + 1)[0]) & 0xFFFFFFFF; pc += 5
    elif op == 0xE5:
        out.append(((state >> (vm[pc + 1] & 31)) ^ vm[pc + 2]) & 0xFF); pc += 3
    elif op == 0xFF:
        break

print(out.decode("ascii"))  # ZYPC{Running_to_slove_everything}
```

最后切记去掉调试器里的一切临时 Patch，直接把答案喂给未改动的原始 `03_debug.exe` 完成闭环验证：

```
flag: ZYPC{Running_to_slove_everything}
accepted
```

---

把二面三题从 PE 区段表、UPX 脱壳、GCC 模减法优化一路拆到 `03_debug` 的动静双解之后，你会发现所谓“进阶逆向”并没有什么玄学黑魔法：

- 看见高熵 `UPX1` 和 4 个极简导入 API，就知道先脱壳再找 OEP
- 看见 `sub` 一个大常数，就能在脑子里顺手取 32 位补码变回真正的密钥
- 看见 `IsDebuggerPresent` 配上 `VirtualAlloc` + `VirtualProtect`，就知道既有顺着 `RDX` 一秒截胡的动调捷径，也有把 LCG + VM 逐指令拆干净的静态硬功夫

两手都会，上场才真正心里有底

[← PREV · 同目录上一篇

ZYPC-SEC 2026 一面官解](/posts/wp-2026-09-lab-first-interview)[NEXT →

逆向速查：机器码与 ASCII 表](/posts/appendix-reverse-cheatsheet-ascii-opcodes)

## >_RELATED NOTES

[招新与命题官解09-18

ZYPC×ADCTF 新生赛 RE & Mobile

#Writeup#Reverse](/posts/wp-2026-freshman-reverse-mobile "ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解")[比赛与刷题 WP12-30

长城杯 2026 RE 题解

#Writeup#Reverse](/posts/wp-2026-12-ccb-ciscn-prelim-reverse "2026 长城杯初赛 Reverse 题解：七道逆向与一扇差点推开的迷宫门")[招新与命题官解09-18

ZYPC×ADCTF 新生赛 Misc & 音频

#Writeup#出题](/posts/wp-2026-freshman-misc-audio "ZYPC × ADCTF 2026 新生赛 Misc 与音频隐写官解与格式讲解")

## >_COMMENTS
