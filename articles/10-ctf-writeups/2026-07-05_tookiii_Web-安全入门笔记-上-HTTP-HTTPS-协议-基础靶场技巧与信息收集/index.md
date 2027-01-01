---
title: Web 安全入门笔记（上）：HTTP/HTTPS 协议、基础靶场技巧与信息收集
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/web-security-protocols-and-recon
published_at: '2026-07-05'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: 从逆向视角跨界系统补一轮 Web 安全基本功：整理 HTTP 状态码与请求/响应头、HTTPS 握手加密与常见风险、本地靶场与目录扫描踩坑、CTF 基础改包与认证测试思路，以及标准信息收集与 CDN 识别方法
license: 版权归原作者所有
content_hash: sha256:ce08fff5fc6b2f7f12e0d6d6ba305dfce5c8f938366b81d2213bbadc413aabc0
---

> **原文标题**：Web 安全入门笔记（上）：HTTP/HTTPS 协议、基础靶场技巧与信息收集
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/web-security-protocols-and-recon>
> **发布日期**：2026-07-05 ｜ **归档日期**：2027-01-01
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

- [一、Web 基础协议：先把 HTTP / HTTPS 的形状立起来](#一web-基础协议先把-http--https-的形状立起来)
- [1.1 HTTP 状态码速查](#11-http-状态码速查)
- [1.2 请求头与响应头里常藏的线索](#12-请求头与响应头里常藏的线索)
- [1.3 HTTPS 分层、握手加密与常见风险](#13-https-分层握手加密与常见风险)
- [二、本地靶场与工具踩坑小记](#二本地靶场与工具踩坑小记)
- [三、CTF Web 入门高频题型与认证测试思路](#三ctf-web-入门高频题型与认证测试思路)
- [四、规范渗透测试流程与信息收集骨架](#四规范渗透测试流程与信息收集骨架)
- [4.1 被动收集 vs 主动测绘](#41-被动收集-vs-主动测绘)
- [4.2 CDN 识别与源站排查思路](#42-cdn-识别与源站排查思路)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🌐Web 与杂项](/posts?cat=ctf%2Fweb-misc)

CTF 安全笔记 / Web 与杂项·2026-07-05·约 8 分钟阅读

从逆向视角跨界系统补一轮 Web 安全基本功：整理 HTTP 状态码与请求/响应头、HTTPS 握手加密与常见风险、本地靶场与目录扫描踩坑、CTF 基础改包与认证测试思路，以及标准信息收集与 CDN 识别方法

[#Web](/posts?tag=Web)

虽然在实验室一直主攻逆向，但暑假决定把 Web 安全的基本功也顺着体系系统补一轮——平时像 Burp Suite、虚拟机、Docker 这些工具早就装好了，这里就不水环境安装流水账，直接把**协议底座、CTF 基础改包思路、测试流程和信息收集**的骨架一口气理透

---

## 一、Web 基础协议：先把 HTTP / HTTPS 的形状立起来

### 1.1 HTTP 状态码速查

每条 HTTP 响应首行都带着三位状态码，先记大类再记最常撞见的几个：

- **`1xx`**：信息提示（如 `100 Continue`）
- **`2xx`**：请求成功（`200 OK`、`201 Created`）
- **`3xx`**：重定向（`301` 永久跳转、`302` 临时跳转看 `Location` 头、`304 Not Modified` 走本地缓存）
- **`4xx`**：客户端错误（`400` 语法非法、`401` 缺认证看 `WWW-Authenticate`、`403` 禁止访问、`404` 资源不存在、`405` 请求方法不被允许）
- **`5xx`**：服务端内部异常（`500`、`502`、`503`）

### 1.2 请求头与响应头里常藏的线索

抓包看 HTTP 报文，最该先盯紧的几个核心请求头：

- `Host`：目标主机与端口（多虚拟主机部署时，同一 IP 换不同 `Host` 可能进完全不同的站点）
- `Cookie` / `Authorization`：会话身份与认证凭证（Cookie 越权和 HTTP Basic 认证常在这里出题）
- `User-Agent` / `Referer` / `X-Forwarded-For`：客户端身份、来源页与代理链 IP——**记住一点：所有来自客户端的 HTTP 头都是完全可控、不可信任的**
- `Accept-*`：客户端能接收的格式、字符集与压缩方式

响应头同样能直接暴露技术栈指纹，比如：

```http
HTTP/1.1 200 OK
Server: Apache/2.2.21 (Win32) PHP/5.3.10
X-Powered-By: PHP/5.3.10
Content-Type: text/html
```

光看这两行，中间件版本和 PHP 大版本就已经自报家门了

### 1.3 HTTPS 分层、握手加密与常见风险

从协议栈看，HTTPS 就是在应用层（HTTP）和传输层（TCP）之间插了一层 **SSL / TLS 安全层**

它最核心的设计思想其实特别干脆：**握手阶段用非对称加密安全交换密钥，真正传业务数据时切回对称加密保证效率**（所以完全可信的纯内网环境里为了省握手与加解密开销，依然经常直接跑 HTTP）

标准 TLS 握手流程一张图看清：

```
[客户端]                                             [服务端]
   │  1. ClientHello + 随机数 R1 ───────────────────────► │
   │  2. ServerHello + 随机数 R2 + CA 数字证书(含公钥) ◄── │
   │  ──( 校验 CA 证书合法性，生成预主密钥 Pre-master )──     │
   │  3. 用服务端公钥加密 Pre-master 发送 ───────────────► │
   │                                ──( 私钥解密 Pre-master )──
   │       ◄══ 双方各自用 R1 + R2 + Pre-master 派生会话密钥 K ══►
   │  4. 后续全部业务流量用对称会话密钥 K 加密传输 ◄═════════► │
```

正因为私钥只掌握在服务端手里，即使中间人截获第 3 步密文，没有私钥也解不出 Pre-master，自然算不出最终会话密钥 `K`

但上了 HTTPS 也不等于绝对无敌，常见风险包括：底层库实现漏洞（如历史上著名的 OpenSSL Heartbleed 心脏出血越界读内存）、用户强行忽略证书告警导致的中间人代理（MITM），以及同形异义字钓鱼域名等

---

## 二、本地靶场与工具踩坑小记

- **`phpStudy`**：图形化本地 PHP / Apache / Nginx 集成环境，把靶场源码扔进 `www/` 目录起服务就能练手（跟之前看项目规范一样，Web 根目录约定放 `www`）
- **目录扫描工具（`dirsearch` / 御剑）**：我本机装的是 Python 3.13 配 `dirsearch` 5.0，虽然能正常跑起来，但不知道为什么对本地靶场老扫不出结果，排查半天嫌耽误进度，干脆先切回老工具御剑顶上——做题别死磕单一工具，手里备两套最省心

---

## 三、CTF Web 入门高频题型与认证测试思路

刷完一轮基础靶场后发现，入门 Web 题的核心套路其实非常集中：

1. **信息泄露与敏感路径**
   - `F12` 看前端源码注释、JS 接口地址
   - 扫 `robots.txt`、备份文件（`.bak` / `.swp` / `.git` / `.DS_Store`）或站内公告里的默认账号线索
2. **请求头伪造与越权逻辑**
   - 服务端拿 `X-Forwarded-For: 127.0.0.1` 做本地 IP 白名单校验时，直接改头绕过
   - 校验特定浏览器或来源时改 `User-Agent` / `Referer`
   - 遇到 `Cookie` 里明文放 `role=guest` 或 `is_admin=0` 的弱鉴权，在 Burp 里直接改包重放
   - 遇到自定义 HTTP 方法限制（如要求把 `GET` 改成题目指定方法名），在 Repeater 首行直接改方法字样
3. **登录认证风控机制拆解**
   - 做靶场登录测试时，核心不是“跑得多快”，而是**先判断服务端的限制到底绑在什么维度上**：
     - **用户名枚举**：对比“用户不存在”与“密码错误”的响应体长度或报错差异，先确认账号是否存在
     - **基于请求头的 IP 限流**：如果后端错误信任 `X-Forwarded-For` 做频率统计，就存在伪造头绕过限流的风险（防御上必须取真实 TCP 连接的对端地址）
     - **一次性动态 Token（CSRF Token）**：每次响应都会刷新下一次提交必须携带的随机 Token，测试时必须串行（单线程）从上一次响应中提取新 Token 填进下一次请求

---

## 四、规范渗透测试流程与信息收集骨架

把零散靶场连成完整视角，标准的授权安全测试大致分五个阶段：**前期授权与边界确认（RoE） → 信息收集与资产测绘 → 漏洞探测与人工验证 → 授权范围内的利用与影响评估 → 痕迹清理与修复报告**（永远先划清授权边界，测试结束后把上传的验证文件和改动配置清干净）

而实战里真正决定上限的往往是第二步——**信息收集**，按“先被动、后主动”分层推进：

### 4.1 被动收集 vs 主动测绘

- **被动收集（不直接触碰目标服务器，动静最小）**：搜索引擎语法（`site:`、`filetype:`、`inurl:`、`intitle:`）、空间测绘引擎（FOFA / Shodan / Censys）、证书透明度（CT）日志反查隐藏子域、历史 DNS 记录与公开开源情报（OSINT）
- **主动测绘（与目标直接交互，获取实时指纹）**：子域名枚举、全端口扫描（防敏感服务藏在非常规高端口）、服务 Banner 与组件微版本识别

几个在安全评估里必须重点核查的高危服务端口：

| 常见端口 | 默认服务 | 典型关注点 |
| --- | --- | --- |
| `445` | SMB | 历史系统级高危漏洞（如 MS17-010）与弱认证共享 |
| `1433` / `3306` | MSSQL / MySQL | 弱口令、公网暴露、危险扩展存储过程 |
| `6379` | Redis | 未授权访问与配置不当导致的任意文件写风险 |
| `3389` | RDP | 已知协议漏洞与口令暴露风险 |

### 4.2 CDN 识别与源站排查思路

做授权测试前一定要先确认目标有没有套 **CDN（内容分发网络）**——CDN 边缘节点本质是反向代理缓存替身，盲扫边缘节点不仅毫无意义，还容易波及公共基础设施

1. **多地区 Ping 交叉判断**：用多地测速节点同时解析同一域名，如果各地返回的 IP 各不相同，基本确定接入了 CDN（偶尔部分站点仅国内走了 CDN，海外节点会直接返回源站）
2. **常见合法溯源视角**：
   - **边缘子域名**：很多业务只给主站 `www` 配了 CDN，但 `dev` / `test` / `oa` / `mail` 等子域名仍直连源站同网段
   - **历史 DNS 记录**：查询域名早期上线、尚未接入 CDN 前的历史 `A` 记录归档
   - **证书与站点特征关联**：通过 SSL 证书指纹或全网测绘比对源站配置泄露

把协议、工具和信息收集的底盘搭好之后，下一篇就正式切入 Web 安全里最经典也最硬核的漏洞主菜——**SQL 注入全流程与靶场实战 WP**

[← PREV · 同目录上一篇

日志指纹与 SSRF 流量分析实战](/posts/week8-forensics-logs-and-ssrf-pcap)[同目录下一篇 · NEXT →

Web 安全（下）：SQL 注入与靶场复盘](/posts/web-security-sqli-and-xway-wp)

## >_RELATED NOTES

[Web 与杂项12-08

Wireshark 与 TCP/HTTP 抓包拆解

#Web](/posts/wireshark-tcp-http-packet-analysis "Wireshark 抓包实战拆解：从 DNS 解析到 TCP 握手、HTTP 响应与四次挥手")[招新与命题官解09-21

ZYPC-SEC 2026 一面官解

#Web](/posts/wp-2026-09-lab-first-interview "ZYPC-SEC 2026 招新「一面」完整官解与知识点讲解")[逆向实践04-27

NW.js 整合包卡密验证分析

#Web](/posts/nwjs-key-vault-verification-analysis "一次真实的逆向排查：Princess Synergy 整合包卡密验证层的启动链溯源")

## >_COMMENTS
