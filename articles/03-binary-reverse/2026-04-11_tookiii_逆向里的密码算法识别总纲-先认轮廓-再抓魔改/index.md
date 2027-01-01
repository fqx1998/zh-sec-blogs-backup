---
title: 逆向里的密码算法识别总纲：先认轮廓，再抓魔改
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/crypto-algorithm-recognition-guide
published_at: '2026-04-11'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 在做逆向题面对未知编码或加密函数时的四步排查清单：先看数据形态，再查静态表、循环骨架与特征常数，覆盖魔改 Base64、RC4、TEA 家族以及 AES/SM4/常见哈希的快速定位
license: 版权归原作者所有
content_hash: sha256:9fe45b2d0bf03102926a4290975214425c42b08f9019bad75808635a4c01deca
---

> **原文标题**：逆向里的密码算法识别总纲：先认轮廓，再抓魔改
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/crypto-algorithm-recognition-guide>
> **发布日期**：2026-04-11 ｜ **归档日期**：2027-01-02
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

- [一、四步排查法：拿到陌生加密函数先看什么？](#一四步排查法拿到陌生加密函数先看什么)
- [二、三大高频选手的特征与常见魔改套路](#二三大高频选手的特征与常见魔改套路)
- [2.1 Base64 与魔改码表](#21-base64-与魔改码表)
- [2.2 RC4 流密码](#22-rc4-流密码)
- [2.3 TEA / XTEA / XXTEA 家族](#23-tea--xtea--xxtea-家族)
- [三、常见密码 & 哈希特征速查表](#三常见密码--哈希特征速查表)
- [四、新手最容易踩的几个坑](#四新手最容易踩的几个坑)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🔐密码学](/posts?cat=ctf%2Fcrypto)

CTF 安全笔记 / 密码学·2026-04-11·约 10 分钟阅读

在做逆向题面对未知编码或加密函数时的四步排查清单：先看数据形态，再查静态表、循环骨架与特征常数，覆盖魔改 Base64、RC4、TEA 家族以及 AES/SM4/常见哈希的快速定位

[#Crypto](/posts?tag=Crypto)[#Reverse](/posts?tag=Reverse)[#IDA](/posts?tag=IDA)

做逆向久了会发现，真正拉开解题速度差距的往往不是谁更能一行行硬啃汇编，而是**扫几眼反编译伪代码，心里突然蹦出一句“等等，这玩意儿怎么这么像 RC4 / TEA / 魔改 Base64”**

只要先把算法轮廓认出来，省下来的就不是十分钟而是大半天——因为每种算法的破解姿势完全不同：Base64 只需要抠码表，RC4 重点抓 KSA/PRGA 和密钥，TEA 盯住轮数、Delta 和 `sum` 顺序，AES/SM4 则看 S-box 和工作模式

在把 AES、DES、RC4、SM4、TEA 逐篇拆细之前，先把这套用来快速定位算法的“总纲清单”整理在最前面

---

## 一、四步排查法：拿到陌生加密函数先看什么？

千万别一上来就盯着第一行位运算往死里算，我一般按下面这个顺序从粗到细筛一遍：

1. **先看输入输出的数据形态**
   - 输出全是可见 ASCII、字符集很窄、末尾常见 `=` 补齐 → 优先怀疑 **Base64 / Base32**；若字符集去掉 `0OIl` 且**绝无 `=` 填充**，多为 **Base58**
   - 密文长度严格是 **8 字节倍数** → 重点看 **TEA / XTEA / DES**（注：XXTEA 处理的是整段 32-bit word 数组，密文长度为 **4 字节倍数**，不一定凑满 8 字节倍数）
   - 密文长度严格是 **16 字节倍数** → 重点看 **AES / SM4**（以及 PKCS#7 填充）
   - 输入输出**逐字节等长**（给 19 字节就吐 19 字节）→ 优先怀疑 **XOR / RC4 / ChaCha 等流密码** 或 **CTR/OFB/CFB 流式分组模式**
2. **再扫 `.rdata` / `.data` 里有没有静态表**
   - 长度 `64` 的可见字符表 → Base64（换表就是魔改 Base64）
   - 长度 `256` 的运行时初始化数组（`0..255`）→ RC4 的 S 盒
   - 长度 `256` 的只读常量表 → 重点比对 **AES S-box**（开头 `63 7C 77 7B F2 6B 6F C5`）或 **SM4 S-box**（开头 `D6 90 E9 FE CC E1 3D B7`）
3. **接着看核心循环骨架**
   - 3 字节拆成 4 组 6 位查表 → Base64
   - 两个 256 次循环 + 频繁 `swap(S[i], S[j])` + 末段逐字节异或 → RC4
   - 两个 32 位整数交替更新 + 32 轮（或 16/24/64 轮）累加常数 → TEA 家族
   - 10/12/14 轮 `SubBytes / ShiftRows / MixColumns / AddRoundKey` 或查 `T-table` → AES
4. **最后再核对特征常数（千万别只信常数！）**
   - 常数最容易被出题人随手改掉当魔改题，所以**结构优先于常数**

---

## 二、三大高频选手的特征与常见魔改套路

### 2.1 Base64 与魔改码表

严格说 Base64 只是编码不是加密，但在 CTF 逆向里出场率高到离谱

它的核心动作就两步：**每 3 字节（24 bit）切成 4 组 6 bit，拿每组 0~63 的数值去查一张 64 字符表**，末尾不足 3 字节补 `=`

在反编译伪代码里几乎长一个样：

```c
out[0] = table[in[0] >> 2];
out[1] = table[((in[0] & 0x03) << 4) | (in[1] >> 4)];
out[2] = table[((in[1] & 0x0F) << 2) | (in[2] >> 6)];
out[3] = table[in[2] & 0x3F];
```

看到 `>> 2`、`<< 4`、`<< 2`、`& 0x3F` 再加一张 64 字节表，基本就是举牌子自报家门了

**最常见的魔改**：把标准码表 `A-Za-z0-9+/` 换成自定义顺序（甚至动态 XOR 解出一张新表），或者改掉末尾的补齐字符 `=`；识别后处理极其简单——直接把程序里的自定义码表抠出来建反向字典或 `str.maketrans` 映射回标准 Base64 即可：

```python
import base64

std = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
custom = "QWERTYUIOPASDFGHJKLZXCVBNMabcdefghijklmnopqrstuvwxyz0123456789+/"
cipher = "待解码密文"
# 若魔改了补齐符，先 .replace(custom_pad, "=") 再解码
print(base64.b64decode(cipher.translate(str.maketrans(custom, std))))
```

### 2.2 RC4 流密码

RC4 的代码骨架极具辨识度，全靠四个关键词自报家门：**`256`、`swap`、双游标 `i/j`、逐字节异或**

```c
// 1. 初始化 + KSA 密钥调度
for (i = 0; i < 256; i++) S[i] = i;
for (i = 0, j = 0; i < 256; i++) {
    j = (j + S[i] + key[i % keylen]) & 0xFF;
    swap(S[i], S[j]);
}
// 2. PRGA 伪随机流生成 + 异或
i = j = 0;
for (n = 0; n < len; n++) {
    i = (i + 1) & 0xFF;
    j = (j + S[i]) & 0xFF;
    swap(S[i], S[j]);
    out[n] = in[n] ^ S[(S[i] + S[j]) & 0xFF];
}
```

**常见魔改**：

- 初始化 `S[i]` 不是 `i`（比如倒序 `255 - i` 或加偏移）
- KSA 阶段多异或了一个盐值或改了取模
- PRGA 异或完后再顺手异或一个常量（比如 `^ 0xCC`）或加减某偏移

而且因为 RC4 本质是**对称异或流**，标准 RC4 加解密完全是同一份代码；碰到魔改只需盯紧每一步字节运算顺序，原样抄成 Python 即可

### 2.3 TEA / XTEA / XXTEA 家族

TEA 家族在逆向里有个门牌号级别的特征常数：**`0x9E3779B9`**（黄金分割衍生常数，有时编译器会把它优化成减它的 32 位补码相反数 `-delta mod 2^32 =` **`0x61C88647`**，注意不是按位取反 `~delta = 0x61C88646`！）

标准 TEA 的一轮长这样：

```c
sum += 0x9E3779B9;
v0 += ((v1 << 4) + k0) ^ (v1 + sum) ^ ((v1 >> 5) + k1);
v1 += ((v0 << 4) + k2) ^ (v0 + sum) ^ ((v0 >> 5) + k3);
```

看到成对 32 位整数反复做 **`<< 4`、`>> 5`、三段异或 + 累加 `sum`**，哪怕 Delta 被改成别的值也八九不离十是换皮 TEA

**做 TEA 逆向必查的四个坑**：

1. **Delta 与轮数**：是不是 `0x9E3779B9`？跑了 32 轮还是 24/64 轮？
2. **大端还是小端**：分组拆成 `v0, v1` 和密钥拆成 `k[0..3]` 时要核对字节序
3. **`sum += DELTA` 的位置**：是在 `v0` 更新之前（标准 TEA），还是夹在 `v0` 和 `v1` 之间（XTEA 及大量魔改 TEA）？这直接决定解密循环里 `sum -= DELTA` 放哪一行！
4. **Python 32 位截断**：写脚本每一步加减和左移后务必 `& 0xFFFFFFFF`

---

## 三、常见密码 & 哈希特征速查表

平时在 IDA 里用 `FindCrypt` 插件扫不出来（或者常量被轻微改过）时，直接对照下面这张特征表人工复核最稳：

| 算法类别 | 常见算法 | 最显眼的特征常量 / 结构指纹 |
| --- | --- | --- |
| 编码 | Base64 / Base32 | Base64：`>> 2`、`& 0x3F`、64 字符表、末尾 `=` 补齐；Base32：按 5-bit 切片（`& 0x1F`）、32 字符表、末尾 `=` 可达 1/3/4/6 个 |
| 编码 | Base58 | 58 字符表（剔除 `0OIl`）、大数反复除 58 取余、**无 `=` 填充** |
| 流密码 | RC4 | `S[256]` 填 `0..255`、KSA/PRGA 频繁 `swap`、`& 0xFF` |
| 流密码 | ChaCha20 / Salsa20 | 魔数 `"expand 32-byte k"`（128-bit 为 `16-byte`）；ChaCha20 循环左移 **16,12,8,7**，Salsa20 为 **7,9,13,18** |
| 轻分组 | TEA / XTEA / XXTEA | `0x9E3779B9`（或 `-delta` `0x61C88647`）、`<< 4` 与 `>> 5` |
| 分组密码 | AES | S-box 开头 `63 7C 77 7B`、逆 S-box `52 09 6A D5`、Rcon `01 02 04 08 10 20 40 80 1B 36` |
| 分组密码 | DES | 固定置换表 IP / E / P / 8 个 S-box、64 位分组 16 轮 Feistel |
| 国密分组 | SM4 | 系统参数 `FK = {A3B1BAC6, 56AA3350, 677D9197, B27022DC}`、S-box 开头 `D6 90 E9 FE`、32 轮 |
| 哈希 | MD5 | 初始向量 `0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476`、64 个正弦表常量 `0xD76AA478...` |
| 哈希 | SHA-256 | 初始向量 `0x6A09E667, 0xBB67AE85...`、64 个立方根常数 `0x428A2F98...` |
| 校验 | CRC32 | 多项式 `0xEDB88320`（反转）或 `0x04C11DB7`、256 项 `uint32` 查找表 |

---

## 四、新手最容易踩的几个坑

1. **一见加密就往 AES 上猜**：实战和 CTF 里 70% 以上的算法其实是魔改 Base64、XOR、RC4 和 TEA
2. **只背常数不看骨架**：一旦出题人顺手把 `0x9E3779B9` 换成自己的生日，只靠 `FindCrypt` 就会直接抓瞎，盯住循环骨架才能百发百中
3. **混淆“单向哈希”和“可逆加密”**：认出 MD5 / SHA-256 之后就别傻傻找解密脚本了，要么查彩虹表/爆破短输入，要么去排查程序校验逻辑本身
4. **不写小样本验证**：怀疑某个函数是魔改版标准算法时，直接拿一组全 `0` 或 `"12345678"` 丢进调试器看密文，再跟自己的 Python 复刻版比对，一秒钟就能确认猜得对不对

接下来 `CTF / Crypto` 目录里的四篇专题（AES/DES、RC4、SM4、TEA 家族），就会把上面这些骨架拆开细讲到底层轮函数和解密脚本

[← PREV

NW.js 整合包卡密验证分析](/posts/nwjs-key-vault-verification-analysis)[同目录下一篇 · NEXT →

AES 与 DES：分组密码原理与逆向识别](/posts/aes-des)

## >_RELATED NOTES

[密码学05-13

TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别

#Crypto#Reverse](/posts/tea-family "TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别")[密码学05-13

SM4 国密分组算法整理与逆向定位

#Crypto#Reverse](/posts/sm4 "SM4 国密分组算法整理与逆向定位")[密码学05-13

RC4 / ARC4 算法原理与逆向拆解

#Crypto#Reverse](/posts/rc4 "RC4 / ARC4 算法原理与逆向拆解")

## >_COMMENTS
