---
title: Incognito CTF 6.0
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/IncognitoCTF60
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Incognito CTF 6.0数字取证题解，涵盖pcap流量提取隐藏PNG图片、SSTV音频解码、Base64与凯撒密码组合破解以及WAV文件LSB隐写提取。
license: 版权归原作者所有
content_hash: sha256:d760f4a95bc32b93e9646741bd7afad53245140721f9c5c54889e162b9fac40d
---

> **原文标题**：Incognito CTF 6.0
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/IncognitoCTF60>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[Incognito CTF 6.0](https://incognito.axiosiiitl.dev/)
>
> 比赛时间：2025-04-28 08:00 - 2025-04-29 08:00
>
> 复现的题目用🔁标注

# Digital Forensics

## The Fragmented Truth

### Challenge

> The Fragmented Truth
> In this sea of chaos, can you uncover the signal, where ictf holds the key to rising above the noise in the transmission?

### Solution

![IncognitoCTF60-1](./images/01.webp)

搜索 `ictf` 后找到第 22 条流量

![IncognitoCTF60-2](./images/02.webp)

发现这是一张 `.png` 图片，保存下来

![IncognitoCTF60-3](./images/03.webp)

flag

```
🚩ictf{1n_7h3_s1l3nc3_0f_fr4gm3n75_w3_r3v34l}
```

## The Spectral Image b6414

### Challenge

> The Spectral Image b6414
> Remember, sometimes the key to unlocking an image isn’t through typical means—try exploring old-school methods of transmission.

### Solution

**第一层：**改后缀

![IncognitoCTF60-4](./images/04.webp)

010 打开发现不对劲，后缀改为 `.wav` 后用 Audacity 打开分析

![IncognitoCTF60-5](./images/05.webp)

听了一下感觉像是 SSTV

**第二层：**SSTV

使用手机软件[xdsopl/robot36](https://github.com/xdsopl/robot36)读取信息

![IncognitoCTF60-6](./images/06.webp)

flag

```
🚩ictf{cjFrX3kzX2YwX2Z0M195MDB6}
```

**第三层：**base64解码

很明显还要解码

![IncognitoCTF60-7](./images/07.webp)

text

```
1r1k_y3_f0_ft3_y00z
```

**第四层：**凯撒密码

base64 解码后还是不具有语义，显然还经过替换式密码的加密，根据题目猜测移动 14 位得到具有语义的结果

![IncognitoCTF60-8](./images/08.webp)

text

```
1f1y_m3_t0_th3_m00n
```

flag

```
🚩ictf{f1y_m3_t0_th3_m00n}
```

## 🔁Sneaky_Sneaker

### Challenge

> Sneaky_Sneaker
> Something is sneaking behind the sneakers.

![IncognitoCTF60-9](./images/09.webp)

### Solution

010 打开发现下面藏了东西

![IncognitoCTF60-10](./images/10.webp)

binwalk 提取出一个压缩包，解压得到一个音频文件 `h4ck3r_h1n7.wav`

![IncognitoCTF60-11](./images/11.webp)

听不太清，用 Audacity 改变一下音高

![IncognitoCTF60-12](./images/12.webp)

用[Whisper Turbo](https://huggingface.co/spaces/hf-audio/whisper-large-v3-turbo)识别一下

![IncognitoCTF60-13](./images/13.webp)

不太准确，我认为应该是 `the key lies in the bits nobody hears`（到这一步就想不到了，没往隐写那方面想，下面是复现，思路来自[Incognito 6.0 CTF 2025 WriteUps(Sneaky Sneaker) | by Bünyamin Laçın | Apr, 2025 | Medium](https://medium.com/@bunyamin76/incognito-6-0-ctf-writeup-sneaky-sneaker-9e80516d9822)）

这一步其实是一个提示，关键藏在那些听不到的比特之中，因此应该猜到这里描述的是音频的 LSB 隐写，下面是提取脚本

python

```python
1import wave
2
3def extract_lsb(wav_path, output_path):
4    with wave.open(wav_path, 'rb') as audio:
5        frame_bytes = bytearray(list(audio.readframes(audio.getnframes())))
6
7    # 提取每个字节的最低位
8    bits = [b & 1 for b in frame_bytes]
9
10    # 将比特流重组为字节
11    extracted = bytearray()
12    for i in range(0, len(bits), 8):
13        byte = 0
14        for b in bits[i:i+8]:
15            byte = (byte << 1) | b
16        extracted.append(byte)
17
18    # 写入输出文件
19    with open(output_path, 'wb') as f:
20        f.write(extracted)
21
22    print(f"[+] 提取完成，结果保存到: {output_path}")
23
24if __name__ == "__main__":
25    wav_file = "h4ck3r_h1n7.wav"
26    output_file = "extracted_data.bin"
27    extract_lsb(wav_file, output_file)
```

![IncognitoCTF60-14](./images/14.webp)

flag

```
🚩ictf{wh15p3r5_0f_4_gh05t}
```
