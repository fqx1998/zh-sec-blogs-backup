---
title: Wireshark 抓包实战拆解：从 DNS 解析到 TCP 握手、HTTP 响应与四次挥手
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/wireshark-tcp-http-packet-analysis
published_at: '2026-12-08'
archived_at: '2027-01-01'
category: 13-network-system
tags: []
summary: 拿一份 13 帧完整真实抓包样本，从底层逐帧拆解一次普通 HTTP 访问的全生命周期：DNS A 记录解析、TCP 三次握手与 WScale 窗口缩放、Transfer-Encoding chunked 响应、四次挥手、IPv4
  20 字节首部字段以及 Scapy 自动化解析脚本
license: 版权归原作者所有
content_hash: sha256:97c1aca3e2552859b5a016a976a1462eb5b66cd3b496aa2531fa0a3ac9c7a91e
---

> **原文标题**：Wireshark 抓包实战拆解：从 DNS 解析到 TCP 握手、HTTP 响应与四次挥手
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/wireshark-tcp-http-packet-analysis>
> **发布日期**：2026-12-08 ｜ **归档日期**：2027-01-01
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

>_📑 本篇目录 (8)▸

- [一、13 帧全景：一次 GET / 在网络层到底跑了什么？](#一13-帧全景一次-get--在网络层到底跑了什么)
- [二、四个最容易在抓包里看懵的实战细节](#二四个最容易在抓包里看懵的实战细节)
- [2.1 为什么握手后的 Window 突然从 65535 跌成 255 和 16？](#21-为什么握手后的-window-突然从-65535-跌成-255-和-16)
- [2.2 SYN、FIN 和数据长度怎么推动 Seq / Ack？](#22-synfin-和数据长度怎么推动-seq--ack)
- [2.3 为什么 #8 之后又单独冒出 5 字节的 #9（0\r\n\r\n）？](#23-为什么-8-之后又单独冒出-5-字节的-90rnrn)
- [2.4 从 IPv4 20 字节首部顺手看破操作系统指纹](#24-从-ipv4-20-字节首部顺手看破操作系统指纹)
- [三、用 Scapy 写一个可复现协议分析脚本](#三用-scapy-写一个可复现协议分析脚本)
- [四、常用本地网络排障命令小抄](#四常用本地网络排障命令小抄)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🌐Web 与杂项](/posts?cat=ctf%2Fweb-misc)

CTF 安全笔记 / Web 与杂项·2026-12-08·约 11 分钟阅读

拿一份 13 帧完整真实抓包样本，从底层逐帧拆解一次普通 HTTP 访问的全生命周期：DNS A 记录解析、TCP 三次握手与 WScale 窗口缩放、Transfer-Encoding chunked 响应、四次挥手、IPv4 20 字节首部字段以及 Scapy 自动化解析脚本

[#Web](/posts?tag=Web)[#Misc](/posts?tag=Misc)[#Python](/posts?tag=Python)

之前整理 Web 安全笔记时总停留在 HTTP 报文文字层面，真去抓一次最普通的明文 `GET http://example.com/`，把底层 13 帧以太网 / IPv4 / UDP / TCP 数据包摊开一帧帧核对，才真正把教科书上的“三次握手、序列号累加、滑动窗口缩放和四次挥手”和真实字节流严丝合缝对上了号

这篇拿实测抓到的 13 帧样本做一次逐帧拆解，顺手贴上用 Scapy 写的自动化解析脚本和几条平时查网络排障最常用的命令

---

## 一、13 帧全景：一次 `GET /` 在网络层到底跑了什么？

从客户端（内网 `10.111.119.151`）发出请求到彻底断开连接，一共只用了 **1.237 秒、13 个完整数据帧**：

| 帧号 | 相对时间 (s) | 方向 | 协议 | 关键标志与相对 Seq / Ack / Len | 这一帧在干嘛 |
| --- | --- | --- | --- | --- | --- |
| `#1` | `0.000000` | Client → `223.5.5.5:53` | DNS | `ID=0xbb42 Query A example.com` | 向公共 DNS 查域名 IP |
| `#2` | `0.182417` | `223.5.5.5:53` → Client | DNS | `Response A: 172.66.147.243, 104.20.23.154` | 返回两条 A 记录（TTL 287s） |
| `#3` | `0.484059` | Client:56567 → Server:80 | TCP | `[SYN] Seq=0 Win=65535 MSS=1460 WScale=8` | **三次握手第 1 步** |
| `#4` | `0.711339` | Server:80 → Client:56567 | TCP | `[SYN, ACK] Seq=0 Ack=1 Win=65535 MSS=1380 WScale=13` | **三次握手第 2 步** |
| `#5` | `0.711465` | Client → Server | TCP | `[ACK] Seq=1 Ack=1 Win=255 (Calc=65280)` | **三次握手第 3 步（连接就绪）** |
| `#6` | `0.711974` | Client → Server | HTTP | `[PSH, ACK] Seq=1 Ack=1 Len=201` | 发送 201 字节 `GET / HTTP/1.1` |
| `#7` | `0.948394` | Server → Client | TCP | `[ACK] Seq=1 Ack=202 Win=16 (Calc=131072)` | 服务端确认收到 201 字节（`1+201=202`） |
| `#8` | `0.955839` | Server → Client | HTTP | `[PSH, ACK] Seq=1 Ack=202 Len=923` | 返回 `HTTP/1.1 200 OK` + HTML 分块 |
| `#9` | `0.955839` | Server → Client | TCP | `[PSH, ACK] Seq=924 Ack=202 Len=5` | `chunked` 结束标记 `0\r\n\r\n`（`1+923=924`） |
| `#10` | `0.955839` | Server → Client | TCP | `[FIN, ACK] Seq=929 Ack=202` | **四次挥手第 1 步**（`924+5=929`，因 `Connection: close` 由服务端先关） |
| `#11` | `0.955914` | Client → Server | TCP | `[ACK] Seq=202 Ack=930` | **四次挥手第 2 步**（`FIN` 占 1 个虚拟序号，故 `Ack=930`） |
| `#12` | `0.956478` | Client → Server | TCP | `[FIN, ACK] Seq=202 Ack=930` | **四次挥手第 3 步**（客户端发关闭请求） |
| `#13` | `1.236689` | Server → Client | TCP | `[ACK] Seq=930 Ack=203` | **四次挥手第 4 步**（确认客户端 `FIN`，连接彻底释放） |

---

## 二、四个最容易在抓包里看懵的实战细节

### 2.1 为什么握手后的 `Window` 突然从 `65535` 跌成 `255` 和 `16`？

初看 Wireshark 时很容易被 `#5`（`Win=255`）和 `#7`（`Win=16`）吓一跳，以为**接收通告窗口（rwnd）**崩了——其实是因为 **TCP 窗口缩放选项（Window Scale）**！

TCP 首部里的 `Window` 字段只有 16 位（最大 65535 字节），现代高速网络完全不够用，于是双方在握手时各自报一个移位因子：

- 客户端在 `#3 [SYN]` 里声明了 **`WScale = 8`**（左移 8 位，即 `× 256`），所以 `#5` 里报的 `Win = 255` 实际可用接收窗口是 `255 << 8 = 65280` 字节
- 服务端在 `#4 [SYN, ACK]` 里声明了 **`WScale = 13`**（`× 8192`），所以 `#7` 里报的 `Win = 16` 实际窗口高达 **`16 << 13 = 131072` 字节（128 KB）**！
- 注意：`SYN` 报文自己的 `Window` 字段**不应用缩放**，且如果不从三次握手开始抓包，Wireshark 没见到 `WScale` 选项就会把缩放后的真实窗口算错

### 2.2 `SYN`、`FIN` 和数据长度怎么推动 `Seq` / `Ack`？

抓包做流量分析或写协议还原脚本时，死记这一条公式就能秒判有没有丢包或乱序：

```
下一帧期望 Ack = 对方本帧 Seq + Payload 字节数 + (SYN 占 1) + (FIN 占 1)
```

拿这份真实抓包逐帧核对，分毫不差：

- `#3 [SYN]` 无数据但占 1 序号 → `#4` 回 `Ack = 0 + 1 = 1`
- `#6` 传了 `201` 字节 HTTP 请求 → `#7` 回 `Ack = 1 + 201 = 202`
- `#8` 传了 `923` 字节、`#9` 传了 `5` 字节（`0\r\n\r\n`） → `#10` 起点正好 `1 + 923 + 5 = 929`，携带 `[FIN]` 再占 1 序号 → `#11` 回 `Ack = 930`

### 2.3 为什么 `#8` 之后又单独冒出 5 字节的 `#9`（`0\r\n\r\n`）？

看 `#8` 响应头里的 **`Transfer-Encoding: chunked`** 就秒懂了：响应体采用分块传输编码，不用事先算 `Content-Length`，每块前面先写十六进制块长（这里首块是 `241\r\n`），最后以一块长度为 0 的终止块 **`0\r\n\r\n`**（刚好 5 字节）告诉客户端响应结束

### 2.4 从 IPv4 20 字节首部顺手看破操作系统指纹

把 `#8` 的 IPv4 首部拆开：

```
Version = 4 | IHL = 20B | TOS = 0x48 | TotalLen = 963B | ID = 0x8ca5 (36005)
Flags = DF (禁止分片) | FragOffset = 0 | TTL = 48 | Protocol = 6 (TCP) | Checksum = 0xb893
```

光看两个字段就能做快速指纹推理：

- **TTL 指纹**：本地发出的包 `#3` 里 `TTL = 128`（典型 Windows 默认初始 TTL）；服务端回包 `#4/#8` 里 `TTL = 48`（大概率初始 `64` 的 Linux/Cloudflare 边缘节点经过约 16 跳路由到达本地）
- **本地发出包 Checksum 为 `0x0000`**：在抓包 `#1/#3/#5` 里你会看到本机发出帧的 IP 校验和全是 `0x0000`，这不是包坏了，而是现代网卡开启了 **Checksum Offloading（校验和硬件卸载）**——驱动先填 0 交由抓包驱动旁路捕获，真正发上网线前网卡芯片才自动把真实校验和算进去

---

## 三、用 Scapy 写一个可复现协议分析脚本

在 CTF 流量取证或日常排查大体积 `.pcap` 时，除了在 Wireshark 里用显示过滤器（如 `dns || (tcp.port == 80)`、`http.request.method == "POST"`、`tcp.stream eq 0`），直接用 Python 的 `scapy` 批量抽相对 `Seq/Ack`、缩放窗口和应用层明文往往更省事：

```python
from pathlib import Path
from scapy.all import rdpcap, IP, TCP, UDP, DNS, Raw

pkts = rdpcap("lab4_real_capture.pcap")
t0 = float(pkts[0].time)
isn_c = isn_s = None
ws_c = ws_s = 0
client_ip = None

for i, p in enumerate(pkts, 1):
    rt = float(p.time) - t0
    if DNS in p:
        d = p[DNS]
        tag = "Query" if d.qr == 0 else f"Resp({d.ancount})"
        print(f"#{i:02d} {rt:8.5f}s DNS  {tag} {d.qd.qname.decode(errors='ignore')}")
    elif TCP in p:
        t = p[TCP]
        pay = bytes(p[Raw].load) if Raw in p else b""
        flg = str(t.flags)
        if isn_c is None and flg == "S":
            isn_c, client_ip = t.seq, p[IP].src
            ws_c = next((v for k, v in t.options if k == "WScale"), 0)
        if isn_s is None and "S" in flg and "A" in flg:
            isn_s = t.seq
            ws_s = next((v for k, v in t.options if k == "WScale"), 0)
        is_c2s = (p[IP].src == client_ip)
        rseq = (t.seq - (isn_c if is_c2s else isn_s)) if (isn_c is not None and isn_s is not None) else 0
        rack = 0 if flg == "S" else (t.ack - (isn_s if is_c2s else isn_c) if (isn_c is not None and isn_s is not None) else t.ack)
        shift = 0 if "S" in flg else (ws_c if is_c2s else ws_s)
        print(f"#{i:02d} {rt:8.5f}s TCP  [{flg:2s}] Seq={rseq:<4d} Ack={rack:<4d} Win={t.window << shift:<6d} Len={len(pay)}")
```

---

## 四、常用本地网络排障命令小抄

抓包之前通常先用系统自带命令确认本机网卡、路由和端口状态：

- `ipconfig /all`（Linux `ip addr`）：查网卡 IP、子网掩码、默认网关和 DNS
- `arp -a`：查同网段 IP ↔ MAC 二层映射表
- `route print`（Linux `ip route`）：查本机路由表与跃点数，双网卡分流时必看
- `netstat -ano`（Linux `ss -tunlp`）：查谁监听了哪个端口及对应进程 PID
- `tracert`（Linux `traceroute`）：看数据包一路经过了哪几跳路由器

亲手把这 13 帧顺着时间线从 DNS 追到最后一个 `ACK` 之后，以后不管是做 CTF 的流量隐写/盲注还原，还是排查自己本机代理和路由抽风，看 Wireshark 面板终于不再像看天书了

[← PREV · 同目录上一篇

Web 安全（下）：SQL 注入与靶场复盘](/posts/web-security-sqli-and-xway-wp)[NEXT →

玩酒馆摸到的 AI 安全与协议逆向](/posts/llm-security-from-sillytavern)

## >_RELATED NOTES

[Web 与杂项01-25

日志指纹与 SSRF 流量分析实战

#Web#Misc](/posts/week8-forensics-logs-and-ssrf-pcap "寒假每日杂项与流量分析记：Apache 浏览器指纹、Brainfuck、图片修复和 SSRF 时间盲注")[招新与命题官解09-21

ZYPC-SEC 2026 一面官解

#Web#Misc](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")[招新与命题官解09-18

ZYPC×ADCTF 新生赛 Misc & 音频

#Misc#Python](/posts/wp-2026-freshman-misc-audio "ZYPC × ADCTF 2026 新生赛 Misc 与音频隐写官解与格式讲解")

## >_COMMENTS
