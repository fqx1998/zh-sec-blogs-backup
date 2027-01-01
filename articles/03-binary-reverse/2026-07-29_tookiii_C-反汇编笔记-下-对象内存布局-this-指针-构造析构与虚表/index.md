---
title: C++ 反汇编笔记（下）：对象内存布局、this 指针、构造析构与虚表
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/cpp-assembly-oop-this-vtable
published_at: '2026-07-29'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags: []
summary: C++ 面向对象落到底层汇编的完整图景：拆解对象真实内存形状、__thiscall 与隐藏 this 指针、继承链上的构造与析构逆序、虚表指针 vfptr 与多态间接调用，以及逆向中定位类结构与 RTTI 的实战抓手
license: 版权归原作者所有
content_hash: sha256:a4aafb8e6eacaa3c912271443ef53ad709bc666c696f70ef57b6164191e39c2c
---

> **原文标题**：C++ 反汇编笔记（下）：对象内存布局、this 指针、构造析构与虚表
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/cpp-assembly-oop-this-vtable>
> **发布日期**：2026-07-29 ｜ **归档日期**：2027-01-01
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

- [一、先立对象内存形状：对象里到底装了什么？](#一先立对象内存形状对象里到底装了什么)
- [二、this 指针与 __thiscall：同一份函数代码怎么认出不同对象？](#二this-指针与-__thiscall同一份函数代码怎么认出不同对象)
- [三、构造函数、析构函数与继承链顺序](#三构造函数析构函数与继承链顺序)
- [3.1 构造函数在底层干了什么？](#31-构造函数在底层干了什么)
- [3.2 构造顺序与析构逆序](#32-构造顺序与析构逆序)
- [四、虚函数与虚表（vtable）：多态在底层的真相](#四虚函数与虚表vtable多态在底层的真相)
- [4.1 内存里画清楚双层指向图](#41-内存里画清楚双层指向图)
- [4.2 多态调用的三连汇编指纹](#42-多态调用的三连汇编指纹)
- [4.3 附赠白嫖线索：RTTI 类名还原](#43-附赠白嫖线索rtti-类名还原)
- [五、继承在内存里的叠加形状（单继承 vs 多继承）](#五继承在内存里的叠加形状单继承-vs-多继承)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🎯逆向体系](/posts?cat=ctf%2Freverse)

CTF 安全笔记 / 逆向体系·2026-07-29·约 10 分钟阅读

C++ 面向对象落到底层汇编的完整图景：拆解对象真实内存形状、__thiscall 与隐藏 this 指针、继承链上的构造与析构逆序、虚表指针 vfptr 与多态间接调用，以及逆向中定位类结构与 RTTI 的实战抓手

[#Reverse](/posts?tag=Reverse)[#C++](/posts?tag=C%2B%2B)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)[#IDA](/posts?tag=IDA)

写完上篇和中篇，C 语言层面的变量、数组、结构体和栈帧基本都已经透明了，但一打开真正的 C++ 程序——满屏幕的 `mov ecx, ...`、莫名其妙的 `mov dword ptr [ecx], offset off_405120`、`mov eax, [ecx]; call dword ptr [eax+8]`——如果不把面向对象在底层内存里的形状立起来，还是很容易看晕

其实剥掉语法糖之后，**C++ 对象在内存里本质上就是“会偷偷传 `this` 指针、偶尔在开头多挂一张函数指针表的结构体”**

---

## 一、先立对象内存形状：对象里到底装了什么？

初学 C++ 时最容易被一个错觉带偏：以为实例化一个对象，里面的成员函数、静态变量全会被复制一份塞进对象内存里

真相要干脆得多：

- **真正占对象内存空间的，只有两样东西**：
  1. 所有的**非静态成员变量**（同样遵循上篇讲的结构体字节对齐规则）
  2. 如果这个类（或其父类）存在虚函数，对象最开头（偏移 `+0` 处）会多塞一个隐藏指针——**虚表指针 `vfptr`**（32 位占 4 字节，64 位占 8 字节）
- **成员函数**全部共享同一份机器码，老老实实躺在 `.text` 代码段里，**绝不占对象体积**
- **静态成员变量（`static`）**住在 `.data` / `.bss` 全局区，同样**绝不占对象体积**
- 哪怕一个空类 `class Empty {};`，编译器也会给它分配 `1` 字节占位，纯粹是为了保证 `Empty a, b;` 两个不同对象拥有互异的内存地址

---

## 二、`this` 指针与 `__thiscall`：同一份函数代码怎么认出不同对象？

既然所有同类型对象共享 `.text` 里同一份成员函数代码，那调用 `a.add(5)` 和 `b.add(5)` 时，函数怎么知道该改 `a.val` 还是 `b.val`？

答案就是编译器在底层自动塞进去的第 0 个隐藏参数——**`this` 指针**（即当前对象的首地址）

不同平台传递 `this` 指针的约定一眼看清：

| 平台 / 编译器 | 约定名称 | `this` 指针放在哪？ | 其余显式参数 |
| --- | --- | --- | --- |
| **Windows MSVC x86** | `__thiscall` | **`ECX`** 寄存器 | 从右到左压栈，被调方 `retn N` 平栈 |
| **Windows MSVC x64** | Microsoft x64 ABI | **`RCX`**（第 1 参数位） | 其余依次顺延到 `RDX`、`R8`、`R9`、栈 |
| **Linux GCC / Clang x64** | System V ABI | **`RDI`**（第 1 参数位） | 其余依次顺延到 `RSI`、`RDX`、`RCX`…… |

所以逆向 32 位 Windows C++ 程序时，有一个几乎百发百中的成员函数指纹：

```asm
lea  ecx, [ebp-18h]      ; 把局部对象的首地址（this）装进 ecx
push 5                   ; 压入显式参数 5
call sub_401200          ; 调用成员函数 obj.add(5)
```

只要看到 **`lea ecx, [...]` 紧跟 `call`**，而且函数内部一上来就把 `ecx` 存进局部变量（`mov [ebp-4], ecx`）再反复读写 `[eax+4]`、`[eax+8]`，八成就是撞上 C++ 成员函数了

---

## 三、构造函数、析构函数与继承链顺序

### 3.1 构造函数在底层干了什么？

对象并不会凭空诞生：栈对象先由 `sub esp, N` 圈出空间，堆对象先 `call operator new` 申请内存，紧接着编译器立刻自动插入对**构造函数**的调用

在反汇编里认出构造函数通常看三条特征：

1. 紧跟在 `operator new` 之后（或紧跟在栈空间分配后），以对象首地址为 `this` 传入
2. 如果类含虚函数，构造函数体开头一定会出现一条极其扎眼的赋值——**把虚表地址写入对象偏移 `+0` 处**：

```asm
mov  eax, [ebp-4]                       ; eax = this
mov  dword ptr [eax], offset off_405120 ; 写入当前类的 vfptr！
mov  dword ptr [eax+4], 0               ; 初始化成员变量
```

3. 汇编里构造函数往往会把 `this` 放进 `eax` / `rax` 顺手返回（方便外面 `new` 表达式直接接住指针）

### 3.2 构造顺序与析构逆序

当存在继承关系（`class Derived : public Base`）以及成员子对象时，调用顺序是铁打的对称镜像：

- **构造顺序（从地基往上盖）**：
  1. 先调父类构造函数（此时对象 `+0` 处先写入 `Base` 的虚表地址）
  2. 再按声明顺序调成员子对象的构造函数
  3. 再把对象 `+0` 处**覆写成 `Derived` 的虚表地址**
  4. 最后执行子类自己的构造函数体
- **析构顺序（从屋顶往下拆，严格逆序！）**：
  1. 先把对象 `+0` 处设为 `Derived` 的虚表，执行子类析构函数体
  2. 逆序调用成员子对象的析构函数
  3. 调用父类析构函数（此时 `+0` 处会被改回 `Base` 的虚表！）
  4. 若是堆对象（`delete p`），最后再 `call operator delete` 归还内存

> 逆向小细节：在 MSVC 反汇编里常会看到一个叫 **`scalar deleting destructor`**（标量删除析构函数）的包装函数——它会额外接收一个标志参数，先调用真正的 `~ClassName()` 析构体，再检查标志位第 0 位决定要不要顺手调用 `operator delete(this)`，所以别被这层壳吓到，点进去就能看到真析构逻辑

---

## 四、虚函数与虚表（vtable）：多态在底层的真相

普通成员函数调用在编译期地址就写死了（早绑定，直接 `call 0x401230`）；而当基类指针 `Base *p` 在运行期可能指向 `Base` 也可能指向 `Derived` 时，编译器根本不知道该跳哪份实现，于是搬出了 C++ 逆向里最核心的机制——**虚表（vtable）**

### 4.1 内存里画清楚双层指向图

只要一个类声明了 `virtual` 函数，编译器就会在只读数据段 `.rdata` 里为这个**类**生成一张静态的函数指针数组（虚表，全类共享一份），并在每个**对象实例**的开头 `+0` 处埋一个 `vfptr` 指向它：

```
对象实例 obj（栈或堆）                  .rdata 只读段中的 Derived 虚表
+---------------------------+          +----------------------------------+
| +0x00: vfptr ─────────────┼────────► | [0] +0x00: &Derived::check       | ──► .text
| +0x04: Base::id     (4B)  |          | [1] +0x04: &Base::show (未重写)   | ──► .text
| +0x08: Derived::key (4B)  |          | [2] +0x08: &Derived::~Derived    | ──► .text
+---------------------------+          +----------------------------------+
```

如果子类重写（override）了 `check`，虚表对应槽位就换成了子类实现地址；没重写的 `show` 就原封不动沿用父类函数地址

### 4.2 多态调用的三连汇编指纹

当你写下 `p->show()` 时，落到底层汇编就是逆向里出镜率最高的三行间接寻址：

```asm
mov  ecx, [ebp-4]          ; 1. 取出对象指针 p（同时作为 this 放进 ecx）
mov  eax, [ecx]            ; 2. 读出对象 +0 偏移处的虚表地址 vfptr
call dword ptr [eax+4]     ; 3. 取虚表第 2 项函数指针，间接跳过去执行！
```

看懂这三行之后，逆向面对满屏 `call dword ptr [eax+8]` 再也不会抓瞎——**标准破局流程只有两步**：

1. 顺着对象创建点（构造函数）找到那句 `mov dword ptr [ecx], offset off_vtable`
2. 双击跳进 `.rdata` 的 `off_vtable`，把整张虚表里的每一个函数指针按顺序点开重命名，整个类的完整行为接口一锅端出来！

### 4.3 附赠白嫖线索：RTTI 类名还原

如果编译时没关掉 **RTTI（运行时类型信息）**，在 MSVC 的虚表首项前面一格（也就是 **`vtable - 4`**（32 位）或 **`vtable - 8`**（64 位））往往藏着一个指向 `RTTI Complete Object Locator` 的指针，顺着它就能直接读到没被抹掉的**原始 C++ 类名和继承层级**（IDA 装上 ClassInformer 插件甚至能一键把全程序所有类和虚表全给你标得明明白白）

---

## 五、继承在内存里的叠加形状（单继承 vs 多继承）

最后顺手把继承的对象内存形状补齐：

- **单继承**：对象内存就是把父类字段原封不动放在最前面（子类与父类共用开头同一个 `vfptr`），子类新增字段紧挨着往后拼——因此把 `Derived*` 向上转成 `Base*` 时，**指针数值一字节都不用改**
- **多继承（`class C : public A, public B`）**：对象内存按继承声明顺序依次拼装 `A` 子对象和 `B` 子对象；如果 `A` 和 `B` 都有虚函数，对象里就会出现**两张虚表指针**（`+0` 处是主虚表指针，后面 `B` 子对象开头还有第二个 `vfptr`），把 `C*` 转成 `B*` 时，编译器会自动给指针加上 `sizeof(A)` 的偏移，调用 `B` 继承来的重写虚函数时甚至会经过一小段把 `this` 减回 `C` 开头再跳转的 **Thunk 跳板代码**

---

到这一篇为止，整套《C++ 反汇编三部曲》终于算真正闭环了：从单个字节的补码权重与 IEEE 754 浮点，一路拼到流程控制、栈帧与 x64 ABI、数组结构体对齐，最后落到对象的 `this` 指针和虚表多态；以后再打开任何一份 C++ 二进制，在 IDA 里看到的不再是一团黑雾，而是一张张清清楚楚的内存图纸

[← PREV · 同目录上一篇

C++ 反汇编（中）：数组、结构体与 x64](/posts/cpp-assembly-scope-arrays-structs-x64)[NEXT →

NW.js 整合包卡密验证分析](/posts/nwjs-key-vault-verification-analysis)

## >_RELATED NOTES

[逆向体系07-11

C++ 反汇编笔记（上）

#Reverse#C++](/posts/cpp-assembly-data-types-and-memory "C++ 反汇编笔记（上）：数据类型、启动函数、流程控制与栈帧")[入门历程11-30

手动 Patch、E8 偏移与 IDA 快捷键

#Reverse#IDA](/posts/ida-patching-e8-offset-and-shortcuts "被一道难度 1 的题按着摩擦了一整周：小端序、手动 Patch 机器码和我的 IDA 快捷键表")[逆向体系04-10

学完汇编重看调试器与断点策略

#Reverse#汇编](/posts/relearning-debugger-after-assembly "学完了汇编，觉得得重新认识一下调试器：寄存器、常用指令与三类断点怎么选")

## >_COMMENTS
