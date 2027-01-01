---
title: C++ 反汇编笔记（中）：变量作用域、数组寻址、结构体对齐与 x64 调用约定
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/cpp-assembly-scope-arrays-structs-x64
published_at: '2026-07-18'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags: []
summary: 承接上篇栈帧与 x86 调用约定，继续沿着内存形状拆解 C++ 逆向高频核心：四类变量驻留区与局部 static 隐藏标记位、一维/二维数组寻址还原、结构体字节对齐与 padding、联合体，以及 Windows/Linux
  x64 寄存器传参
license: 版权归原作者所有
content_hash: sha256:4feb06c6452297feecdec41fff4d4d6012ea6158268650db2422b8f713f3c276
---

> **原文标题**：C++ 反汇编笔记（中）：变量作用域、数组寻址、结构体对齐与 x64 调用约定
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/cpp-assembly-scope-arrays-structs-x64>
> **发布日期**：2026-07-18 ｜ **归档日期**：2027-01-01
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

- [一、变量在内存里的四个家：作用域与生存期](#一变量在内存里的四个家作用域与生存期)
- [1.1 最有意思的特例：局部 static 静态变量](#11-最有意思的特例局部-static-静态变量)
- [二、数组在内存里的真实形状与寻址公式](#二数组在内存里的真实形状与寻址公式)
- [2.1 一维数组与 SIB 比例变址](#21-一维数组与-sib-比例变址)
- [2.2 二维数组根本不是“二维的”](#22-二维数组根本不是二维的)
- [2.3 指针数组 vs 数组指针](#23-指针数组-vs-数组指针)
- [三、结构体偏移、字节对齐与联合体](#三结构体偏移字节对齐与联合体)
- [3.1 为什么 sizeof 总是比你想的大？](#31-为什么-sizeof-总是比你想的大)
- [3.2 联合体 union](#32-联合体-union)
- [四、跨入 64 位世界：Windows x64 与 Linux x64 调用约定](#四跨入-64-位世界windows-x64-与-linux-x64-调用约定)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)

CTF 安全笔记 / 逆向体系·2026-07-18·约 12 分钟阅读

承接上篇栈帧与 x86 调用约定，继续沿着内存形状拆解 C++ 逆向高频核心：四类变量驻留区与局部 static 隐藏标记位、一维/二维数组寻址还原、结构体字节对齐与 padding、联合体，以及 Windows/Linux x64 寄存器传参

[#Reverse](/posts?tag=Reverse)[#C++](/posts?tag=C%2B%2B)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)

上一篇把基础数据类型、流程控制和 x86 函数栈帧捋完了，紧接着看真实 CTF 和工程里的 C/C++ 二进制，马上就会撞上第二波高频难题：

- 同样是函数里定义的变量，为什么有的在 `[ebp-8]`，有的却突然跳到 `.data` 段还多了个神秘的 `test byte ptr [flag], 1`？
- IDA 里一串 `[ebp + eax*4 - 28h]` 或先左移 4 位（乘 16）再加 `j * 4` 的地址运算，怎么一眼还原出数组维度和结构体字段？
- 换成 64 位程序之后，`push` 传参全不见了，`RCX`、`RDX`、`R8`、`R9` 到底谁对应第几个参数？

这篇继续按老习惯，**先在脑子里把内存形状画明白，再回头对汇编**

---

## 一、变量在内存里的四个家：作用域与生存期

高级语言把变量分成全局、局部、静态、堆动态四大类，但落到可执行文件与进程地址空间里，本质只是**住在不同内存区域、走不同寻址方式**的区别：

| 变量类型 | 内存住址 | 反汇编寻址特征 | 生存期 |
| --- | --- | --- | --- |
| **全局变量（已初始化）** | `.data` 段 | 固定绝对地址或 RIP 相对地址（如 `dword_403010`） | 整个进程期间 |
| **全局变量（未初始化/全 0）** | `.bss` 段（不占磁盘体积） | 固定全局地址，启动时由系统清零 | 整个进程期间 |
| **普通局部变量** | 当前函数栈帧 | `[ebp - 偏移]` 或 `[esp + 偏移]` | 随函数栈帧生灭 |
| **堆变量（`new` / `malloc`）** | 进程堆（Heap） | 先 `call malloc/operator new`，再把 `eax`/`rax` 返回的地址存进局部指针，之后间接解引用 | 直到 `free` / `delete` |

### 1.1 最有意思的特例：局部 `static` 静态变量

刚看反汇编时很容易被函数里的 `static int x = init_val();` 晃到眼——它明明写在函数大括号里面，怎么没住进栈帧，反而跑到全局 `.data`/`.bss` 里去了？

而且如果是运行期才赋值的局部静态变量，编译器还会悄悄在旁边多塞一个**隐藏的初始化标志位（Guard Flag）**，编译出来的汇编骨架长这样：

```asm
mov  eax, dword ptr [g_init_flag]
and  eax, 1
jne  short already_inited      ; 标志位为 1 说明早就初始化过，直接跳过！
or   dword ptr [g_init_flag], 1
call init_val                  ; 只在首次调用函数时执行一次
mov  dword ptr [g_static_x], eax
already_inited:
mov  eax, dword ptr [g_static_x]
```

记住这个指纹：以后在函数开头看到**读一个全局字节/双字 → `test ..., 1` → 没置位就初始化并置 1 → 已置位就跳过**，不用怀疑，源码里十有八九是个局部 `static` 变量（在现代 C++11 线程安全静态初始化下还会包一层锁或 `_Init_thread_header` / `__cxa_guard_acquire`）

---

## 二、数组在内存里的真实形状与寻址公式

### 2.1 一维数组与 SIB 比例变址

数组在内存里就是**一块紧挨着铺开的连续同类型空间**，没有表头、没有越界保护，数组名本身退化为首元素地址

访问 `arr[i]` 的地址公式极其朴素：

```
&arr[i] = 数组首地址 + i * sizeof(元素类型)
```

x86 指令集专门给数组设计了 **SIB（Scale-Index-Base）比例变址寻址**，支持乘数 `1 / 2 / 4 / 8`，正好对应 `char`、`short`、`int`、`double`：

```asm
mov eax, [ebp-4]               ; eax = 下标 i
mov edx, [ebp + eax*4 - 28h]   ; 读取局部 int arr[i]（首地址 ebp-28h，步长 4）
```

在反汇编里一旦看到 **`[基址 + 寄存器 * 4 + 常量]`**，第一反应就是“这里在按 `int` / 32 位指针数组做下标索引”

### 2.2 二维数组根本不是“二维的”

内存本质上是一条从低到高的一维长廊，所以 C/C++ 的二维数组 `int a[3][4]` 在内存里是**按行优先（Row-Major）彻底铺平的 12 个连续 `int`**：

```
内存低 -> 高：
[ a[0][0] a[0][1] a[0][2] a[0][3] | a[1][0] a[1][1] a[1][2] a[1][3] | a[2][0] a[2][1] a[2][2] a[2][3] ]
  <-------- 第 0 行 (16B) -------->  <-------- 第 1 行 (16B) -------->  <-------- 第 2 行 (16B) -------->
```

因此定位 `a[i][j]` 的真实地址计算式是：

```
&a[i][j] = base + (i * 列数 N + j) * sizeof(T)
         = base + i * (N * sizeof(T)) + j * sizeof(T)
```

这个公式在逆向迷宫题和矩阵加密题里简直是神器！比如你看到一段汇编对行下标 `i` 先左移 4 位（`shl eax, 4`，即乘 16），再加上 `j * 4`，就立刻能反推出：**元素宽度 4 字节（`int`），每行总宽 16 字节，所以每行固定有 `16 / 4 = 4` 列！**

### 2.3 指针数组 vs 数组指针

逆向里偶尔会撞见这两兄弟，把内存形状画开就永远不会混：

- **指针数组 `char *names[3]`**：本质是**数组**，里面连续存着 3 个指针（32 位下占 12 字节），每个元素再各自指向分散在 `.rdata` 里的字符串——汇编里需要**两次解引用**（先从数组取地址，再按地址取字符）
- **数组指针 `int (*p)[4]`**：本质是**单个指针**（32 位下只占 4 字节），它指向一个包含 4 个 `int` 的整行，所以 `p + 1` 地址直接往前跨 **16 字节**

---

## 三、结构体偏移、字节对齐与联合体

### 3.1 为什么 `sizeof` 总是比你想的大？

把不同类型打包进一个 `struct`，很多新手顺手把各字段字节数一加就当成总大小，结果一跑 `sizeof` 直接傻眼：

```cpp
struct Node {
    char  a;   // 1 字节
    int   b;   // 4 字节
    short c;   // 2 字节
};
// sizeof(Node) 不是 1 + 4 + 2 = 7，而是 12！
```

为什么平白多出 5 个字节？因为 CPU 硬件按字长对齐读内存最快（非对齐读在部分架构上甚至要读两次再拼接，或者直接触发异常），于是编译器默认遵守两条**内存对齐规则**（以默认对齐值 `pack = 8` 为例）：

1. **成员偏移对齐**：每个成员相对于结构体开头的偏移，必须是 `min(该成员大小, pack)` 的整数倍——放不下就塞填充字节（Padding）跳过
2. **整体大小对齐**：结构体最终总大小，必须是 `min(最大成员大小, pack)` 的整数倍——末尾不够就继续补填充字节（保证结构体数组里下一个元素的首地址依然对齐）

把 `Node` 在内存里的真实 12 字节网格画出来，一眼就记牢：

```
偏移:  0     1     2     3     4     5     6     7     8     9    10    11
    +-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
    |  a  | pad | pad | pad |         b (int)       |   c (short) | pad | pad |
    +-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
     +0                      +4                      +8                      (总 12B)
```

> 实战补充：写网络协议头、PE/ELF 文件头或者逆向自定义二进制格式时，经常会见到 **`#pragma pack(1)`**（或 GCC `__attribute__((packed))`），它强制关闭填充让所有字段严丝合缝挨着排，这时候上面那个 `Node` 就真的是 7 字节

在 IDA 里逆向还原结构体其实特别爽：只要盯住同一个基址指针（比如 `esi`）后面反复出现的固定偏移 `[esi+0]`（1B）、`[esi+4]`（4B）、`[esi+8]`（2B），打开 `Structures` 窗口建好字段再按 `T` 绑定，满屏丑陋的偏移加减瞬间就会变成 `node->b`、`node->c`

### 3.2 联合体 `union`

`union` 和 `struct` 刚好相反：**所有成员从同一个偏移 `+0` 重叠起步，共享同一块内存**，整体大小取最大成员的大小（再按最大对齐要求向上取整）

逆向里常见 `union` 用来省空间，或者用来做**类型双关**——比如同一个 4 字节块，写进去时当 `float`，读出来按位运算时当 `uint32_t`（经典浮点快速平方根倒数算法里就是这么玩的）

---

## 四、跨入 64 位世界：Windows x64 与 Linux x64 调用约定

上篇讲完 x86 下 `__cdecl` / `__stdcall` / `__fastcall` 三国演义之后，一打开 64 位程序（比如现在越来越多的新赛题都是 x64 PE 或 ELF）就会发现画风突变：**调用前那一排 `push` 全消失了，取而代之的是往一堆寄存器里塞值**

因为 x64 寄存器一口气翻倍到 16 个通用寄存器，微软干脆废掉了过去混乱的多套调用约定，统一成唯一的 **Windows x64 调用约定（Microsoft x64 ABI）**：

- **前 4 个参数按位置共享槽位**：第 1~4 个槽位分别是整数/指针用 **`RCX`、`RDX`、`R8`、`R9`**，浮点用 **`XMM0`、`XMM1`、`XMM2`、`XMM3`**——混传时按**参数序号**一一对应而不是各自独立计数（例如 `(int, double, int)` 实际落在 `RCX, XMM1, R8`）
- **第 5 个及以后的参数**：按从右到左压栈（调用前在 `[RSP+20h]`、`[RSP+28h]`……；进入被调函数压入返回地址后，被调方看到第 5 个参数在 **`[RSP+28h]`**）
- **返回值**：整数/指针放 `RAX`，浮点放 `XMM0`
- **两个必须记住的栈规矩**：
  1. **Shadow Space（32 字节影子空间）**：哪怕函数只有 1 个甚至 0 个参数，调用方在 `call` 之前也必须在栈顶预留 `0x20`（32）字节空间（用来给被调函数必要时把 `RCX/RDX/R8/R9` 顺手刷回栈上，所以你会经常见到函数开头 `sub rsp, 28h`）
  2. **16 字节栈对齐**：执行 `call` 之前 `RSP` 必须是 16 的倍数

拿一个最直观的逆向例子感受一下——假设某程序动态解出目标串后，要调用：

```c
check(input, expected);
```

在调试器里断在 `call check` 的那一刻，根本不用翻栈，直接扫一眼寄存器窗口就能把参数截胡：

```
RCX = input    的内存地址（第 1 个参数）
RDX = expected 的内存地址（第 2 个参数）
```

顺手把 **Windows x64** 和 **Linux / macOS（System V AMD64 ABI）** 的前几个传参寄存器放一张表并排对比，以后 PE 和 ELF 切着做题就不会串台：

| 平台 ABI | 第 1~6 个整数/指针参数寄存器 | 浮点参数 | 栈预留区 |
| --- | --- | --- | --- |
| **Windows x64** | `RCX`, `RDX`, `R8`, `R9`（第 5 个起走栈） | `XMM0 ~ XMM3` | 需要 32B Shadow Space |
| **Linux / System V x64** | `RDI`, `RSI`, `RDX`, `RCX`, `R8`, `R9`（第 7 个起走栈） | `XMM0 ~ XMM7` | 无 Shadow Space（叶子函数可用红区 128B） |

到这一步，C 语言层面几乎所有的数据和函数骨架都已经在内存里完全透明了；接下来三部曲的最后一篇，就是 C++ 真正区别于 C 的灵魂——**对象内存布局、`this` 指针、构造与析构顺序，以及逆向里最核心的虚表（vtable）和多态调用**

[← PREV · 同目录上一篇

C++ 反汇编笔记（上）](/posts/cpp-assembly-data-types-and-memory)[同目录下一篇 · NEXT →

C++ 反汇编（下）：对象与虚表](/posts/cpp-assembly-oop-this-vtable)

## >_RELATED NOTES

[逆向体系04-10

学完汇编重看调试器与断点策略

#Reverse#汇编](/posts/relearning-debugger-after-assembly "学完了汇编，觉得得重新认识一下调试器：寄存器、常用指令与三类断点怎么选")[逆向体系04-06

王爽《汇编语言》内存形状与主线

#Reverse#汇编](/posts/wangshuang-asm-memory-shape-and-core "先把内存的形状立起来：王爽《汇编语言》整书主线与底层速查笔记")[逆向体系03-26

王爽汇编（三）：中断、端口与定址表

#Reverse#汇编](/posts/wangshuang-asm-part3-interrupts-ports-bios "王爽《汇编语言》笔记（三）：中断向量表、端口 CMOS、外中断与直接定址表")

## >_COMMENTS
