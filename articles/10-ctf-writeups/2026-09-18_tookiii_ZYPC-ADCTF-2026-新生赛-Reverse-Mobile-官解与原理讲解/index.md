---
title: ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/wp-2026-freshman-reverse-mobile
published_at: '2026-09-18'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: ZYPC × ADCTF 新生赛全部 5 道逆向题（IDA.exe、B4se_64.exe、The_Ma2e.exe、PyInstaller+Z3 多项约束、去花 SMC 压轴题 chal）与 2 道安卓题（apkChallenge.apk、ZhuCe_App.apk）的官方
  WP 与原理讲解：一次讲透 PE/ELF...
license: 版权归原作者所有
content_hash: sha256:83b5cd9bafc0a67088de74da5646d920be50524a84db8010d595c8b7671d865a
---

> **原文标题**：ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/wp-2026-freshman-reverse-mobile>
> **发布日期**：2026-09-18 ｜ **归档日期**：2027-01-01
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

>_📑 本篇目录 (21)▸

- [零、先搭骨架：Windows PE、Linux ELF、PyInstaller 与 Android APK 长什么样？](#零先搭骨架windows-pelinux-elfpyinstaller-与-android-apk-长什么样)
- [一、re1 (第二回) IDA.exe：PE 符号、IDA 四大导航与 __attribute__((used))](#一re1-第二回-idaexepe-符号ida-四大导航与-__attribute__used)
- [1.1 题目定位与 PE 体检](#11-题目定位与-pe-体检)
- [1.2 四步走完 IDA 最常用的四个核心操作](#12-四步走完-ida-最常用的四个核心操作)
- [二、re2 (第三回) B4se_64.exe：.rdata 找表与魔改 Base64 补位暗坑](#二re2-第三回-b4se_64exerdata-找表与魔改-base64-补位暗坑)
- [2.1 在 .rdata 定位魔改码表与密文](#21-在-rdata-定位魔改码表与密文)
- [2.2 源码级细节暗坑：缺位补的不是 '='，而是 table[0]！](#22-源码级细节暗坑缺位补的不是-而是-table0)
- [2.3 Python 逆向脚本与原程序实测](#23-python-逆向脚本与原程序实测)
- [三、re3 (第四回) The_Ma2e.exe：一维内存映射二维网格的经典迷宫题](#三re3-第四回-the_ma2eexe一维内存映射二维网格的经典迷宫题)
- [3.1 迷宫逆向的核心直觉：内存永远是一维线性的](#31-迷宫逆向的核心直觉内存永远是一维线性的)
- [3.2 从 .rdata 提取地图并 BFS 求唯一路径](#32-从-rdata-提取地图并-bfs-求唯一路径)
- [四、re1 (多项约束) challenge.exe：PyInstaller Overlay 架构、.pyc 反编译与 Z3 求解](#四re1-多项约束-challengeexepyinstaller-overlay-架构pyc-反编译与-z3-求解)
- [4.1 为什么一个 50 行脚本打包出来有 5.89 MB？拆穿 PyInstaller 架构](#41-为什么一个-50-行脚本打包出来有-589-mb拆穿-pyinstaller-架构)
- [4.2 解包 .pyc 与反编译（附 Python marshal 小细节）](#42-解包-pyc-与反编译附-python-marshal-小细节)
- [4.3 Z3 约束求解与原程序实测](#43-z3-约束求解与原程序实测)
- [五、re5 (第五回) chal：Linux ELF64 架构、去花指令与 mmap SMC 实测](#五re5-第五回-challinux-elf64-架构去花指令与-mmap-smc-实测)
- [5.1 先读 readelf -S / readelf -s 看懂 ELF64 布局](#51-先读-readelf--s--readelf--s-看懂-elf64-布局)
- [5.2 三关速通与真实 52 字节 SMC 反汇编](#52-三关速通与真实-52-字节-smc-反汇编)
- [六、mobile1 与 mobile2：Android APK 分层架构与双题实拆](#六mobile1-与-mobile2android-apk-分层架构与双题实拆)
- [6.1 mobile1《克苏鲁的救世密码》（apkChallenge.apk）](#61-mobile1克苏鲁的救世密码apkchallengeapk)
- [6.2 mobile2《注册 App》（ZhuCe_App.apk）](#62-mobile2注册-appzhuce_appapk)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[✍️招新与命题官解](/posts?cat=ctf%2Fofficial)

CTF 安全笔记 / 招新与命题官解·2026-09-18·约 31 分钟阅读

ZYPC × ADCTF 新生赛全部 5 道逆向题（IDA.exe、B4se_64.exe、The_Ma2e.exe、PyInstaller+Z3 多项约束、去花 SMC 压轴题 chal）与 2 道安卓题（apkChallenge.apk、ZhuCe_App.apk）的官方 WP 与原理讲解：一次讲透 PE/ELF 区段结构、PyInstaller Overlay 打包、.pyc 字节码与 APK 分层拆解

[#Writeup](/posts?tag=Writeup)[#Reverse](/posts?tag=Reverse)[#Android](/posts?tag=Android)[#Z3](/posts?tag=Z3)[#汇编](/posts?tag=%E6%B1%87%E7%BC%96)[#反调试](/posts?tag=%E5%8F%8D%E8%B0%83%E8%AF%95)[#出题](/posts?tag=%E5%87%BA%E9%A2%98)

把实验室新生赛题包里全部 **5 道 Reverse 题** 和 **2 道 Mobile 安卓题** 重新真刀真枪拆了一遍，专门按**给新生做系统复盘**的定位写一份完整官解

很多刚入门逆向的同学做完题只记住了“拖进 IDA 按 F5”“拿 `pyinstxtractor` 跑一下”“拖进 JADX 搜 flag”，一换壳或者一报错就两眼一抹黑——其实只要先把**程序文件本身的底层容器架构**看透，你再看任何 `.exe`、ELF 或 `.apk`，手里就都有了一张清晰的解剖图

顺带一提，这套题里有四道逆向（第二回～第五回）和 Misc 区的第一回、第六回共同串成了一条完整的章回体剧情线（主角 `this` 跟着红发黑客 `T` 潜入孤岛机房），做题时对照着看会更有代入感

---

## 零、先搭骨架：Windows PE、Linux ELF、PyInstaller 与 Android APK 长什么样？

在做具体题目之前，先花两分钟把新生赛里撞见的**四种二进制容器**放在同一张地图里看懂：

| 容器类型 | 常见后缀 / 魔数 | 它的本质架构 | 做逆向时第一眼去哪找核心逻辑与密文？ |
| --- | --- | --- | --- |
| **Windows PE** | `.exe` / `.dll` `4D 5A` (`MZ`) + `PE\0\0` | DOS 头 + PE 头 + 区段表 + 区段正文（磁盘按 `0x200` 对齐，内存按 `0x1000` 对齐） | **`.text`** 放指令代码；**`.rdata`** 放只读字符串、自定义码表、迷宫地图与 `const` 密文；**`.data`** 放可写全局变量；**`.idata`** 放导入 API；没加 `-s` 的 MinGW 程序末尾还带着 `/4 /19 /31...` 一串 DWARF 调试符号区段 |
| **PyInstaller 打包 PE** | 也是 `.exe`（`MZ`） | 前面是一个 300KB 左右的通用 C 引导程序（Bootloader），**后面 PE 尾部附加区（Overlay）直接拼了一个几 MB 的 `CArchive` 压缩包**（装满 Python 解释器 DLL 和编译后的 `.pyc` 字节码） | 别急着拿 IDA 硬看前面那 300KB Bootloader！先看 PE Overlay 大小（本题 `5.55 MB` 占全文件 **94.2%**），直接 `pyinstxtractor` 解出 `.pyc` 再反编译成 Python |
| **Linux ELF** | 无后缀 / `.so` `7F 45 4C 46` (`\x7fELF`) | ELF 头 + 程序头表（给加载器映射内存用）+ 节区头表（给链接器与逆向工具用） | **`.text`** 放代码；**`.rodata`** 对应 Windows 的 `.rdata` 放只读字符串；**`.data`** 放已初始化全局变量；**`.bss`**（`NOBITS`）磁盘不占空间、加载时清零；**`.plt` / `.got.plt`** 对应动态库函数跳转表（类似 Windows IAT） |
| **Android APK** | `.apk` `50 4B 03 04`（本质是 ZIP！） | 标准 ZIP 压缩包封装安卓应用：`AndroidManifest.xml`（二进制 AXML）+ `classes*.dex`（Dalvik 字节码）+ `resources.arsc`（编译后资源索引表）+ `res/` + `lib/`（原生 `.so`）+ `META-INF/`（签名证书） | 直接用 ZIP 解压看不到清单和资源明文，必须用 **`jadx` / `apktool`** 反解；先看 `AndroidManifest.xml` 找包名与入口 `Activity`，再查 `lib/` 判断走 Java/Kotlin 层还是 Native 层 |

有了这张骨架图，下面 7 道题拆起来每一刀都能落在关节上

---

## 一、`re1 (第二回)` `IDA.exe`：PE 符号、IDA 四大导航与 `__attribute__((used))`

### 1.1 题目定位与 PE 体检

第二回《机巧神工，f5 一键开混沌》是纯新手引导题，专门带大家迈出打开 IDA Pro 的第一步，先给 `IDA.exe` 做一次快速 PE 体检：

- 64 位 Windows PE（`Machine = 0x8664`，`ImageBase = 0x400000`，`EntryPoint RVA = 0x14F0`）
- 体积 `359,336` 字节，末尾带着 `/4`～`/105` 共 9 个 MinGW DWARF 调试符号区段——这意味着**程序完全没有去符号（Unstripped）**，IDA 加载后会原汁原味保留所有 C 函数名！

直接运行 `IDA.exe` 只会打印前两段提示（因为后面两个函数在 `main` 里根本没被调用！）：

```
YaroYaro!!Welcome to CTF!
If you are reading this in C pseudocode, you successfully pressed F5!
Part 1 of the flag is: ZYPC{Th3_

Now! Double-click on the 'tap_me' function to jump into it.
You clicked me! See? Navigating in IDA is easy.
Part 2 of the flag is: m05t_

Then,Open the 'Functions window'
press Ctrl+F, and search for a function named 'sub_1337'.
```

### 1.2 四步走完 IDA 最常用的四个核心操作

1. **按 `F5`（反编译透视镜）**：在 `main` 函数汇编视图敲 `F5`，把晦涩指令翻译成类 C 伪代码，直接拿到第一段 **`ZYPC{Th3_`**
2. **双击跟进（`Enter` / 双击函数名）**：点进 `main` 调用的 `tap_me()`，拿到第二段 **`m05t_`**
3. **函数窗口 `Ctrl+F`（搜索雷达）**：在左侧 Functions 窗口按 `Ctrl+F` 搜 `sub_1337`（虽然它从没被 `main` 调用过，但在 `.text` 里依然完好存在），拿到第三段 **`1mp0rt_`**
4. **按 `G` 键（地址/符号瞬移）**：敲 `G` 输入函数名 `final_secret` 直接跳转，拿到尾段 **`t00l}`**

四段拼合即得完整 Flag：**`ZYPC{Th3_m05t_1mp0rt_t00l}`**

> **给新生的底层小知识**：为什么 `sub_1337()` 和 `final_secret()` 从来没被调用，却没被编译器优化删掉？看源码就能发现我在函数前加了 GCC 属性 **`__attribute__((used))`**，它明确告诉编译器“哪怕静态调用图里没人引用它，也必须把这段机器码原样写进 `.text`”——而在真实 CTF 里，除了未调用函数，直接按 `Shift+F12` 翻 `.rdata` 字符串窗口同样能一眼顺藤摸瓜找到所有藏起来的彩蛋！

---

## 二、`re2 (第三回)` `B4se_64.exe`：`.rdata` 找表与魔改 Base64 补位暗坑

### 2.1 在 `.rdata` 定位魔改码表与密文

第三回《移花接木，诡谲密码迷人眼》专门破除新手“看到长得像 Base64 的串就直接丢在线网站解码”的惯性：把密文拿去标准 Base64 解出来全是乱码

打开 `B4se_64.exe`（64 位 PE，`ImageBase = 0x140000000`），按 **`Shift+F12`** 查看 `.rdata`（`RVA = 0x4000`）里的只读字符串，立刻抓到两串并排躺在一起的关键常量：

```
自定义 64 字符码表 table:
qwertyuiopasdfghjklzxcvbnm1234567890QWERTYUIOPASDFGHJKLZXCVBNM@#

内置目标密文 correct_cipher (44 字节):
vWWjjZPy3rcJdHyAbLjHbKwpzWMCdic6mHwJolt8obJq
```

一眼看去这码表就是按美式键盘第一排 `qwertyuiop...` 顺序重排的，末尾两位把标准 `+/` 改成了 `@#`

### 2.2 源码级细节暗坑：缺位补的不是 `'='`，而是 `table[0]`！

如果你顺着 `custom_base64_encode` 的逻辑细读（而不是只改个码表就盲丢标准库解码），会发现一个非常值得留神的实现细节：

```c
} else if (remaining == 2) {
    buffer = (in[i] << 16) | (in[i+1] << 8);
    out[j++] = table[(buffer >> 18) & 0x3F];
    out[j++] = table[(buffer >> 12) & 0x3F];
    out[j++] = table[(buffer >> 6) & 0x3F];
    out[j++] = table[0];   // ← 注意！标准 Base64 这里填 '='，本作填的是 table[0] 即 'q'！
    i += 2;
}
```

- 密文长度 44 字节（11 组 × 4 字符），最后一位恰好是 **`'q'`**（即 `table[0]`，索引为 `0`）
- 正常按 4 字符拼回 24 bit 再拆 3 字节时，最后那 1 个 `'q'` 会自然解出一个尾部的 `0x00` 字节；如果只按“末尾有没有 `=`”判断对齐就会懵圈，去掉尾部空字节（`rstrip(b'\x00')`）就能精准还原 32 字节明文！

### 2.3 Python 逆向脚本与原程序实测

```python
table  = "qwertyuiopasdfghjklzxcvbnm1234567890QWERTYUIOPASDFGHJKLZXCVBNM@#"
cipher = "vWWjjZPy3rcJdHyAbLjHbKwpzWMCdic6mHwJolt8obJq"

idx = {ch: i for i, ch in enumerate(table)}
raw = bytearray()
for i in range(0, len(cipher), 4):
    v = (idx[cipher[i]] << 18) | (idx[cipher[i+1]] << 12) | (idx[cipher[i+2]] << 6) | idx[cipher[i+3]]
    raw.extend([(v >> 16) & 0xFF, (v >> 8) & 0xFF, v & 0xFF])

flag = raw.rstrip(b"\x00").decode("ascii")
print(flag)  # ZYPC{Ep5t31n_d3_PIN_y0u_g0t!!!!}
```

喂回 `B4se_64.exe` 闭环验收：

```
So, did you find the password?
> ZYPC{Ep5t31n_d3_PIN_y0u_g0t!!!!}
I got it!!! Correct Flag: ZYPC{Ep5t31n_d3_PIN_y0u_g0t!!!!}
```

---

## 三、`re3 (第四回)` `The_Ma2e.exe`：一维内存映射二维网格的经典迷宫题

### 3.1 迷宫逆向的核心直觉：内存永远是一维线性的

很多新生刚看到 IDA 里一个长 64 字节的一维字符串 `maze`、外加一串 `pos -= 8 / pos += 8 / pos -= 1 / pos += 1`，会疑惑“地图在哪儿？”——其实 **C 语言里根本没有真正的二维内存，所有 H×WH \times WH×W 二维网格在内存里都是按行铺平的一维数组**，下标换算恒为 `pos = row * W + col`：

- `'w'`（向上一行）→ `pos -= 8`，说明**每一行宽度 `W = 8`**！
- 总长 64 字节（`pos < 0 || pos > 63` 判越界），说明地图就是 **`8 × 8` 网格**！
- `'0'` 是通路、`'1'` 是墙、`'5'` 是终点，还开了一个 `visited[64]` 数组禁止走回头路，且必须**刚好在走完最后一个输入字符时踩中 `'5'`**（`p == '5' && input[i + 1] == '\0'`）

### 3.2 从 `.rdata` 提取地图并 BFS 求唯一路径

直接从 `The_Ma2e.exe` 的 `.rdata` 抠出 64 字节地图并按每行 8 列切开，通道瞬间一目了然：

```
0 1 1 1 1 1 1 1    ← 起点 (0,0)
0 0 0 1 0 0 0 1
1 1 0 1 0 1 0 1
1 0 0 1 0 1 0 1
1 0 1 1 1 1 0 1
1 0 0 0 0 0 0 1
1 1 1 1 1 1 0 1
1 1 1 1 1 1 5 1    ← 终点 (7,6)
```

写个十行 BFS 既能秒出路径，还能顺带验证是不是全图唯一解：

```python
from collections import deque

maze = "0111111100010001110101011001010110111101100000011111110111111151"
end = maze.index("5")
q = deque([(0, "", {0})])
sols = []
while q:
    pos, path, vis = q.popleft()
    if pos == end:
        sols.append(path); continue
    r, c = divmod(pos, 8)
    for ch, dr, dc in [("w", -1, 0), ("s", 1, 0), ("a", 0, -1), ("d", 0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 8 and 0 <= nc < 8:
            np = nr * 8 + nc
            if np not in vis and maze[np] != "1":
                q.append((np, path + ch, vis | {np}))
print(sols)  # ['sddssassdddddss']
```

喂给 `The_Ma2e.exe` 实测通过：`Correct! ZYPC{sddssassdddddss}`

---

## 四、`re1 (多项约束)` `challenge.exe`：PyInstaller Overlay 架构、`.pyc` 反编译与 Z3 求解

### 4.1 为什么一个 50 行脚本打包出来有 5.89 MB？拆穿 PyInstaller 架构

新手拿到 `challenge.exe` 第一反应往往是直接拖进 IDA，结果面对一堆陌生的 Windows 引导函数瞬间迷茫——其实只要先看一眼它的 PE 结构体检数据，真相立刻大白：

```
文件总大小  : 5,894,462 字节 (5.62 MB)
PE 正常区段 : 仅占前 343,040 字节 (.text / .rdata / .data / .rsrc ...)
PE 尾部 Overlay (附加数据区): 偏移 0x53C00 起共 5,551,422 字节 (占比 94.2%!)
```

这就是 **PyInstaller 单文件打包（`--onefile`）的底层原理**：

1. 前面 343 KB 是一个用 C 写的通用启动器（Bootloader），双击运行时它先在系统临时目录建一个 `_MEIxxxxxx` 文件夹
2. 后面紧贴在 PE 文件末尾的 **Overlay 附加区** 里藏着一个带 `MEI\014\013\012\013\016` 魔数尾标的 **CArchive 归档包**，里面打包了完整的 `python38.dll`、标准库 `PYZ` 压缩包，以及我们最关心的业务脚本字节码 **`challenge.pyc`**
3. Bootloader 解压出运行环境，把 `challenge.pyc` 交给内置 Python 解释器执行

### 4.2 解包 `.pyc` 与反编译（附 Python `marshal` 小细节）

用 `pyinstxtractor.py` 一条命令解开 CArchive：

```bash
python pyinstxtractor.py challenge.exe
```

输出明确提示 Python 版本 **`3.8`**、入口字节码 **`challenge.exe_extracted/challenge.pyc`**（1,109 字节），查看其前 16 字节文件头：

```
55 0d 0d 0a  00 00 00 00  00 00 00 00  00 00 00 00
```

- `55 0D 0D 0A` 正是 **Python 3.8 `.pyc` 的 4 字节魔数（Magic Number）**（后面 12 字节是 PEP 552 标志位、时间戳与源码长度，PyInstaller 打包时会剥离头，由 `pyinstxtractor` 自动按版本补齐这 16 字节，否则反编译器会报错不认文件）
- 顺带一个有趣的底层冷知识：如果你直接拿十六进制编辑器看 `challenge.pyc` 里的常量表，会发现 `target` 数组里的 21 个整数前面有的是 `0x69` (`'i'` = `TYPE_INT`)，有的是 `0xE9` (`'i' | 0x80` = 带 `FLAG_REF` 引用标记的 `TYPE_INT`)，甚至重复出现的第 19 个数 `217` 会被 Python `marshal` 压缩成 `TYPE_REF` 引用前面的常量池槽位——所以别手抠 `.pyc` 二进制，直接交给 **`pycdc`** 或同版本 Python `marshal + dis` 反编译最稳！

反编译得到核心校验逻辑：

- 总长 27 字节，头 `ZYPC{`、尾 `}`，中间核心 `content` 占 21 字节
- 21 个方程联立约束：
  - `i = 0..18`：`content[i] * 2 - content[i+1] + content[i+2] == target[i]`
  - `content[19] + content[20] == target[19]`
  - `content[20] ^ 0x37 == target[20]`

> **亲手验题抓出的一处源码勘误**：出题留档文件夹里同时放着一版废弃的 C 草稿 `challenge.c` 和正式打包用的 `challenge.py`，旧草稿里 `target[20]` 写成了 `79`，而正式打包进 `challenge.exe` 的 `target[20]` 已修正为 **`71`**（末尾字符 `'p'` 的 ASCII 是 `0x70`，`0x70 ^ 0x37 = 0x47 = 71`；若按旧草稿 `79` 往回推，到 `i = 13` 会撞出 `2 * x[13] = 175` 的奇数矛盾，整个方程组直接 **UNSAT 无解**）

### 4.3 Z3 约束求解与原程序实测

```python
from z3 import BitVec, Solver, sat, unsat, Or

target = [
    269, 85, 217, 158, 253, 75, 247, 159, 206, 151,
    186, 161, 134, 183, 187, 192, 200, 168, 217, 197, 71,
]
s = Solver()
x = [BitVec(f"x_{i}", 32) for i in range(21)]
for i in range(21):
    s.add(x[i] >= 32, x[i] <= 126)
for i in range(19):
    s.add(x[i] * 2 - x[i + 1] + x[i + 2] == target[i])
s.add(x[19] + x[20] == target[19])
s.add((x[20] ^ 0x37) == target[20])

assert s.check() == sat
m = s.model()
flag = "ZYPC{" + "".join(chr(m[x[i]].as_long()) for i in range(21)) + "}"
print("Flag:", flag)  # ZYPC{g0od_5tUdY_D@Y_daY_Up}

s.add(Or(*[x[i] != m[x[i]] for i in range(21)]))
print("Unique:", s.check() == unsat)  # True
```

喂回原始 `challenge.exe` 实测闭环：

```
Welcome to ZYPC! Please input your flag:
ZYPC{g0od_5tUdY_D@Y_daY_Up}
Correct! You got it!
```

---

## 五、`re5 (第五回)` `chal`：Linux ELF64 架构、去花指令与 `mmap` SMC 实测

这道压轴题是我当年第一次给新生赛出题时花心思最多的一道，连附件都做成了双结局联动（解不出来可以打开 `normal_end` 触发熔毁逃生，无缝衔接去 Misc 区打第六回流量题；拿到真 flag 解压 `happy_end.zip` 才会定格在 `00:01` 迎来真结局），下面站在**拆解 Linux ELF 二进制**的实操角度，把 `chal` 的节区结构、三类花指令和运行时 SMC 一步步拆清楚：

### 5.1 先读 `readelf -S` / `readelf -s` 看懂 ELF64 布局

用 `readelf -S chal` 检查这个 64 位无 PIE（基址固定 `0x400000`）且未去符号的 ELF：

| 节区名 | 虚拟地址 VA | 权限标志 | 作用与本作关键落点 |
| --- | --- | --- | --- |
| **`.plt`** | `0x401020` | `AX` | 外部 glibc 函数跳板（`ptrace`、`mmap`、`strlen`、`puts` 等） |
| **`.text`** | `0x4010A0` | `AX` | 核心代码：`anti_debug` 位于 **`0x401186`**（86B），`main` 位于 **`0x4011DC`**（515B） |
| **`.rodata`** | `0x402000` | `A`（只读） | 字符串常量（`"Usage: %s <flag>\n"`、`"Wrong length!"`、`"Correct! You got the flag."`） |
| **`.got` / `.got.plt`** | `0x403FD8` | `WA` | 全局偏移表，动态链接器在运行时把真正的 libc 地址回填到这里 |
| **`.data`** | `0x404040` | `WA` | 核心密文都在这儿：**`encrypted_sc`**（`0x404060`, 52 字节）、**`expected`**（`0x4040A0`, 41 字节，有效前 40 字节） |

### 5.2 三关速通与真实 52 字节 SMC 反汇编

1. **第一关（`ptrace` 反调试）**：`anti_debug()` 调用 `ptrace(PTRACE_TRACEME, 0, 1, 0) == -1` 检测调试器（Linux 同一进程只能被 attach 一次），静态分析直接无视，动调则 NOP 掉调用点
2. **第二关（三类内联花指令干碎 F5）**：`main` 里共埋了 6 处混淆——不透明谓词（`xor rax, rax; jz/jnz; db 0xE8`）、指令重叠（`clc; jnc; db 0xEB`），以及真正触发 `sp-analysis failed` 的栈顶返回地址篡改（`call $+5; add [rsp], 0x0C; retn; db 0xE8, 01..05`），在 IDA 里按 **Patch 成 `0x90` (NOP) → `U` 取消定义 → `C` 重建代码 → 删幽灵函数后在 `0x4011DC` 按 `P` 重建 `main`** 即可一键恢复干净 F5！
   > **顺手留一笔出题勘误花絮**：翻留档源码 `last.c` 时发现我早期宏里错写成过 `addq $6, (%%rsp)`，而实际编译发给选手的二进制 `chal` 里修正成了 `add [rsp], 0x0C`（`add` 5 字节 + `ret` 1 字节 + 6 字节垃圾数据 = 必须跳过 12 字节，只加 6 会一头撞死在 `0xE8` 上），正好当活教材提醒大家：**永远以二进制里的真实指令为准，别迷信二手源码或注释**
3. **第三关（`mmap` RWX 运行时 SMC）**：程序调用 `mmap(NULL, 0x34, 7 /*RWX*/, 34 /*PRIVATE|ANON*/, -1, 0)` 申请可执行内存，把 `.data` `0x404060` 处的 52 字节拷贝过去逐字节 **`^= 0x66`**，再强转为 `int (*check)(char *input, int len, unsigned char *expected)` 调用执行（System V AMD64 调用约定：`rdi = input, rsi = len, rdx = expected`）

直接从 ELF `.data` 偏移 `0x3060` 抠出 52 字节异或 `0x66` 反汇编，校验规则纤毫毕现：

```asm
+0x00: xor   rax, rax
+0x03: xor   rcx, rcx
+0x06: cmp   rcx, rsi                  ; i < len
+0x09: jge   +0x28                     ; 全部通过 -> return 1
+0x0b: mov   r8b, byte ptr [rdi + rcx] ; input[i]
+0x0f: xor   r8b, 0x33                 ; 1) ^ 0x33
+0x13: add   r8b, cl                   ; 2) + (i & 0xFF)
+0x16: rol   r8b, 2                    ; 3) rol8(..., 2)
+0x1a: mov   r9b, byte ptr [rdx + rcx] ; expected[i]
+0x1e: cmp   r8b, r9b
+0x21: jne   +0x30                     ; 不符 -> return 0
+0x23: inc   rcx
+0x26: jmp   +0x06
```

逆序撤销（先 `ror8(2)` → 减 `i` → 异或 `0x33`），亲手解出 `TIMU.7z` 正式版的 40 字节 Flag：**`ZYPC{G0!_and_R3bu1ld_Th3_W0rld_T0g3th3r}`**（之前社团赛版本仅前缀换成了 `ADCTF`），拿这串 Flag 实测成功解压 `happy_end(用flag打开).zip` 里的 `happy.txt`，解锁 00:01 停表真结局！（如果解不开打开 `normal_end`，剧情便顺势引你去 Misc 区打第六回流量包！）

---

## 六、`mobile1` 与 `mobile2`：Android APK 分层架构与双题实拆

很多新生第一次拿 `.apk` 完全不知道从哪下手，记住一句话：**APK 就是一个按固定目录约定打好的 ZIP 包，装进手机前靠 `META-INF` 签名、运行时由 Android ART/Dalvik 虚拟机加载 `classes*.dex` 并按 `AndroidManifest.xml` 调度组件生命周期**

```
xxx.apk (标准 ZIP 容器)
├── AndroidManifest.xml   ← 二进制 AXML 清单：声明包名、权限、所有 Activity/Service 与启动入口 (MAIN/LAUNCHER)
├── classes.dex           ← 编译后的 Dalvik 字节码（方法数超 65535 时自动拆出 classes2.dex / classes3.dex...）
├── resources.arsc        ← 二进制资源映射表：把 res/values/strings.xml 等编译成 R$string 整型 ID 索引
├── res/                  ← 界面布局 XML、res/drawable/ 图片资产、图标
├── assets/               ← 原样不编译的只读资源（常藏加密数据、配置文件或游戏脚本）
├── lib/<abi>/*.so        ← C/C++ 编译的 JNI 原生动态库（真碰上这里就要拿 IDA 当 ELF 拆！）
└── META-INF/             ← V1 签名清单与证书 (.MF / .SF / .RSA)；缺失签名会导致真机无法安装
```

### 6.1 `mobile1`《克苏鲁的救世密码》（`apkChallenge.apk`）

> **幕后小花絮**：最早春季社团赛初版打包 `apkChallenge.apk` 时，我忘了给 APK 加签名，结果真机压根装不上，当时尴尬得不行，干脆一拍大腿在克苏鲁题面剧情里加了句嘴硬吐槽——“你要是装不上，那是你的理智值还不够硬！！”把一个小翻车揉成了整套题最有记忆点的彩蛋（到了秋季 ZYPC 重制版已经老老实实补上 `META-INF/TIMU-DEB.RSA` 签名啦）

把 `TIMU.7z` 里的 `apkChallenge.apk`（7.84 MB）拆开体检：

- 共有 **5 个 DEX**（`classes.dex ~ classes5.dex`，因为用了 Jetpack Compose 框架带来大量 AndroidX 支持类），**无 `lib/` 目录**（纯 Java/Kotlin 战场）
- 别傻傻从 `classes.dex` 从头翻！先用 `jadx` 打开 **`AndroidManifest.xml`**，一秒锁定业务包名 `com.example.hidden` 和入口 `MainActivity`（落在极小的 **`classes3.dex`** 里），顺着题面“代码、资源、图片”三处暗示各个击破：
  1. **资源层**（`resources.arsc` → `res/values/strings.xml` 的 `flag_1`）：实测检出 **`ZYPC{f0eaf15f`**
  2. **代码层**（`classes3.dex` → `com.example.hidden.MainActivity` 构造器成员变量 `flag_2`）：**`-7eab-4b1c-b65b`**（注意界面上只显示一句挑衅假文案 `"Sorry! The flag is hidden, try looking for it?"`）
  3. **图片层**（`res/drawable/flag_3.jpg`）：打开灰度图直接写着 **`-75c043f77ff9}`**

三段拼合即得：**`ZYPC{f0eaf15f-7eab-4b1c-b65b-75c043f77ff9}`**

### 6.2 `mobile2`《注册 App》（`ZhuCe_App.apk`）

`ZhuCe_App.apk`（1.18 MB）包体干净得多：单 `classes.dex`、无 `lib/`，这道题专攻安卓逆向的两个必过门槛：

1. **事件驱动阅读链**：安卓程序没有 `main()`，正确追踪顺序永远是 **`AndroidManifest.xml` 找入口 `MainActivity` → `onCreate()` 看按钮绑定 → 点击回调 `MainActivity$1.onClick(View)` → 核心校验方法 `check()`**
2. **Java 8 位有符号 `byte` 补码陷阱**：`check()` 将用户输入字符数组按 `this.s[i] == (byte)((chars[i] ^ 0x2A) + i)` 与内置 43 字节密文数组比对（实测位于 `classes.dex` 偏移 `0x1CF8BC`）；由于 Java 的 `byte` 是**有符号补码**（范围 `-128 ~ 127`），反编译窗口里大于 `0x7F` 的字节会显示成负数（例如 `0x81` 显示成 `-127`），写 Python 逆向脚本时每一步必须用 `& 0xFF` 归回无符号单字节空间：

```python
cipher = [
    0x70, 0x74, 0x7C, 0x6C, 0x55, 0x7E, 0x65, 0x52,
    0x4C, 0x7E, 0x76, 0x56, 0x81, 0x7B, 0x59, 0x84,
    0x89, 0x53, 0x55, 0x88, 0x7C, 0x74, 0x74, 0x8C,
    0x7C, 0x5E, 0x78, 0x90, 0x87, 0x61, 0x6C, 0x77,
    0x65, 0x64, 0x70, 0x98, 0x92, 0x70, 0x9B, 0xA0,
    0x6A, 0x6C, 0x81,
]
flag = "".join(chr(((b - i) & 0xFF) ^ 0x2A) for i, b in enumerate(cipher))
print(flag)  # ZYPC{Suan_Fa_Da_Shi_But_Not_Android_Da_Shi}
```

---

把这 7 道题连着容器结构一口气过下来，其实出题人自己回头复盘也能一眼看出给新生赛留的“温柔破绽”——比如 `re5` 忘了加 `-s` 去符号、检测到 `ptrace` 失败直接大喇叭喊 `Debugger detected!`、校验循环各字节彼此独立；以后要是面向更有经验的选手出防 AK 场，把去符号、静默污染密钥和字节间状态耦合加上，含金量就能再升一级

对刚入门的新生来说，最重要的是建立一套**遇到未知二进制时的分层视角**：先判容器（PE / PyInstaller / ELF / APK）→ 再看区段与入口（`.text`、`.rdata`/`.rodata`、`.data`、`Manifest`/DEX）→ 接着判断有没有保护层（壳、花指令、反调试、SMC）→ 最后静下心把核心算法还原成干净的数学逆变换

接下来另一篇，咱们接着把同场新生赛的 7 道 Misc 题和立体声摩斯音频题也按这套“先吃透格式原理、再拆题”的办法全部盘透

[← PREV

长城杯 2026 RE 题解](/posts/wp-2026-12-ccb-ciscn-prelim-reverse)[同目录下一篇 · NEXT →

ZYPC×ADCTF 新生赛 Misc & 音频](/posts/wp-2026-freshman-misc-audio)

## >_RELATED NOTES

[招新与命题官解10-18

ZYPC-SEC 2026 二面官解

#Writeup#Reverse](/posts/wp-2026-10-lab-second-interview "ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解")[招新与命题官解09-21

ZYPC-SEC 2026 一面官解

#Writeup#Reverse](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")[比赛与刷题 WP06-01

初夏五道逆向实战 WP

#Writeup#Reverse](/posts/wp-2026-06-five-reverse-challenges "初夏五道逆向实战 WP：ez_tea、de_Shell、brainfrick、v.AppImage 与 ezaim")

## >_COMMENTS
