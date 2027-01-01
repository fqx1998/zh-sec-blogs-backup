---
title: SM4 国密分组算法整理与逆向定位
author: tookiii
blog_name: 千里山中
blog_url: https://tookiii.me/
source_url: https://tookiii.me/posts/sm4
published_at: '2026-05-13'
archived_at: '2027-01-02'
category: 12-cryptography
tags: []
summary: 按“先认 FK/CK/S 盒常量，再追 key/iv/模式”的路线拆解国密 SM4 的 32 轮结构与实战复现
license: 版权归原作者所有
content_hash: sha256:bdd9d8dc283ceea0b418a41cef0f1c81dc2db8419f61cb0f29bda15600a68b68
---

> **原文标题**：SM4 国密分组算法整理与逆向定位
> **作者 / 博客**：tookiii（[千里山中](https://tookiii.me/)）
> **原文链接**：<https://tookiii.me/posts/sm4>
> **发布日期**：2026-05-13 ｜ **归档日期**：2027-01-02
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

>_📑 本篇目录 (24)▸

- [实战识别](#实战识别)
- [1. 参数速查](#1-参数速查)
- [2. 算法详解](#2-算法详解)
- [2.1 轮函数](#21-轮函数)
- [2.2 加密线性变换 L](#22-加密线性变换-l)
- [2.3 密钥扩展](#23-密钥扩展)
- [2.4 解密](#24-解密)
- [3. 工作模式与 padding](#3-工作模式与-padding)
- [4. 代码实现：Python 调用](#4-代码实现python-调用)
- [4.1 gmssl 调用 SM4](#41-gmssl-调用-sm4)
- [4.2 PyCryptodome 提醒](#42-pycryptodome-提醒)
- [5. 代码实现：C 语言 OpenSSL EVP 调用](#5-代码实现c-语言-openssl-evp-调用)
- [6. 例题里一般怎么用它](#6-例题里一般怎么用它)
- [6.1 国密组合](#61-国密组合)
- [6.2 key/iv 编码混淆](#62-keyiv-编码混淆)
- [6.3 CBC bit flipping 和 padding oracle](#63-cbc-bit-flipping-和-padding-oracle)
- [6.4 逆向识别](#64-逆向识别)
- [7. 更完整的 SM4 细节](#7-更完整的-sm4-细节)
- [7.1 常量表识别](#71-常量表识别)
- [7.2 字节序](#72-字节序)
- [7.3 ECB/CBC 的 padding 差异](#73-ecbcbc-的-padding-差异)
- [8. 国密题排查清单](#8-国密题排查清单)
- [8.1 Python/Java/JS 编码坑](#81-pythonjavajs-编码坑)
- [9. 代码实现：本篇离线脚本](#9-代码实现本篇离线脚本)
[← POSTS](/posts)/[🚩CTF 安全笔记](/posts?cat=ctf)/[🔐密码学](/posts?cat=ctf%2Fcrypto)

![SM4 国密分组算法整理与逆向定位](./images/01.webp)

CTF 安全笔记 / 密码学·2026-05-13·约 20 分钟阅读

按“先认 FK/CK/S 盒常量，再追 key/iv/模式”的路线拆解国密 SM4 的 32 轮结构与实战复现

[#Crypto](/posts?tag=Crypto)[#Reverse](/posts?tag=Reverse)

SM4 是国密体系里的对称分组算法，分组长度和密钥长度都是 128 bit，CTF 里它经常和 SM2、SM3 一起出现，场景也比较杂，可能是流量包，也可能是 Java/Python 业务代码、安卓逆向、接口加密，看到 `SM2/SM3/SM4` 这几个字样时，可以先把国密这条线拉出来

key 那边会扩展出 32 个轮密钥；数据那边把 16 字节明文拆成 `X0..X3`，做 32 轮迭代，最后按 `X35 X34 X33 X32` 反序输出，解密不用另写一套结构，只要把轮密钥倒过来用

## 实战识别

SM4 在逆向里比 AES 还好认一点，因为国密实现经常把常量表老老实实放在二进制里，先搜 `A3 B1 BA C6`，这是 FK 的开头；再搜 S 盒开头 `D6 90 E9 FE CC E1 3D B7`，如果这两组都能找到，旁边又有 32 轮循环，基本就可以确认是 SM4

如果是 Java、Android 或前端相关题，也可以先看字符串`SM4/ECB/PKCS5Padding`、`SM4/CBC/PKCS7Padding`、`CryptSM4`、`sm4.encrypt` 这类名字一出来，算法就不用猜了，新手真正要花时间的是 key/iv 编码：它可能是 16 字节 ASCII，也可能是一串 hex 解码后的 16 字节，还可能先 base64 再 hex，看见 `Hex.decode()`、`bytes.fromhex()`、`Base64.decode()`，先把数据流捋清楚

我觉得 SM4 题最适合按“先认常量，再追参数”的路线做，FK、CK、S 盒能说明这是 SM4，但 flag 能不能出来，还是看你有没有把 key、iv、模式和 padding 还原对

## 1. 参数速查

| 项目 | 内容 |
| --- | --- |
| 类型 | 对称分组密码 |
| 分组长度 | 128 bit（16 字节） |
| 密钥长度 | 128 bit（16 字节） |
| 轮数 | 32 轮 |
| 结构 | 非平衡 Feistel-like 结构 |
| 基本操作 | XOR、循环左移、S 盒、线性变换 |
| 常见模式 | ECB、CBC、CTR、GCM 类似封装，实际看库支持 |
| CTF 特征 | `FK`、`CK` 常量表，32 轮，`0xd6 0x90 0xe9 0xfe` 开头的 S 盒 |

SM4 的核心：

```
128 bit 明文 -> X0 X1 X2 X3，每个 32 bit
32 轮迭代:
    X(i+4) = X(i) XOR T(X(i+1) XOR X(i+2) XOR X(i+3) XOR rk(i))
输出:
    X35 X34 X33 X32
```

注意最后输出是反序

## 2. 算法详解

### 2.1 轮函数

一轮更新：

```
X(i+4) = X(i) XOR T(X(i+1) XOR X(i+2) XOR X(i+3) XOR rk(i))
```

这里的 `T` 不是一个单独查表，而是“过 S 盒 + 线性扩散”的合成变换：

```
T(A) = L(tau(A))
```

`tau` 负责非线性，把 32 bit 拆成 4 个字节后逐个过 S 盒；`L` 负责扩散，用几次循环左移再 XOR 回来，看代码时如果先过 S 盒、再出现 `<<< 2/10/18/24`，基本就是 SM4 的加密轮函数

### 2.2 加密线性变换 L

```
L(B) = B XOR (B <<< 2) XOR (B <<< 10) XOR (B <<< 18) XOR (B <<< 24)
```

这里 `<<<` 表示 32 bit 循环左移

### 2.3 密钥扩展

SM4 主密钥为 128 bit，拆成：

```
MK0 MK1 MK2 MK3
```

先与系统参数 `FK` 异或：

```
K0 = MK0 XOR FK0
K1 = MK1 XOR FK1
K2 = MK2 XOR FK2
K3 = MK3 XOR FK3
```

再生成 32 个轮密钥：

```
rk(i) = K(i+4) = K(i) XOR T'(K(i+1) XOR K(i+2) XOR K(i+3) XOR CK(i))
```

密钥扩展使用的 `T'` 和加密的 `T` 类似，但线性变换不同：

```
L'(B) = B XOR (B <<< 13) XOR (B <<< 23)
```

### 2.4 解密

SM4 解密不用写另一套算法，只需要把轮密钥倒序使用：

```
加密: rk0, rk1, ..., rk31
解密: rk31, rk30, ..., rk0
```

这点和 DES 的 Feistel 解密思路类似

## 3. 工作模式与 padding

SM4 核心只处理 16 字节分组，ECB/CBC 下需要 padding，常见是 PKCS#7：

```
明文长度刚好 16 的倍数时，也要额外补一整块 0x10
```

模式这块和 AES 的直觉差不多，ECB 简单但会泄露重复块；CBC 需要 16 字节 IV，业务系统里很常见；CTR 不需要 padding，但 nonce/counter 不能复用；GCM 带认证能力，不过实际库支持没有 AES-GCM 那么普遍

国密题里还要注意编码：很多业务代码会把 key/iv 写成 hex 字符串，例如 `"313233..."` 到底是 ASCII 字符串，还是 hex 解码后的字节，必须看代码

## 4. 代码实现：Python 调用

### 4.1 gmssl 调用 SM4

安装：

```bash
pip install gmssl
```

ECB 示例：

```python
from gmssl.sm4 import CryptSM4, SM4_ENCRYPT, SM4_DECRYPT

key = b"0123456789abcdef"
pt = b"flag{sm4_demo}"

crypt = CryptSM4()
crypt.set_key(key, SM4_ENCRYPT)
ct = crypt.crypt_ecb(pt)  # gmssl 会按它的实现做填充

crypt.set_key(key, SM4_DECRYPT)
recovered = crypt.crypt_ecb(ct)
assert recovered == pt

print(ct.hex())
```

CBC 示例：

```python
from gmssl.sm4 import CryptSM4, SM4_ENCRYPT, SM4_DECRYPT

key = b"0123456789abcdef"
iv = b"1234567890abcdef"
pt = b"flag{sm4_cbc_demo}"

crypt = CryptSM4()
crypt.set_key(key, SM4_ENCRYPT)
ct = crypt.crypt_cbc(iv, pt)

crypt.set_key(key, SM4_DECRYPT)
recovered = crypt.crypt_cbc(iv, ct)
assert recovered == pt
```

gmssl 的封装比较适合快速解题，但不同版本对 padding 的细节要以本地实际为准，若题目给的是“裸 SM4 单块”，建议使用 OpenSSL 或自己实现 block 函数

### 4.2 PyCryptodome 提醒

PyCryptodome 主文档里常用的是 AES/DES/ARC4 等算法；SM4 支持情况要看本地版本，如果比赛环境没有 SM4，优先准备 `gmssl` 或 OpenSSL 命令行

## 5. 代码实现：C 语言 OpenSSL EVP 调用

OpenSSL 1.1.1 以后通常提供 SM4，例如 `EVP_sm4_cbc()`、`EVP_sm4_ecb()`、`EVP_sm4_ctr()`，下面是 CBC 示例

```c
#include <openssl/evp.h>
#include <stdio.h>
#include <string.h>

int sm4_cbc_encrypt(const unsigned char *key, const unsigned char *iv,
                    const unsigned char *pt, int pt_len,
                    unsigned char *ct, int *ct_len) {
    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    int len = 0, total = 0, ok = 0;
    if (!ctx) return 0;
    if (EVP_EncryptInit_ex(ctx, EVP_sm4_cbc(), NULL, key, iv) != 1) goto cleanup;
    if (EVP_EncryptUpdate(ctx, ct, &len, pt, pt_len) != 1) goto cleanup;
    total += len;
    if (EVP_EncryptFinal_ex(ctx, ct + total, &len) != 1) goto cleanup;
    total += len;
    *ct_len = total;
    ok = 1;
cleanup:
    EVP_CIPHER_CTX_free(ctx);
    return ok;
}

int sm4_cbc_decrypt(const unsigned char *key, const unsigned char *iv,
                    const unsigned char *ct, int ct_len,
                    unsigned char *pt, int *pt_len) {
    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    int len = 0, total = 0, ok = 0;
    if (!ctx) return 0;
    if (EVP_DecryptInit_ex(ctx, EVP_sm4_cbc(), NULL, key, iv) != 1) goto cleanup;
    if (EVP_DecryptUpdate(ctx, pt, &len, ct, ct_len) != 1) goto cleanup;
    total += len;
    if (EVP_DecryptFinal_ex(ctx, pt + total, &len) != 1) goto cleanup;
    total += len;
    *pt_len = total;
    ok = 1;
cleanup:
    EVP_CIPHER_CTX_free(ctx);
    return ok;
}

int main(void) {
    const unsigned char key[16] = "0123456789abcdef";
    const unsigned char iv[16] = "1234567890abcdef";
    const unsigned char msg[] = "flag{sm4_c_demo}";
    unsigned char ct[128], pt[128];
    int ct_len = 0, pt_len = 0;

    if (!sm4_cbc_encrypt(key, iv, msg, (int)strlen((const char *)msg), ct, &ct_len)) {
        puts("encrypt failed");
        return 1;
    }
    if (!sm4_cbc_decrypt(key, iv, ct, ct_len, pt, &pt_len)) {
        puts("decrypt failed");
        return 1;
    }
    pt[pt_len] = 0;

    printf("cipher hex: ");
    for (int i = 0; i < ct_len; i++) printf("%02x", ct[i]);
    printf("\nplain: %s\n", pt);
    return 0;
}
```

编译：

```bash
gcc sm4_evp_demo.c -o sm4_evp_demo -lcrypto
```

如果编译时报 `EVP_sm4_cbc` 未声明，说明 OpenSSL 头文件版本太旧，换新版本或改用 GmSSL / Tongsuo

## 6. 例题里一般怎么用它

### 6.1 国密组合

业务题里很常见的一套组合是：

```
SM2 加密会话密钥
SM3 做摘要
SM4-CBC 加密数据
```

如果手里只有 SM4 密文，第一步不是硬解，而是找 key 和 IV 从哪来；如果题里还给了 SM2 私钥、接口泄露或者日志，通常就是先恢复会话密钥，再拿 SM4 解业务数据

### 6.2 key/iv 编码混淆

key/iv 的编码是 SM4 题里最容易翻车的地方，下面这两种写法看起来都像“313233”，实际完全不是一回事：

```python
key = b"3132333435363738"          # 已经是完整的 16 字节 ASCII 密钥
key = bytes.fromhex("31323334...") # hex 解码后才是真 key
```

看到 Java 里的 `Hex.decode()`、Python 里的 `bytes.fromhex()`、JS 里的 `CryptoJS.enc.Hex.parse()` 要格外注意，很多题不是你 SM4 写错了，而是 key 字节一开始就拿错了

### 6.3 CBC bit flipping 和 padding oracle

SM4-CBC 的攻击面和 AES-CBC 是一套逻辑，算法换成国密不会自动防篡改，如果程序只加密、不校验密文有没有被改过，IV bit flipping、中间块 bit flipping、padding 报错泄露、固定 IV 泄露首块这些问题照样会出现，做题时不要被“SM4”这个名字吓住，CBC 还是那个 CBC

### 6.4 逆向识别

逆向识别 SM4，最舒服的办法是搜常量`FK = a3b1bac6 56aa3350 677d9197 b27022dc` 很醒目，`CK` 有 32 个 word，S 盒开头也常见 `d6 90 e9 fe cc e1 3d b7 ...`，如果再看到 32 轮和解密时 reverse round key，基本就不用猜了

## 7. 更完整的 SM4 细节

### 7.1 常量表识别

SM4 逆向里最容易识别的是三类常量

系统参数 FK：

```
A3B1BAC6 56AA3350 677D9197 B27022DC
```

固定参数 CK 一共 32 个 word，开头通常是：

```
00070E15 1C232A31 383F464D 545B6269
70777E85 8C939AA1 A8AFB6BD C4CBD2D9
```

S 盒开头常见：

```
D6 90 E9 FE CC E1 3D B7 16 B6 14 C2 28 FB 2C 05
```

只要二进制里搜到这些常量，基本可以确认 SM4

### 7.2 字节序

SM4 标准描述通常按大端把 16 字节分成 4 个 32 bit word：

```
X0 = bytes[0..3]
X1 = bytes[4..7]
X2 = bytes[8..11]
X3 = bytes[12..15]
```

也就是：

```python
int.from_bytes(block[0:4], "big")
```

但很多 C 实现为了效率会用宏读写，如果宏写错或平台相关，可能出现大小端差异，逆向时要跟着实现走，不要只跟标准文字走

### 7.3 ECB/CBC 的 padding 差异

Python `gmssl` 的 `CryptSM4().crypt_ecb()`、`crypt_cbc()` 通常会处理 PKCS#7 风格 padding，但如果题目用的是 OpenSSL、Java BouncyCastle、前端 sm-crypto，不同库的参数可能写成：

```
SM4/ECB/PKCS5Padding
SM4/CBC/PKCS7Padding
SM4/CBC/NoPadding
```

其中 `PKCS5Padding` 在 16 字节分组算法里很多库实际按 PKCS#7 处理，遇到 NoPadding 时，明文长度必须已经是 16 的倍数

## 8. 国密题排查清单

1. 先看 key/iv 是 ASCII、hex 还是 base64
2. 确认模式：ECB/CBC/CTR/GCM
3. 确认 padding：PKCS#7、NoPadding、零填充
4. 若是 CBC，确认 IV 是否固定、是否和密文拼在一起
5. 若是 Web/Java 题，查 `SM4Utils`、`Cipher.getInstance()`、`Hex.decode()`、`Base64.decode()`
6. 若是逆向题，搜 FK/CK/Sbox 常量
7. 如果能解出部分明文但末尾错，先调 padding；如果全部乱码，再查 key 编码和大小端

安卓或 Java 题里可以优先从调用链下手，比如 `Cipher.getInstance("SM4/CBC/PKCS5Padding")`、`setKey`、`crypt_cbc` 这些位置，往上追参数通常比硬啃 32 轮 SM4 轻松，native so 里如果是自实现，就搜 FK/S 盒常量；如果是调用 GmSSL、OpenSSL、Tongsuo 之类库，就先看导入和字符串，逆向的目标不是证明自己能手推 SM4，而是把它实际用的 key、iv、mode 和 padding 还原出来

### 8.1 Python/Java/JS 编码坑

同一个字符串可能代表三种不同 key：

```
"0123456789abcdef"                       # 16 字节 ASCII key
"30313233343536373839616263646566"       # 32 字符 hex 文本
bytes.fromhex("303132...")               # 解码后又变回 ASCII key
```

前端 CryptoJS/sm-crypto 常见：

```python
key = "0123456789abcdeffedcba9876543210"
```

这可能是 16 字节 hex key，也可能被当作 32 字节文本，取决于库 API，做题时必须看调用方式

## 9. 代码实现：本篇离线脚本

下面保存为 `sm4_tool.py`，依赖 `gmssl`，支持 ECB/CBC，默认使用 gmssl 高层接口自带的 PKCS#7 padding（若题目用 NoPadding，改调单块接口即可，这里保留高层接口、稳定优先）

```python
#!/usr/bin/env python3
import argparse
from gmssl.sm4 import CryptSM4, SM4_DECRYPT, SM4_ENCRYPT

def parse_key(s: str, raw: bool) -> bytes:
    return s.encode() if raw else bytes.fromhex(s)

def main() -> None:
    ap = argparse.ArgumentParser(description="SM4 ECB/CBC gmssl tool")
    ap.add_argument("data", help="hex data")
    ap.add_argument("-k", "--key", required=True, help="hex key by default")
    ap.add_argument("--key-raw", action="store_true", help="treat key as raw string")
    ap.add_argument("--iv", help="hex IV for CBC")
    ap.add_argument("--iv-raw", action="store_true")
    ap.add_argument("-m", "--mode", choices=["ecb", "cbc"], default="cbc")
    ap.add_argument("-d", "--decrypt", action="store_true")
    args = ap.parse_args()

    key = parse_key(args.key, args.key_raw)
    if len(key) != 16:
        raise ValueError("SM4 key must be 16 bytes")

    data = bytes.fromhex(args.data)
    crypt = CryptSM4()
    crypt.set_key(key, SM4_DECRYPT if args.decrypt else SM4_ENCRYPT)

    if args.mode == "ecb":
        out = crypt.crypt_ecb(data)
    else:
        if args.iv is None:
            raise ValueError("CBC needs --iv")
        iv = parse_key(args.iv, args.iv_raw)
        if len(iv) != 16:
            raise ValueError("SM4 IV must be 16 bytes")
        out = crypt.crypt_cbc(iv, data)
    print(out.hex())

if __name__ == "__main__":
    main()
```

示例：

```bash
python sm4_tool.py 666c61677b736d347d -k 30313233343536373839616263646566 --iv 31323334353637383930616263646566
python sm4_tool.py <cipher_hex> -k 30313233343536373839616263646566 --iv 31323334353637383930616263646566 -d
python sm4_tool.py <cipher_hex> -k 0123456789abcdef --key-raw --iv 1234567890abcdef --iv-raw -d
```

[← PREV · 同目录上一篇

RC4 / ARC4 算法原理与逆向拆解](/posts/rc4)[同目录下一篇 · NEXT →

TEA 家族：TEA / XTEA / XXTEA 原理与逆向识别](/posts/tea-family)

## >_RELATED NOTES

[密码学05-13

AES 与 DES：分组密码原理与逆向识别

#Crypto#Reverse](/posts/aes-des "AES 与 DES：分组密码原理与逆向识别")[密码学04-11

密码算法逆向识别总纲

#Crypto#Reverse](/posts/crypto-algorithm-recognition-guide "逆向里的密码算法识别总纲：先认轮廓，再抓魔改")[比赛与刷题 WP12-30

长城杯 2026 RE 题解

#Reverse#Crypto](/posts/wp-2026-12-ccb-ciscn-prelim-reverse "2026 长城杯初赛 Reverse 题解：七道逆向与一扇差点推开的迷宫门")

## >_COMMENTS
