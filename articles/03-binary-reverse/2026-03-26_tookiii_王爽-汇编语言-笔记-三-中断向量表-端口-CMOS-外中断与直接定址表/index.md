---
title: 王爽《汇编语言》笔记（三）：中断向量表、端口 CMOS、外中断与直接定址表
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/wangshuang-asm-part3-interrupts-ports-bios
published_at: '2026-03-26'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 王爽《汇编语言》第 12~17 章及课程设计整理：把内中断、int 软中断与 int 9 外中断统一放进“中断向量表 + 栈上下文”视角，理清 in/out 端口与 CMOS、直接定址表驱动思想以及 BIOS 读盘与 0:7C00
  引导
license: 版权归原作者所有
content_hash: sha256:586c1c8a19d0d20e1d97e33a1af4f7332103334c14636908488f340caac8ffb9
---

> **原文标题**：王爽《汇编语言》笔记（三）：中断向量表、端口 CMOS、外中断与直接定址表
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/wangshuang-asm-part3-interrupts-ports-bios>
> **发布日期**：2026-03-26 ｜ **归档日期**：2027-01-02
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

>_📑 本篇目录 (9)▸

- [一、内中断与中断向量表：硬件级控制流劫持（第 12 章）](#一内中断与中断向量表硬件级控制流劫持第-12-章)
- [1.1 中断向量表的内存形状](#11-中断向量表的内存形状)
- [1.2 硬件自动完成的中断过程与 iret](#12-硬件自动完成的中断过程与-iret)
- [1.3 单步中断与 SS 原子保护的小秘密](#13-单步中断与-ss-原子保护的小秘密)
- [二、int 指令：从异常处理到系统 API 调用门（第 13 章）](#二int-指令从异常处理到系统-api-调用门第-13-章)
- [三、端口 I/O 与 CMOS RAM：不走内存的硬件通道（第 14 章）](#三端口-io-与-cmos-ram不走内存的硬件通道第-14-章)
- [四、外中断与键盘 Hook 原理（第 15 章）](#四外中断与键盘-hook-原理第-15-章)
- [五、直接定址表：用“查表”消灭满屏 if-else（第 16 章）](#五直接定址表用查表消灭满屏-if-else第-16-章)
- [六、BIOS 键盘/磁盘服务与 0:7C00 启动视角（第 17 章 & 课程设计）](#六bios-键盘磁盘服务与-07c00-启动视角第-17-章--课程设计)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)

CTF 安全笔记 / 逆向体系·2026-03-26·约 10 分钟阅读

王爽《汇编语言》第 12~17 章及课程设计整理：把内中断、int 软中断与 int 9 外中断统一放进“中断向量表 + 栈上下文”视角，理清 in/out 端口与 CMOS、直接定址表驱动思想以及 BIOS 读盘与 0:7C00 引导

[#Reverse](/posts?tag=Reverse)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)

啃到王爽后半本（第 12~17 章），视角突然从“CPU 自己算内存里的数据”猛地拉大到了**“CPU 怎么和整台计算机的异常、外设、BIOS 与磁盘对话”**

这一大块看起来名目很多——内中断、软中断 `int`、端口 `in/out`、外中断 `int 9`、直接定址表、BIOS 磁盘引导——其实串起来只有两条主线：**一条是“中断 = 硬件帮你走查表的超级 `call`”，另一条是“端口 + 表驱动 = CPU 与外设交互和分发控制流的方式”**

---

## 一、内中断与中断向量表：硬件级控制流劫持（第 12 章）

### 1.1 中断向量表的内存形状

当 CPU 内部遇到特殊事件（除法溢出、单步陷阱 `TF=1`、`into` 溢出或 `int n` 软中断）时，它会强行暂停手头的工作，去内存最底端的**中断向量表**查对应的处理程序入口

在 8086 实模式下，中断向量表死死钉在内存 **`0000:0000 ~ 0000:03FF`**（共 1024 字节，放 256 个表项，每项占 4 字节）：

```
中断类型码 N 对应的表项位置：
  偏移地址（IP）= 0000 : (N * 4)        占 2 字节（低字）
  段地址  （CS）= 0000 : (N * 4 + 2)    占 2 字节（高字）
```

比如 0 号除法错误中断，入口偏移放在 `0000:0000`，段地址放在 `0000:0002`

### 1.2 硬件自动完成的中断过程与 `iret`

响应中断时，CPU 硬件会一口气自动做完五件事（跟 `call far` 很像，但多存了一整个标志寄存器！）：

1. 取得中断类型码 `N`
2. **`pushf`**（保存当前标志寄存器）
3. 把 **`TF = 0`、`IF = 0`**（防止进中断处理程序瞬间又被单步或外中断打断套娃）
4. **`push CS`**，再 **`push IP`**（保存返回地址）
5. 从 `0000:(N*4)` 读出新的 `IP`，从 `0000:(N*4+2)` 读出新的 `CS`，跳过去执行

所以中断处理程序结尾**绝对不能用 `ret` 或 `retf`，必须用 `iret`**——因为 `iret` 等价于连续执行 `pop IP` → `pop CS` → `popf`，把三样上下文严丝合缝全还回去

### 1.3 单步中断与 `SS` 原子保护的小秘密

- **单步中断（类型码 1）**：只要标志位 `TF = 1`，CPU 每执行完一条指令就自动引发 1 号中断——这就是 Debug 和后来各种调试器“按 `F7`/`F8` 单步跟踪”的硬件根基！而且为什么前面第 3 步进入中断前要自动把 `TF` 清零？就是怕执行中断例程自己的第一条指令时又触发单步中断死循环
- **修改 `SS` 后的中断屏蔽**：写栈初始化 `mov ss, ax; mov sp, 16` 时，CPU 硬件专门规定执行完修改 `SS` 的指令后**紧接着那一条指令期间不响应中断**，防止 `SS` 刚改完、`SP` 还没来得及改时突然来个中断压栈把未知内存踩炸

---

## 二、`int` 指令：从异常处理到系统 API 调用门（第 13 章）

第 12 章的中断是“出事了被迫跳”，第 13 章的 **`int n`** 则是“程序自己主动拉响 `n` 号中断”——走的是完全同一套查向量表、三连压栈、`iret` 返回的机制

于是操作系统和主板厂商立刻想到一个天才用法：**把常用底层服务全做成中断例程挂进向量表，应用程序只要约定好中断号 + 功能号（常放 `AH`）+ 参数寄存器，敲一条 `int` 就能调系统服务！**

- **BIOS 中断**（偏硬件底层）：如 `int 10h` 屏幕显示、`int 16h` 键盘读取、`int 13h` 磁盘读写
- **DOS 中断**（偏操作系统服务）：最眼熟的就是 `int 21h`，比如每次程序结尾必写的退出指令：

```asm
mov ah, 4ch      ; 功能号 4Ch：结束程序
mov al, 0        ; 返回码 0
int 21h          ; 呼唤 DOS 系统服务
```

逆向老式 DOS 程序或实模式固件时，看到 `int 21h` / `int 10h` / `int 16h` 就相当于现代 PE 程序里看到 `call WriteFile` / `call ExitProcess`——本质全是对系统 API 的调用门（后来 Linux x86 的 `int 0x80` 系统调用也是这一脉直接传下来的！）

---

## 三、端口 I/O 与 CMOS RAM：不走内存的硬件通道（第 14 章）

CPU 跟外部硬件芯片打交道，不全是靠内存地址空间映射，另一条独立通道叫**端口（Port，地址范围 `0 ~ 65535`）**

读写端口不能用 `mov`，必须用专门的 **`in`** 和 **`out`** 指令，而且寄存器管得很死：**数据只能走 `AL`（8 位）或 `AX`（16 位），端口号超过 `255` 时必须先放进 `DX` 再写 `in al, dx`**

书里拿主板上的 **CMOS RAM 芯片**做实操演示（里面存着实时时钟年月日时分秒，采用 BCD 码——高 4 位存十位数字，低 4 位存个位数字）：

```asm
; 读取 CMOS 8 号单元（月份）
mov al, 8
out 70h, al      ; 70h 是地址端口：告诉 CMOS 我要选 8 号单元
in  al, 71h      ; 71h 是数据端口：把 8 号单元里的 BCD 字节读出来

; 用逻辑移位把 BCD 拆成十位和个位 ASCII
mov ah, al
mov cl, 4
shr ah, cl       ; ah = 高 4 位（十位）
and al, 00001111b; al = 低 4 位（个位）
add ah, 30h
add al, 30h
```

顺手就把 **`shl` / `shr`** 逻辑移位也吃透了：移动 1 位可以直接写 `shr al, 1`，移动大于 1 位在 8086 里必须先把位数放进 `CL` 再写 `shr ah, cl`，移出去的最后一位会自动落进进位标志 `CF`

---

## 四、外中断与键盘 Hook 原理（第 15 章）

内中断和 `int` 都是 CPU 自己触发的，但键盘按键、时钟滴答、磁盘读写完成随时可能发生——CPU 总不能傻蹲在循环里一直问键盘“你按了没”，这就需要**外中断**异步通知

外中断分两类：**可屏蔽中断**（受标志位 `IF` 控制，`cli` 关中断、`sti` 开中断，绝大多数外设如键盘走这条）和**不可屏蔽中断（NMI）**（给掉电、严重硬件故障保命用的，关不掉）

按下键盘一个键，在底层其实走完了一整条接力链：

```
按下/松开按键 -> 键盘芯片产生扫描码（通码/断码） -> 送入 60h 端口
  -> 触发可屏蔽外中断 int 9 -> BIOS 的 int 9 例程读取 60h 端口
  -> 普通字符转成 ASCII 塞进键盘缓冲区 / Shift、Ctrl 等更新状态字节
```

最有趣的是书里教的**安装自定义 `int 9` 例程**（其实这就是最原始的 **Hook 钩子技术**！）：

1. 先把原本 `0000:(9*4)` 里的 BIOS 原版 `int 9` 入口地址存下来备份
2. 把中断向量表 `int 9` 改指向我们自己写的新例程（改向量表期间记得先 `cli` 关中断，改完两个字再 `sti`，防止改了一半突然来按键直接跳飞！）
3. 新例程先模拟一次 `int` 动作（`pushf` + 模拟 `call dword ptr 原入口`）让原版 BIOS 正常处理按键，再顺手夹带自己的逻辑（比如按下某键改变屏幕颜色），最后 `iret` 返回

学会这个套路之后，再看后面 Windows 里的 IAT Hook、Inline Hook、键盘记录器，瞬间觉得不过是换了层皮的老熟人

---

## 五、直接定址表：用“查表”消灭满屏 `if-else`（第 16 章）

第 16 章讲的是一个贯穿整个程序设计、同时在逆向里出现频率极高的核心思想——**数据驱动查表**

1. **带长度的数据标号**：在数据段里写 `a db 1,2,3`（不加冒号），汇编器不仅记住它的偏移地址，还顺带记住了它的单元长度，可以直接当数组下标 `a[si]` 写
2. **数据直接定址表**：比如把数字 `0~15` 转成十六进制字符 `'0'~'F'`，不用写一堆分支判断，直接铺一张 16 字节的表按值偏移直取：

```asm
table db '0123456789ABCDEF'

mov bx, offset table
mov al, 0Ah
mov ah, 0
add bx, ax
mov al, [bx]      ; 直接拿到 'A'
```

3. **程序入口地址直接定址表**：把表里存的字符换成各个子程序的偏移地址（`table dw sub1, sub2, sub3, sub4`），根据功能号乘 2 直接 `call word ptr table[bx]`——**这其实就是 C 语言 `switch` 跳转表、C++ 虚函数表和 VM 字节码分发器最朴素的雏形！**

---

## 六、BIOS 键盘/磁盘服务与 `0:7C00` 启动视角（第 17 章 & 课程设计）

最后一章和课程设计 2，把前面 16 章零散的零件全部拼成了一台真正能自己启动、读盘、交互的裸机小程序：

- **`int 16h`（`ah=0`）**：不用自己碰 `60h` 端口和扫描码，直接从 BIOS 维护的环形键盘缓冲区里阻塞读出下一个按键（`AH` 放扫描码，`AL` 放 ASCII 码）
- **`int 13h` 软盘扇区读写**：按 CHS（柱面 `CH`、扇区 `CL`——**注意扇区号从 1 开始不是 0！**、磁头 `DH`、驱动器号 `DL`）把指定扇区读入或写出 `ES:BX` 指向的内存缓冲区，结束后通过检查 `CF` 判断读写是否成功
- **开机第一站 `0000:7C00`**：电脑通电自检后，BIOS 调用 `int 19h` 把引导盘 0 面 0 道 1 扇区的 512 字节装进内存 **`0000:7C00`** 并跳过去执行——今后哪怕碰上 MBR 引导扇区分析、Bootloader 逆向或者操作系统实验，只要看到 `0x7C00` 这个魔法地址就能一眼认出老朋友

把王爽整本书从第 1 章啃到第 17 章，最大的收获绝不是背住了多少条 8086 实模式指令，而是脑子里彻底立起了一台“透明电脑”：内存怎么分段、字节怎么排布、栈怎么配合 `call/int` 上下伸缩、标志位怎么驱动分支、硬件怎么靠端口和向量表和 CPU 握手——带着这张底图再去学 32/64 位调试器、壳、反调试和 C++ 反汇编，心里终于稳得一批

[← PREV · 同目录上一篇

王爽汇编（二）：寻址、调用与标志位](/posts/wangshuang-asm-part2-addressing-jmp-call-flags)[同目录下一篇 · NEXT →

学完汇编重看调试器与断点策略](/posts/relearning-debugger-after-assembly)

## >_RELATED NOTES

[逆向体系07-29

C++ 反汇编（下）：对象与虚表

#Reverse#汇编](/posts/cpp-assembly-oop-this-vtable "C++ 反汇编笔记（下）：对象内存布局、this 指针、构造析构与虚表")[逆向体系07-18

C++ 反汇编（中）：数组、结构体与 x64

#Reverse#汇编](/posts/cpp-assembly-scope-arrays-structs-x64 "C++ 反汇编笔记（中）：变量作用域、数组寻址、结构体对齐与 x64 调用约定")[逆向体系07-11

C++ 反汇编笔记（上）

#Reverse#汇编](/posts/cpp-assembly-data-types-and-memory "C++ 反汇编笔记（上）：数据类型、启动函数、流程控制与栈帧")

## >_COMMENTS
