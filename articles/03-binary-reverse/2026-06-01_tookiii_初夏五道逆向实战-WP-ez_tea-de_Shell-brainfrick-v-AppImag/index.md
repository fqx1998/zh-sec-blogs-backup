---
title: 初夏五道逆向实战 WP：ez_tea、de_Shell、brainfrick、v.AppImage 与 ezaim
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/wp-2026-06-five-reverse-challenges
published_at: '2026-06-01'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 五道风格各异的逆向题复盘：多层 XTEA 登录、满屏 SIMD 的 6 位爆破、藏着反调试假 Flag 的魔改 Brainfuck、Ren'Py 套壳线段树 VM，以及披着 APK 外皮的 Godot Native 逆向
license: 版权归原作者所有
content_hash: sha256:527eeba2b7bc498296c10c545c25c31078a0e4e552fd87346533b7f5456ce496
---

> **原文标题**：初夏五道逆向实战 WP：ez_tea、de_Shell、brainfrick、v.AppImage 与 ezaim
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/wp-2026-06-five-reverse-challenges>
> **发布日期**：2026-06-01 ｜ **归档日期**：2027-01-02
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

- [一、ez_tea：两层密钥剥洋葱与大端 XTEA](#一ez_tea两层密钥剥洋葱与大端-xtea)
- [1.1 先抓外围线索](#11-先抓外围线索)
- [1.2 第一阶段：凯撒位移 + 循环异或登录](#12-第一阶段凯撒位移--循环异或登录)
- [1.3 第二阶段与大端 XTEA 解密](#13-第二阶段与大端-xtea-解密)
- [二、de_Shell：UPX 脱壳、满屏 SIMD 拆解与缺右括号的真相](#二de_shellupx-脱壳满屏-simd-拆解与缺右括号的真相)
- [2.1 脱壳与锁定入口](#21-脱壳与锁定入口)
- [2.2 别被 SIMD 唬住：先抓边界和结构](#22-别被-simd-唬住先抓边界和结构)
- [2.3 三步拆穿 SIMD 核心变换](#23-三步拆穿-simd-核心变换)
- [2.4 关于缺少右花括号的大坑](#24-关于缺少右花括号的大坑)
- [三、brainfrick：反调试藏真身，多出 51 字节的魔改 Brainfuck](#三brainfrick反调试藏真身多出-51-字节的魔改-brainfuck)
- [3.1 静态解出“假 Flag”的翻车现场](#31-静态解出假-flag的翻车现场)
- [3.2 strace 破案：反调试切真假程序 + ChaCha/zstd 运行时替换](#32-strace-破案反调试切真假程序--chachazstd-运行时替换)
- [3.3 最小补丁 Dump 真实字节码 + 步数侧信道秒杀](#33-最小补丁-dump-真实字节码--步数侧信道秒杀)
- [四、v.AppImage：Ren’Py 套壳、线段树栈 VM 与 Z3 线性求解](#四vappimagerenpy-套壳线段树栈-vm-与-z3-线性求解)
- [4.1 解包定位 Native 校验库](#41-解包定位-native-校验库)
- [4.2 两条独立分支：先捡简单的 Part 2](#42-两条独立分支先捡简单的-part-2)
- [4.3 硬骨头 Part 1：三元异或表 + 线段树栈 VM + Z3](#43-硬骨头-part-1三元异或表--线段树栈-vm--z3)
- [五、ezaim.apk.1：披着 APK 外皮的 Godot Native 逆向](#五ezaimapk1披着-apk-外皮的-godot-native-逆向)
- [5.1 别在 JADX 里死磕：换路进 Godot 世界](#51-别在-jadx-里死磕换路进-godot-世界)
- [5.2 追踪 GDExtension 注册与两套算法](#52-追踪-gdextension-注册与两套算法)
- [5.3 完整一键解密脚本](#53-完整一键解密脚本)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🏆比赛与刷题 WP](/posts?cat=ctf%2Fwriteup)

CTF 安全笔记 / 比赛与刷题 WP·2026-06-01·约 43 分钟阅读

五道风格各异的逆向题复盘：多层 XTEA 登录、满屏 SIMD 的 6 位爆破、藏着反调试假 Flag 的魔改 Brainfuck、Ren'Py 套壳线段树 VM，以及披着 APK 外皮的 Godot Native 逆向

[#Writeup](/posts?tag=Writeup)[#Reverse](/posts?tag=Reverse)[#VM](/posts?tag=VM)[#Android](/posts?tag=Android)

连着刷了五道画风完全不一样的逆向题，趁热把完整的思路和脚本整理成一篇合集

这五道题刚好把逆向里最容易让人踩坑的几种套路凑齐了：有老实本分的多层密码加 XTEA，有把简单运算写成满屏 SIMD 指令吓人的，有用反调试专门给你喂假 Flag 的，还有表面是 Galgame 或安卓 APK、骨子里全是 Native `.so` 的跨平台套壳

按当时的解题顺序一篇篇记下来

---

## 一、ez_tea：两层密钥剥洋葱与大端 XTEA

### 1.1 先抓外围线索

直接运行程序会弹一个控制台登录界面（`1. Admin Login` / `0. Exit System`），但界面一闪之前似乎读了什么东西，太快没看清，把 exe 单独拖出原目录再跑一次，果然报错露馅了：

```
checking local data integrity...
Error opening file!
Local data check failed! Please make sure the file 'data/info.txt' exists and contains the correct data.
```

先记住它会校验 `data/info.txt`，然后把程序拖进 IDA 搜字符串（`Shift+F12`），一眼就能捞出一串高价值线索：

```
.data:0000000140004000   admin
.data:0000000140004060   0x07, 0x5B, 0x06, 0x39, 0x00, 0x0D, 0x6F, 0x0D, 0x7F, 0x1C, 0x05, 0x56, 0x0F, 0x26, 0x44, 0x1B
.rdata:0000000140005000  level2 key decode failed!
.rdata:00000001400051A3  Here is the first level: %-32s
.rdata:0000000140005357  x3hw3y_p3d
.rdata:000000014000574E  Login successful!\n%s
.rdata:00000001400057A3  data/info.txt
.rdata:00000001400057C5  Pr0Checkingp0int
```

线索多到溢出来，明显是分两阶段走的，先对 `Login successful!` 交叉引用顺藤摸瓜

### 1.2 第一阶段：凯撒位移 + 循环异或登录

登录主函数 `sub_140002510` 开头有一段小端整数比较：

```c
if ( v3[0] == 1970562418 && *(_DWORD *)((char *)v3 + 3) == 7238261 )
```

拆成字节看就是 `0x75746572`（`retu`）和 `0x006e7275`（`urn`），合起来只是判断用户有没有输入 `return` 返回上一级菜单，不是校验逻辑，跳过即可

真正的核心在 `sub_1400014F0 -> sub_140001450`：

```c
v4 = (_BYTE *)sub_140001520();
v5 = strcmp(Str1, "admin");
if ( !v4 || v5 || !*v4 || strlen(Buffer) != 9 )
  return 0LL;
v7 = sub_1400020B0(Buffer, v4, 0);
v8 = *(_QWORD *)v7 != qword_140004020 || *(_BYTE *)(v7 + 8) != byte_140004028;
return !v8;
```

账号锁死是 `admin`，密码长度必须严格等于 9 字节，经过 `sub_1400020B0` 处理后要和 `.data` 里的 9 字节目标值相等：

```
qword_140004020 = 1C2C0773020E5712h  (小端序: 12 57 0e 02 73 07 2c 1c)
byte_140004028  = 57h
```

先看密钥生成函数 `sub_140001520`：它调用 `sub_140001A10("x3hw3y_p3d", &Source, 5)`，把每个字母往左移 5 位（数字和下划线不动），手算就能出来第一层密钥：

```
x3hw3y_p3d  ->  s3cr3t_k3y
```

再回头看长得非常吓人的 `sub_1400020B0(Buffer, key, a3)`——前半段那一大坨 `_bittest64` 和 `%2x` 其实是 `a3 == 1` 时用来把 `"0x07, 0x5B, ..."` 这种文本解析成字节数组的；登录校验传的是 `a3 == 0`，直接 `strcpy` 跳过解析，进到下面最核心的循环异或：

```c
for ( i = 0LL; i != n255; ++i )
  byte_1400090E0[i] = *Str_1++ ^ Destination[(int)i % (int)v7];
```

逆推登录密码非常轻松：

```python
key = b"s3cr3t_k3y"
target = bytes.fromhex("12 57 0e 02 73 07 2c 1c 57")
password = bytes(target[i] ^ key[i % len(key)] for i in range(len(target)))
print(password)  # b'admp@sswd'
```

实测输入 `admin` / `admp@sswd`，程序直接打印 `Here is the first level: s3cr3t_k3y`，证明第一层完全对上了

### 1.3 第二阶段与大端 XTEA 解密

进入第二阶段 `sub_1400016D0 -> sub_140001550`，它把刚才在 `.data` 里看到的那串 `"0x07, 0x5B, ..."` 以 `a3 == 1` 传进 `sub_1400020B0`，继续用 `s3cr3t_k3y` 循环异或，解出来就是 16 字节的第二阶段密钥：

```python
key = b"s3cr3t_k3y"
enc = bytes([
    0x07, 0x5B, 0x06, 0x39, 0x00, 0x0D, 0x6F, 0x0D,
    0x7F, 0x1C, 0x05, 0x56, 0x0F, 0x26, 0x44, 0x1B,
])
level2_key = bytes(enc[i] ^ key[i % len(key)] for i in range(len(enc)))
print(level2_key)  # b'theK3y0fLevelTwo'
```

最后回到 `data/info.txt`，里面是一整段十六进制密文，交叉引用文件读取处能看到 `delta = 0x9E3779B9` 和 32 轮分组运算，密钥刚好 16 字节，标准的 **大端序 XTEA**：

```python
from pathlib import Path

key = b"theK3y0fLevelTwo"
ct = bytes.fromhex(Path("data/info.txt").read_text().strip())

def xtea_dec(block: bytes) -> bytes:
    v0 = int.from_bytes(block[:4], "big")
    v1 = int.from_bytes(block[4:], "big")
    k = [int.from_bytes(key[i:i + 4], "big") for i in range(0, 16, 4)]

    delta = 0x9E3779B9
    s = (delta * 32) & 0xffffffff
    for _ in range(32):
        v1 = (v1 - ((((v0 << 4) ^ (v0 >> 5)) + v0) ^ (s + k[(s >> 11) & 3]))) & 0xffffffff
        s = (s - delta) & 0xffffffff
        v0 = (v0 - ((((v1 << 4) ^ (v1 >> 5)) + v1) ^ (s + k[s & 3]))) & 0xffffffff

    return v0.to_bytes(4, "big") + v1.to_bytes(4, "big")

pt = b"".join(xtea_dec(ct[i:i + 8]) for i in range(0, len(ct), 8))
print(pt.decode(errors="ignore"))
```

跑出来的明文还藏着出题人的 MyGO!!!!! 彩蛋：

```
Pr0Checkingp0int
Kaname, MatchaBigParfait
Tomorin, 3ndurance1sH0ld1ng0n
Anno, TooY0ungTooS1mple
Soyo, PrudentGentleman
Taki,MuchJ0yLast1n9Peace
Here is the flag: flag{x7ea_1s_n0t_e4sy_6ut_us3ful}
it's not advising to save sensitive information locally.
```

鸭达!! 第一题顺利拿下：`flag{x7ea_1s_n0t_e4sy_6ut_us3ful}`

---

## 二、de_Shell：UPX 脱壳、满屏 SIMD 拆解与缺右括号的真相

### 2.1 脱壳与锁定入口

名字叫 `de_Shell`，DIE 扫一眼果然是经典 UPX 壳的 64 位 Linux ELF，先脱壳：

```bash
upx -d -o challenge.unpacked challenge
```

脱完居然没怎么 strip，核心函数 `check_flag` 名字直接明晃晃插在脸上，看 `main` 很直白：用 `%6s` 读最多 6 个字符丢给 `check_flag(nptr)`，返回 1 打印 `Correct key!`，返回 0 打印 `Wrong key!`，完全不打印 flag，说明秘密全在 `check_flag` 里

### 2.2 别被 SIMD 唬住：先抓边界和结构

点开 `check_flag` 的反编译，满屏全是 `_mm_shuffle_epi32`、`_mm_packus_epi16`、`_mm_srl_epi32`——当时第一反应就是“这 tm 啥啊”，其实这是编译器自动向量化（SIMD）展开后的结果

对付满屏 SIMD 千万别从第一行逐句硬翻，先抓**入口条件**、**固定数据**和**出口判断**：

1. **入口条件**：`strlen(nptr) == 6`，且 `*_ctype_b_loc()` 按位与 `0x800`（`isdigit`）判断 6 位全是数字，最后用 `strtoul(nptr, 0, 10)` 转成整数 `n`——也就是说密钥空间最大只有 `000000 ~ 999999` 一百万个，完全能秒级爆破
2. **固定数据**：循环 `do { ... } while (n2 != 2)` 跑两轮，每次从 `.rodata` 的 `0x20a0` 读 16 字节，总共正好 32 字节（紧接着 `0x20c0` 就是 `"Enter key: "`）：

```
0x20a0: 31 d6 37 39 d9 10 ad cf 9b 78 95 bf cb 86 bd 6f
0x20b0: 21 9e fd 9f 31 08 0f 19 8b 18 55 af a3 a6 37 87
```

3. **出口判断**：

```c
return (v41[0].m128i_i8[4] == 123)
    & (unsigned __int8)(_mm_cvtsi128_si32(_mm_load_si128(v41)) == 1734437990);
```

把 `1734437990` 转十六进制小端是 `0x67616c66`（`b"flag"`），`123` 是 `'{'`，说明程序最后**只检查解密结果是不是以 `flag{` 开头**

### 2.3 三步拆穿 SIMD 核心变换

把 `.rodata` 里 `0x2010 ~ 0x2090` 的常量向量一对照，整坨 SIMD 瞬间原形毕露，其实就干了三件极其朴素的事：

- **8 位循环左移 5 位（`rol5`）**：`xmmword_2060` 全是 `0xe0`，`xmmword_2050` 全是 `0x1f`，`((b << 5) & 0xe0) | ((b >> 3) & 0x1f)` 就是标准的 `rol5(b)`
- **减去 `(i * n) & 0xff`**：`0x2040 ~ 0x2010` 存的是下标 `0..15`，每轮末尾加 `xmmword_2090`（全是 `16`），两轮拼起来就是 `i = 0..31`，乘以广播后的整数 `n` 再截断到低 8 位
- **按小端异或 `n` 的对应字节**：后半截一大堆移位掩码其实只是在取 `n.to_bytes(4, "little")[i & 3]`

还原成标量 Python 只有三行，直接爆破 `0 ~ 999999`：

```python
ct = bytes.fromhex(
    "31d63739d910adcf9b7895bfcb86bd6f"
    "219efd9f31080f198b1855afa3a63787"
)

def rol5(b: int) -> int:
    return ((b << 5) & 0xff) | (b >> 3)

def recover(n: int) -> bytes:
    nb = n.to_bytes(4, "little")
    out = bytearray()
    for i, c in enumerate(ct):
        x = rol5(c)
        x = (x - ((i * n) & 0xff)) & 0xff
        x ^= nb[i & 3]
        out.append(x)
    return bytes(out)

for n in range(1_000_000):
    out = recover(n)
    if out.startswith(b"flag{"):
        print(f"{n:06d}", out)
```

跑出来的唯一命中结果：

```
521792 b'flag{42939579f0-de83f7fc15-54ba0'
```

### 2.4 关于缺少右花括号的大坑

刚看到 `flag{42939579f0-de83f7fc15-54ba0` 没右括号时，第一反应肯定是怀疑自己少读了一段密文，但回头核对 `.rodata` 二进制布局就彻底踏实了：`0x20a0 ~ 0x20bf` 刚好 32 字节，紧挨着 `0x20c0` 就是 `Enter key:`  字符串，后面确实不存在任何多余密文，且 `check_flag` 自己也只验前 5 字节 `flag{`

所以严格从二进制逻辑来讲，正确密钥是 `521792`（输入后输出 `Correct key!`），而恢复出来的 32 字节缓冲区本身就是被截断的 `flag{42939579f0-de83f7fc15-54ba0`（交平台时视情况补不补 `}` 即可）

---

## 三、brainfrick：反调试藏真身，多出 51 字节的魔改 Brainfuck

这道题是五道里最阴险也最过瘾的一道，差点直接掉进出题人的陷阱里

### 3.1 静态解出“假 Flag”的翻车现场

拿到一个无节头、UPX 加壳的 64 位静态 ELF（从符号和 `Io.Reader` 风格能认出是 Zig 编译的），老规矩先脱壳：

```bash
upx -d brainfrick -o brainfrick.unpacked
```

直接跑一下会打印 `Type your flag:` ，输短了抛 `error: EndOfStream`，输 50 个 `A` 才回 `nope.`，说明它固定读 50 字节

脱壳后符号很清晰：`brainfrick.main` 会把 `.data` 里 `0x1415640` 指向的全局字节串交给 `brainfrick.Interpreter.run` 执行：

```
program ptr = 0x1028d96  (按 LOAD 段基址 0x1000000 换算，文件偏移 = 0x28d96)
program len = 0x15427a   (1393274 字节)
```

跟进 `Interpreter.run` 里的分发分支和各个 helper，把这套魔改符号表全部翻成标准 Brainfuck：

| 魔改指令 | 底层动作 | 标准 BF |
| --- | --- | --- |
| `v` / `^` | 数据指针 `+1` / `-1` | `>` / `<` |
| `<` / `>` | 当前 cell `+1` / `-1` | `+` / `-` |
| `?` / `!` | 读 1 字节 / 输出当前 cell | `,` / `.` |
| `(` / `)` | 条件跳转循环 | `[` / `]` |

原本以为到这儿就结束了：把静态导出的 `1393274` 字节程序拿来写解释器、按指令步数做逐字节侧信道爆破，还真跑出来一个长得很像回事的字符串：

```
flag{c0ngr@t7lat3_u_g0t_a_f@k3_f1@g_tr7_it_a9a1n!}
```

里面明写着 `f@k3_f1@g`，拿去喂真实程序一验，果然回了句 `nope.`——**静态程序里的压根就是诱饵！**

### 3.2 `strace` 破案：反调试切真假程序 + ChaCha/zstd 运行时替换

既然解释器没错、程序也对得上，那肯定有东西在 `main` 之前偷偷改了全局 `program` 指针，直接 `strace -f` 一跑立马露馅：

```
openat(AT_FDCWD, "/proc/sys/kernel/yama/ptrace_scope", O_RDONLY|...) = 3
fork() = 1327
ptrace(PTRACE_ATTACH, 1326) = -1 EPERM (Operation not permitted)
```

好家伙，它在入口前偷偷塞了初始化反调试链（`0x13aa200`）：

```
0x13aa200
  ├── call 0x1236d10   // 读 ptrace_scope + fork 子进程反 attach 父进程
  │     └── 若检测到被调试：直接返回，后续沿用磁盘上的假 program！
  ├── call 0x1238150   // 正常环境：先 prctl(PR_SET_DUMPABLE, 0) 防止被 dump
  └── call 0x1238470   // ChaCha 流密钥异或解密 + zstd 解压出真 program，覆写 0x1415640/0x1415648！
```

这设计太损了：如果你挂着 `gdb` 或 `strace` 调它，反调试触发后它**既不崩也不退**，而是默不作声切回假程序，让你辛辛苦苦算出一句嘲讽你的假 flag

### 3.3 最小补丁 Dump 真实字节码 + 步数侧信道秒杀

要拿真实的运行时程序，千万别手搓去扒 `0x1238470` 里几万行硬编码常量——最省事的做法是在临时副本上打一个 5 字节补丁，在 `0x13aa226`（文件偏移 `0x3a9226`）直接 `e9 7a 00 00 00` 跳到 `0x13aa2a5`，干净绕过反调试和 `PR_SET_DUMPABLE=0`，让它自己把真程序解出来写进全局指针

等它输出完 `Type your flag:`  卡在等待输入时，用 Python 调 `libc.ptrace(PTRACE_ATTACH)` 挂上去从 `/proc/<pid>/mem` 把 `0x1415640` 指向的内存直接 dump 出来：

```python
import ctypes, os, struct, subprocess, time

PTRACE_ATTACH, PTRACE_DETACH = 16, 17
libc = ctypes.CDLL("libc.so.6", use_errno=True)

proc = subprocess.Popen(
    ["./brainfrick.patched_dumpable"],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
)
print("prompt =", proc.stdout.read(len(b"Type your flag: ")))
time.sleep(0.1)

assert libc.ptrace(PTRACE_ATTACH, proc.pid, None, None) == 0
os.waitpid(proc.pid, 0)

with open(f"/proc/{proc.pid}/mem", "rb", buffering=0) as mem:
    mem.seek(0x1415640)
    ptr, ln = struct.unpack("<QQ", mem.read(16))
    mem.seek(ptr)
    data = mem.read(ln)

open("program.real.bf", "wb").write(data)
libc.ptrace(PTRACE_DETACH, proc.pid, None, None)
proc.kill()
```

对比一下长度直接看乐了：

```
fake program len = 0x15427a = 1393274
real program len = 0x1542ad = 1393325
```

**只多了 51 字节**，就硬生生把整道题劈成了两条世界线

接下来把连续的 `+-<>` 合并成游程编码 token 提速，然后在刚输出完 `Type your flag:`  之后、进入结果输出分支之前（`stop_ti = 57155`）截停统计总执行步数——逐字节校验每猜对一位，指令步数就会比错误字符陡增一万多步：

```python
from pathlib import Path

raw = Path("program.real.bf").read_bytes()
mp = {
    ord("v"): ord(">"), ord("^"): ord("<"),
    ord("<"): ord("+"), ord(">"): ord("-"),
    ord("!"): ord("."), ord("?"): ord(","),
    ord("("): ord("["), ord(")"): ord("]"),
}
bf = bytes(mp[c] for c in raw if c in mp)

tokens = []
i = 0
while i < len(bf):
    c = bf[i]
    j = i
    if c in b"+-<>":
        while j < len(bf) and bf[j] == c:
            j += 1
        tokens.append((c, j - i))
        i = j
    else:
        tokens.append((c, 1))
        i += 1

stack, match = [], {}
for ti, (op, _) in enumerate(tokens):
    if op == ord("["):
        stack.append(ti)
    elif op == ord("]"):
        j = stack.pop()
        match[ti], match[j] = j, ti

def run(inp: bytes, stop_ti=None):
    tape = [0] * 256
    ptr = ti = ii = steps = 0
    out = bytearray()
    while ti < len(tokens):
        if stop_ti is not None and ti == stop_ti:
            return steps, bytes(out)
        op, arg = tokens[ti]
        if op == ord("+"):
            tape[ptr] = (tape[ptr] + arg) & 0xff; steps += arg
        elif op == ord("-"):
            tape[ptr] = (tape[ptr] - arg) & 0xff; steps += arg
        elif op == ord(">"):
            ptr = (ptr + arg) & 0xff; steps += arg
        elif op == ord("<"):
            ptr = (ptr - arg) & 0xff; steps += arg
        elif op == ord(","):
            tape[ptr] = inp[ii] if ii < len(inp) else 10; ii += 1; steps += 1
        elif op == ord("."):
            out.append(tape[ptr]); steps += 1
        elif op == ord("["):
            steps += 1
            if tape[ptr] == 0: ti = match[ti]
        elif op == ord("]"):
            steps += 1
            if tape[ptr] != 0: ti = match[ti]
        ti += 1
    return steps, bytes(out)

known = bytearray(b"A" * 50)
for pos in range(49):
    best_ch = max(range(32, 127), key=lambda ch: run(bytes(known[:pos] + bytes([ch]) + known[pos + 1:]), 57155)[0])
    known[pos] = best_ch

# 最后一位直接看完整输出，避免分支前步数微差干扰（'|' 会比 '}' 多 2 步）
for ch in range(32, 127):
    cand = bytes(known[:49] + bytes([ch]))
    if run(cand)[1].endswith(b"correct!\n"):
        print(cand.decode())
        break
```

最后拿未打补丁、未挂 `strace` 的原始程序实测输入：

```
flag{u_kN0w?_bR@1nF7cK_1s_@_v3r7_s1mPl3_lAnGu@g3!}
-> Type your flag: correct!
```

稳稳拿下

---

## 四、v.AppImage：Ren’Py 套壳、线段树栈 VM 与 Z3 线性求解

### 4.1 解包定位 Native 校验库

`v.AppImage` 是 Linux 下的自解压镜像，别急着找虚拟机运行，直接用 `7z x v.AppImage` 解开，一眼就能看到 `game/script.rpy` 和 `renpy/`——原来是个 Ren’Py 做的文字冒险游戏

这种引擎套壳题不需要去翻引擎本体，直接在 `game/` 下 `rg` 搜 `input|check_flag|TRUE END`，马上在 `game/script.rpy` 末尾定位到核心逻辑：

```renpy
init python:
    from kioku import check_flag
...
$ answer = renpy.input("", default="").strip()
if check_flag(answer):
    "至少现在,我和你永远在一起了"
    "TRUE END"
```

顺着 `kioku/_native.py` 追下去，逻辑非常清爽：先用 `os.path.dirname(os.path.abspath(__file__))` 拿当前目录，再通过 `platform.machine()` 拼出平台路径，最后用 `ctypes.CDLL` 动态加载 `game/python-packages/kioku/_bin/linux_x86_64/libkioku.so`，把 Python 的 `str` 编码成字节流 `c_char_p` 传给 C 层的 `check_flag`

### 4.2 两条独立分支：先捡简单的 Part 2

查看 `libkioku.so` 导出符号，找到 `check_flag`（`0x1af0`），它只是个薄包装，直接跳到 `0x18b0`

`0x18b0` 的结构很有意思——它先后算了两个校验结果，最后用一条 `or eax, ecx` 把两个分支**或**在一起返回！也就是说有两个独立的正确输入都能触发 TRUE END

先看后面那条很直白的 XOR 分支：`.rodata` 里 `0x15bf0` 放着 64 字节目标值，`0x15c30` 放着密钥 `"I_l0v3_rkk"`，输入右侧补 `\0` 到 64 字节后循环异或比对，十行 Python 秒出 `part2`：

```python
from pathlib import Path

p = Path("libkioku.so").read_bytes()
expected = p[0x15BF0:0x15BF0 + 64]
key = p[0x15C30:p.index(b"\0", 0x15C30)]
answer = bytes(expected[i] ^ key[i % len(key)] for i in range(64)).rstrip(b"\0")
print(answer.decode())
# part2:@oKv_v4k@r3_NO_u7a_vo_aN4t@_w0_uChI0To$U
```

### 4.3 硬骨头 Part 1：三元异或表 + 线段树栈 VM + Z3

回头看开头通过全局函数指针（`0x17038`）调用的第一个分支 `0x11a0`：

1. 一进来先在栈上用三层循环建了一张 `64 * 64 * 64 = 262144`（`0x40000`）大小的查找表：

```c
table[(i << 12) + (j << 6) + k] = s[i] ^ s[j] ^ s[k];
```

2. 紧接着从 `.rodata + 0x2030` 拷贝了 `0x13bb9` 字节的自定义 VM 字节码，通过 `.rodata + 0x2000` 的跳表分发 `1..10` 十条指令：

```
1  push imm32
2~8  add / mul / and / or / xor / shl / shr
9  对维护的 ZKW 线段树做区间 XOR 更新 [l, r) ^= val
10 查询线段树位置 idx 处的异或总值，并与栈顶 expected 比对
```

乍一看又是栈 VM 又是线段树，好像很吓人，但抽离出数学本质就一下子清亮了：**线段树的区间更新值全是跟输入无关的纯常量！**

只要我们离线把 VM 跑一遍，顺手维护一棵只存常量掩码的线段树，每遇到一次 `opcode 10`（查询位置 `idx` 期望等于 `expected`），把路径上累积的常量掩码 `delta` 异或回来，剩下的约束就是一条极其干净的三元线性异或方程：

```
s[idx >> 12] ^ s[(idx >> 6) & 63] ^ s[idx & 63] == expected ^ delta
```

在 `GF(2)` 上这是最普通的线性方程组，直接喂给 Z3 的 8 位 `BitVec` 瞬间就能出解：

```python
from pathlib import Path
import struct
from z3 import BitVec, Solver, sat

p = Path("libkioku.so").read_bytes()
bc = p[0x2030:0x2030 + 0x13BB9]
MASK = 0xffffffff

def s32(x):
    x &= MASK
    return x - 0x100000000 if x & 0x80000000 else x

base = 0x40000
seg = [0] * (base * 2)
stack, queries = [], []
ip = 0

while ip < len(bc):
    op = bc[ip]; ip += 1
    if op == 0:
        break
    if op == 1:
        stack.append(struct.unpack_from("<I", bc, ip)[0]); ip += 4
    elif op in (2, 3, 4, 5, 6, 7, 8):
        a, b = stack.pop(), stack.pop()
        res = {
            2: a + b, 3: a * b, 4: a & b, 5: a | b,
            6: a ^ b, 7: a << (b & 31), 8: a >> (b & 31),
        }[op]
        stack.append(res & MASK)
    elif op == 9:
        l, r, val = s32(stack.pop()), s32(stack.pop()), stack.pop() & MASK
        L, R = base + l, base + r
        while L < R:
            if L & 1: seg[L] ^= val; L += 1
            if R & 1: R -= 1; seg[R] ^= val
            L >>= 1; R >>= 1
    elif op == 10:
        idx, expected = s32(stack.pop()), stack.pop() & MASK
        delta, q = 0, base + idx
        while q > 0:
            delta ^= seg[q]; q >>= 1
        queries.append((idx, expected ^ delta))

x = [BitVec(f"x{i}", 8) for i in range(64)]
solver = Solver()
for idx, target in queries:
    solver.add((x[idx >> 12] ^ x[(idx >> 6) & 63] ^ x[idx & 63]) == target)
for ch in x:
    solver.add(ch >= 0x20, ch <= 0x7e)

assert solver.check() == sat
m = solver.model()
print(bytes(m.eval(x[i], model_completion=True).as_long() for i in range(64)).decode())
```

两条分支全解结果：

```
part1:Yvm1_g4_5hIn@2i_h#Jlk37a_h0NoO_yc2oRa_Wo_k0or4$e73_r1n_7o_
part2:@oKv_v4k@r3_NO_u7a_vo_aN4t@_w0_uChI0To$U
```

---

## 五、ezaim.apk.1：披着 APK 外皮的 Godot Native 逆向

### 5.1 别在 JADX 里死磕：换路进 Godot 世界

拿到 `ezaim.apk.1`（末尾的 `.1` 纯属下载器整的活，本质还是 APK），照惯例先丢进 JADX 看壳，结果满眼全是：

```
com.godot.game.GodotApp
org.godotengine.godot.GodotActivity
System.loadLibrary("godot_android")
```

这就不是普通 `MainActivity -> Button.onClick -> check()` 的安卓题，Java 层只是个启动器，如果还傻傻在 JADX 里搜 `flag`、`check`，大概率只会陷入“明明打开了 APK 怎么全是引擎代码”的死胡同

立刻换路，把 APK 当 zip 直接 `7z x` 解开，关键文件一下全蹦出来了：

```
assets/export_presets.cfg
assets/scenes/game_world/end_game_ui/flag_label.gdc
assets/native/adsec/adsec.gdextension
lib/x86_64/libadsec.so
lib/arm64-v8a/libadsec.so
```

虽然 `export_presets.cfg` 里写着 `encrypt_pck=true`，但回头一看 `.gdc` 脚本直接裸躺在 `assets/scenes` 里——**题目并没有把门焊死，它只是把门修得像墙**，`strings` 扫 `flag_label.gdc` 直接看到 `random` 场景出 `PART1:flag{`、`tracking` 场景出 `PART2:flag{`

再看 `adsec.gdextension`，入口符号 `adsec_library_init` 指向自定义 Native 扩展 `libadsec.so`，扫一眼 x86_64 版 `libadsec.so` 的字符串：

```
ADSec
SecretFunction1
SecretFunction2
frida-agent / frida-gadget / /proc/self/maps / /proc/self/status
```

`SecretFunction1`、`SecretFunction2`——诶呦我，送到嘴边的函数名！至于后面那一堆反 Frida 检查，那是给动态 Hook 准备的，咱们直接走静态分析就当它不存在

### 5.2 追踪 GDExtension 注册与两套算法

拖进 IDA，导出表只有 `adsec_library_init`，因为那两个函数是通过 Godot GDExtension API 动态注册进去的，对字符串做交叉引用很快就能在 `.data` 里找到对应的两个函数指针：

```
SecretFunction1 -> sub_28E0
SecretFunction2 -> sub_30E0
```

#### SecretFunction1（`sub_28E0`）

开头先用 `0x5a` 和 `0xa5` 异或解出四段隐藏常量：

- 自定义 Base64 码表：`QWERTYUIOPASDFGHJKLZXCVBNMabcdefghijklmnopqrstuvwxyz9876543210-_`
- 密文：`vnJr9g477T2cGmdSC7d6s8ej3PYD5TVV`（解码后 24 字节）
- 密钥一：`This_is_right_key`（RC4 密钥）
- 密钥二：`This_is_fake_key`（XTEA 密钥——出题人嘴上说 fake，手上却真的拿来当 XTEA key，属于标准迪克行为）

完整流程：`自定义 Base64 解码 -> 小端 XTEA 解密 -> RC4 流解密后再逐字节异或 0xcc`，取前 20 字节得到第一段：`H0p3_d3f3rr3d_m4k37h`

#### SecretFunction2（`sub_30E0`）

同样先异或还原出三段常量：标准 Base64 码表、44 字节密文 `HqSwFwy9VLjz3C9qw4VhHjzQ/Y2Pxhr0HIn76rCV71Q=`（解码后 32 字节），以及 16 字节密钥 `"std::abort();;;;"`

一开始很自然地直接拿标准 AES-128-ECB 去解，结果出来一坨乱码——坏了，果然动过手脚！点进 `sub_3240` 和 `sub_3850` 一看，结构确实是完整的 AES-128-ECB + PKCS#7 去填充，唯独 S-box 是从 `0xa60` 的 256 字节原始表按仿射下标重排生成的：

```python
sbox = [raw_sbox[(i * 0x1d + 0x25) & 0xff] for i in range(256)]
```

### 5.3 完整一键解密脚本

不能偷懒调现成密码库，手写一份支持自定义 S-box 的 AES 解密把两段一并吐出来：

```python
from pathlib import Path

p = Path("libadsec.so").read_bytes()

def xordata(off, n, k):
    return bytes(b ^ k for b in p[off:off + n])

def b64_custom(s, alphabet, outlen=None):
    out, i = bytearray(), 0
    while i < len(s):
        vals, pad = [], 0
        for _ in range(4):
            ch = s[i]; i += 1
            if ch == ord("="):
                vals.append(0); pad += 1
            else:
                vals.append(alphabet.index(ch))
        v = (vals[0] << 18) | (vals[1] << 12) | (vals[2] << 6) | vals[3]
        for sh, need in ((16, True), (8, pad < 2), (0, pad < 1)):
            if need:
                out.append((v >> sh) & 0xff)
                if outlen is not None and len(out) >= outlen:
                    return bytes(out)
        if pad:
            break
    return bytes(out)

def xtea_dec(data, key):
    ks = [int.from_bytes(key[i:i + 4], "little") for i in range(0, 16, 4)]
    out = bytearray()
    for off in range(0, len(data), 8):
        v0 = int.from_bytes(data[off:off + 4], "little")
        v1 = int.from_bytes(data[off + 4:off + 8], "little")
        delta, s = 0x9e3779b9, 0xc6ef3720
        for _ in range(32):
            v1 = (v1 - (((((v0 << 4) & 0xffffffff) ^ (v0 >> 5)) + v0) ^ ((s + ks[(s >> 11) & 3]) & 0xffffffff))) & 0xffffffff
            s = (s - delta) & 0xffffffff
            v0 = (v0 - (((((v1 << 4) & 0xffffffff) ^ (v1 >> 5)) + v1) ^ ((s + ks[s & 3]) & 0xffffffff))) & 0xffffffff
        out += v0.to_bytes(4, "little") + v1.to_bytes(4, "little")
    return bytes(out)

def rc4_xor_cc(key, data, n):
    sbox, j = list(range(256)), 0
    for i in range(256):
        j = (j + sbox[i] + key[i % len(key)]) & 0xff
        sbox[i], sbox[j] = sbox[j], sbox[i]
    i = j = 0
    out = bytearray()
    for x in data[:n]:
        i = (i + 1) & 0xff
        j = (j + sbox[i]) & 0xff
        sbox[i], sbox[j] = sbox[j], sbox[i]
        out.append(x ^ sbox[(sbox[i] + sbox[j]) & 0xff] ^ 0xcc)
    return bytes(out)

def gf_mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = ((a << 1) ^ 0x1b) & 0xff if a & 0x80 else (a << 1) & 0xff
        b >>= 1
    return r

raw_sbox = p[0xa60:0xb60]
sbox = [raw_sbox[(i * 0x1d + 0x25) & 0xff] for i in range(256)]
inv_sbox = [0] * 256
for i, v in enumerate(sbox):
    inv_sbox[v] = i
rcon = p[0xb60:0xb70]

def custom_aes_dec(ct, key):
    exp = bytearray(176)
    exp[:16] = key
    r = 0
    for off in range(16, 176, 4):
        t = bytearray(exp[off - 4:off])
        if off % 16 == 0:
            t = bytearray(sbox[x] for x in (t[1:] + t[:1]))
            t[0] ^= rcon[r]; r += 1
        for i in range(4):
            exp[off + i] = exp[off - 16 + i] ^ t[i]

    mapping = [0, 13, 10, 7, 4, 1, 14, 11, 8, 5, 2, 15, 12, 9, 6, 3]
    def inv_mix(st):
        for base in range(0, 16, 4):
            a, b, c, d = st[base:base + 4]
            st[base:base + 4] = [
                gf_mul(a, 0x0e) ^ gf_mul(b, 0x0b) ^ gf_mul(c, 0x0d) ^ gf_mul(d, 0x09),
                gf_mul(a, 0x09) ^ gf_mul(b, 0x0e) ^ gf_mul(c, 0x0b) ^ gf_mul(d, 0x0d),
                gf_mul(a, 0x0d) ^ gf_mul(b, 0x09) ^ gf_mul(c, 0x0e) ^ gf_mul(d, 0x0b),
                gf_mul(a, 0x0b) ^ gf_mul(b, 0x0d) ^ gf_mul(c, 0x09) ^ gf_mul(d, 0x0e),
            ]

    pt = bytearray()
    for off in range(0, len(ct), 16):
        st = bytearray(ct[off:off + 16])
        for i in range(16): st[i] ^= exp[160 + i]
        for rnd in range(9, 0, -1):
            st = bytearray(inv_sbox[st[src]] for src in mapping)
            for i in range(16): st[i] ^= exp[rnd * 16 + i]
            inv_mix(st)
        st = bytearray(inv_sbox[st[src]] for src in mapping)
        for i in range(16): st[i] ^= exp[i]
        pt += st
    return bytes(pt[:-pt[-1]])

part1 = rc4_xor_cc(
    xordata(0x990, 17, 0xa5),
    xtea_dec(b64_custom(xordata(0x970, 32, 0x5a), xordata(0x930, 64, 0x5a), 24), xordata(0x9b0, 16, 0xa5)),
    20,
)
part2 = custom_aes_dec(
    b64_custom(xordata(0xa00, 44, 0x5a), xordata(0x9c0, 64, 0x5a), 32),
    xordata(0xa30, 16, 0xa5),
)
print(f"flag{{{part1.decode()}{part2.decode()}}}")
```

拼出最终 flag：

```
flag{H0p3_d3f3rr3d_m4k37h_7h3_50m37h1n6_51ck!}
```

回头看这五道题，最让人有感触的其实是最后这道 `ezaim` 和 `brainfrick`——题目的路标其实一直都在，只是出题人喜欢把路标插在另一个世界里：你盯着静态字节码看，它把真程序藏在反调试之后；你盯着 JADX 的 Java 层看，它把逻辑藏在 Godot 的 Native 扩展里，做逆向最怕的不是算法难，而是沿着一条假路闷头钻到底，忘了抬头看看自己是不是该换条路走了

[← PREV · 同目录上一篇

4.15 特长班赛 CTF Writeup](/posts/wp-2026-04-special-class-ctf)[同目录下一篇 · NEXT →

长城杯 2026 RE 题解](/posts/wp-2026-12-ccb-ciscn-prelim-reverse)

## >_RELATED NOTES

[招新与命题官解09-18

ZYPC×ADCTF 新生赛 RE & Mobile

#Writeup#Reverse](/posts/wp-2026-freshman-reverse-mobile "ZYPC × ADCTF 2026 新生赛 Reverse & Mobile 官解与原理讲解")[招新与命题官解10-18

ZYPC-SEC 2026 二面官解

#Writeup#Reverse](/posts/wp-2026-10-lab-second-interview "ZYPC-SEC 2026 招新「二面」逆向三题官解与 PE 原理讲解")[招新与命题官解09-21

ZYPC-SEC 2026 一面官解

#Writeup#Reverse](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")

## >_COMMENTS
