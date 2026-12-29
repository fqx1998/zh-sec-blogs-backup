---
title: MinecraftCTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/MinecraftCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: MCCTF 2025 解题记录包括签到、摩斯电码与LSB音频隐写、取证分析（IP、端口、NTFS文件时间线、勒索病毒LockBit 3.0识别与C2域名 .onion）、以及简单SQL注入登录。
license: 版权归原作者所有
content_hash: sha256:eadccc007eb090e90dfa3b30904fccb66659989f6ae696fad5033114c31431e1
---

> **原文标题**：MinecraftCTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/MinecraftCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Misc

## ezmisc-签到

关注得到前半部分 `MCCTF{Wellcome_To_1th_MCCTF`

提示 `王梓芷唱过`，搜索 王梓芷 排名第一的结果是：[一路生花 - 王梓芷 - 单曲 - 网易云音乐](https://music.163.com/#/song?id=2105354877)

flag

```
🚩MCCTF{Wellcome_To_1th_MCCTF_一路生花}
```

## Minecraft 音乐中的秘密

![MinecraftCTF2025-1](./images/01.webp)

注意到后半段与众不同，一听发现是摩斯电码，截取出来用在线工具解密[Morse Code Adaptive Audio Decoder | Morse Code World](https://morsecode.world/international/decoder/audio-decoder-adaptive.html)

![MinecraftCTF2025-2](./images/02.webp)

得到前半段 `MCCTF{BING`

第二段音频是 LSB 隐写，让 AI 搓个脚本提取出来

python

```python
1import wave
2
3def extract_lsb(wav_path, output_path, max_bits=None):
4    with wave.open(wav_path, 'rb') as audio:
5        params = audio.getparams()
6        frames = audio.readframes(-1)
7        n_channels = params.nchannels
8        sampwidth = params.sampwidth  # 通常是 2 (16-bit)
9        n_frames = params.nframes
10
11    print(f"[+] 音频参数: {n_channels} 声道, {sampwidth*8}-bit, {n_frames} 个采样")
12
13    if sampwidth != 2:
14        raise Exception("此脚本仅支持 16-bit PCM 音频")
15
16    # 将字节流转换为有符号的 16 位整数（每个采样点）
17    import struct
18    samples = struct.unpack('<' + 'h' * (len(frames) // 2), frames)
19
20    # 提取每个采样点的 LSB（只取最低位）
21    bits = []
22    for s in samples:
23        bits.append(s & 1)  # 只取最低位
24
25    # 如果未指定最大比特数，则使用全部
26    if max_bits is None:
27        max_bits = len(bits)
28
29    # 将比特流组合成字节
30    extracted = bytearray()
31    for i in range(0, min(max_bits, len(bits)), 8):
32        byte = 0
33        for j in range(8):
34            if i + j < len(bits):
35                byte = (byte << 1) | bits[i + j]
36            else:
37                byte = (byte << 1)  # 补 0
38        extracted.append(byte)
39
40    # 写入输出文件
41    with open(output_path, 'wb') as f:
42        f.write(extracted)
43
44    print(f"[+] 提取完成，共提取 {len(bits)} 个比特，保存到: {output_path}")
45
46if __name__ == "__main__":
47    wav_file = "Minecraft2.wav"
48    output_file = "Minecraft2.bin"
49    extract_lsb(wav_file, output_file)
```

提取出来的文件用 010 打开

![MinecraftCTF2025-3](./images/03.webp)

得到前半段 `APPLE}` （注意这里出题人多打了 1 个 E，要手动改过来）

flag

```
🚩MCCTF{BINGAPPLE}
```

## 取证-1.1

![MinecraftCTF2025-4](./images/04.webp)

就这么几个 ip，挨个试试就出来了

flag

```
🚩MCCTF{10.10.0.1}
```

## 取证-2.1

![MinecraftCTF2025-5](./images/05.webp)

flag

```
🚩MCCTF{66.240.205.34:9002}
```

## 取证-3.1

在 NTFS 文件时间线搜索 `.php` 找到 `shell.php`

![MinecraftCTF2025-6](./images/06.webp)

flag

```
🚩MCCTF{C:/phpstudy_pro/WWW/uploads/shell.php}
```

## 取证-4.1

4.1 和 5.1 估计是非预期

看到 3.1 的图，图里的搜索结果基本都加上了一个奇怪的后缀 `HHuYRxB06`，回想起题目附件 `access.log.HHuYRxB06` 也有这个后缀，题目描述也说了和勒索病毒相关，那么不难推测 `HHuYRxB06` 就是勒索病毒给加上去的

然后去 GitHub 找找看有没有人讨论这个，竟然真的找到了相关的内容[Code search results](https://github.com/search?q=HHuYRxB06&type=code)

![MinecraftCTF2025-7](./images/07.webp)

上面那篇没什么对做题有帮助的信息，再看下面这个[CTF_Writeups/CyberDefenders_LockBit.md at 78ffa802f2b7db12c4fe260d3a2f088a5280b28d · ksyeung/CTF_Writeups](https://github.com/ksyeung/CTF_Writeups/blob/78ffa802f2b7db12c4fe260d3a2f088a5280b28d/CyberDefenders_LockBit.md)

翻了下发现全篇都在讨论病毒 `LockBit`，不妨先猜测答案就是这个

结合题目描述里的 `flag格式：MCCTF{WannaCry 1.0}`，从 1.0 开始逐个尝试，试到 3.0 就出来了

flag

```
🚩MCCTF{LockBit 3.0}
```

## 取证-5.1

题目说 `勒索组织留下的`，那应该就是留在勒索信里的

但是不知道为啥勒索信我提取不出来，vol2和vol3都试过了，好奇怪

然后我就接着搜索 `LockBit 3.0的C2`

![MinecraftCTF2025-8](./images/08.webp)

一篇篇翻，结果翻到[第84篇：顶级加密勒索组织LockBit的深度剖析与技战法分析（上篇）-腾讯云开发者社区-腾讯云](https://cloud.tencent.com/developer/article/2378012)这篇的时候有了新发现

![MinecraftCTF2025-9](./images/09.webp)

文章图片打码没打全，露出顶级域名了

虽然我第一反应觉得不太可能是 `.onion`，但交上去竟然通过了。。。

flag

```
🚩MCCTF{.onion}
```

# Web

## ez_Minecraft_login

是简单得不能再简单的新生赛水平的连我都能做出来的 SQL 注入！

text

```
1admin' OR '1'='1
```

用这个用户名登进来之后在 `网络` 这里直接搜 `MCCTF`

![MinecraftCTF2025-10](./images/10.webp)

flag

```
🚩mcctf{security_Big_Panda}
```
