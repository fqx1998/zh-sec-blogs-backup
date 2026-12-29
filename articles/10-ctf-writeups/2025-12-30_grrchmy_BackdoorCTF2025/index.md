---
title: BackdoorCTF2025
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2025/12/30/backdoorctf2025
published_at: '2025-12-30'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: BackdoorCTF2025 misc签到 接受邀请即可。 flag{w3lc…
license: 版权归原作者所有
content_hash: sha256:2132ef9e61f0c151c34b01f903356138e83ad7623e5bfbb578153a7fa95d05da
---

> **原文标题**：BackdoorCTF2025
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2025/12/30/backdoorctf2025>
> **发布日期**：2025-12-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2025年12月30日2025年12月30日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# BackdoorCTF2025

## misc签到

接受邀请即可。

![image-20251207132349758](./images/02.webp)

flag{w3lc0me_t0_b4ckd0or_ctf_2025!!}

## Sonic

```bash
We intercepted a strange audio transmission. Our audio analysts say it's not music, not speech, and definitely not random noise. Can you figure out what it is?
```

![image-20251207134303584](./images/03.webp)

![image-20251207134328460](./images/04.webp)

像摩斯密码，但是音频本身不像。

搜索了一圈，找到一个确认为莫斯密码的波形图（[Ling-Ink/MorseAudioDecoder: 自动从音频中提取摩斯密码](https://github.com/Ling-Ink/MorseAudioDecoder)）：

*[图片缺失: result]*

原名作者是从一段音频文件提取的波形图，而且已经说是摩斯密码，所以这道题就是摩斯密码吗？

如果是，那么我按照摩斯密码的一般解法得到的内容完全不能解码（至少浪费了1h）。

试试差分曼彻斯特。其实不行。

参考了师傅们的脚本，才知道这道题的波形图代表二进制数据，波形是非常规整的**方波**（高电平和低电平），**二进制数据按时间播放出来了**

**正确的做法是“时间膨胀还原”：**

```bash
如果一个高电平持续了 1个 单位时间
→→记为 1
如果一个高电平持续了 3个 单位时间
→→记为 111
如果一个低电平持续了 2个 单位时间
→→记为 00
```

提取数据(参考[几种编码方式（RZ、NRZ、NRZI、曼彻斯特编码）-CSDN博客](https://blog.csdn.net/qq_42955211/article/details/119114197))，用脚本得到二进制数据流：

```bash
import wave
import numpy as np
import os

filename = "challenge.wav"

def extract_raw_bits():
    if not os.path.exists(filename):
        print(f"[-] 文件不存在: {filename}")
        return

    print(f"[*] 读取音频: {filename}")
    fp = wave.open(filename, 'rb')
    n_frames = fp.getparams().nframes
    framerate = fp.getparams().framerate
    str_data = fp.readframes(n_frames)
    sampwidth = fp.getparams().sampwidth
    n_channels = fp.getparams().nchannels
    fp.close()

    # 1. 转换音频数据
    if sampwidth == 1:
        dtype = np.int8  # 8位音频通常是无符号的，但这里先按通用处理
    elif sampwidth == 2:
        dtype = np.int16
    elif sampwidth == 4:
        dtype = np.float32
    else:
        print("[-] 不支持的位深")
        return

    wave_data = np.frombuffer(str_data, dtype=dtype)
    wave_data = np.nan_to_num(wave_data)

    # 转单声道
    if n_channels > 1:
        wave_data = wave_data.reshape(-1, n_channels)[:, 0]

    # 2. 关键：根据电平判断 0 和 1
    # 规则：高电平(>0) = 1, 负电平(<0) = 0
    # 为了防止 0 附近的噪点抖动，我们加一个极小的死区，或者直接判断符号
    # 这里直接按你的指令：正为1，负为0
    bin_data = np.where(wave_data > 0, 1, 0)

    # 3. 计算状态翻转位置 (RLE 提取)
    # diff 不为 0 的地方就是跳变点
    diff = np.diff(bin_data)
    changes = np.where(diff != 0)[0]

    lengths = []
    states = []
    curr = 0

    for idx in changes:
        l = idx - curr
        # 忽略极短的采样毛刺 (例如 < 20 个采样点)
        if l > 20:
            lengths.append(l)
            # 记录这一段的状态 (取中间点的值最稳，或者直接取curr点)
            states.append(bin_data[curr])
        curr = idx + 1

    # 加上最后一段
    last_len = len(bin_data) - curr
    if last_len > 20:
        lengths.append(last_len)
        states.append(bin_data[curr])

    # 4. 确定 Unit (基础单位宽度)
    # 我们知道大约是 440，这里自动统计一下
    # 过滤掉特别长的（可能是头部），找最小的一组
    valid_lens = [x for x in lengths if x < 2000]
    if not valid_lens:
        print("[-] 未检测到有效脉冲")
        return

    unit = np.min(valid_lens)
    # 修正逻辑：如果检测到太小的噪点，强制修正回 440 附近
    if unit < 300:
        # 尝试找 400 左右的候选值
        candidates = [x for x in valid_lens if x > 350]
        if candidates:
            unit = np.min(candidates)
        else:
            unit = 440  # 兜底

    print(f"[*] 检测到的基础单位(Unit): {unit} 采样点")

    # 5. 生成比特流 (Time Expansion)
    # 核心：长度 / Unit = 位的数量
    bit_stream = ""

    print("[*] 开始解析数据流...")
    for i in range(len(lengths)):
        l = lengths[i]
        val = states[i]  # 1 或 0

        # 四舍五入计算个数
        count = int(round(l / unit))
        if count < 1: count = 1

        # 你的规则：高电平(>0)是1，负电平(<0)是0
        # bin_data里 >0 已经是1, <=0 已经是0，直接用 val 即可
        bit_stream += str(val) * count

    # 6. 输出结果信息
    total_len = len(bit_stream)
    print(f"\n[*] 提取完毕！")
    print(f"[*] 比特流总长度: {total_len}")

    # 检查是否接近 841 (29x29)
    diff_841 = abs(total_len - 841)
    if diff_841 < 50:
        print(f"[*] 提示：长度非常接近 841 (29^2)，这极有可能是一个二维码！")

    print("-" * 50)
    print("比特流预览 (前100位):")
    print(bit_stream[:100])
    print("-" * 50)

    # 保存到文件，方便下一步画图
    with open("extracted_bits.txt", "w") as f:
        f.write(bit_stream)
    print("[*] 数据已保存到 'extracted_bits.txt'")

if __name__ == "__main__":
    extract_raw_bits()
```

```bash
1111111111111111111111111111100000001110011110100000001101111101000111000101111101101000101100101100
```

- **长度检查**：统计这串数据的总位数，发现恰好是 **841 位**。
- **数学敏感度**：对 841 开根号得29
- **维度转换**：这是一个 **完全平方数**。这意味着这串一维的数据，其实应该被折叠成一个 29×29 **的正方形矩阵**

最终脚本：

让AI写即可，数据流已经给出

flag{p1x3l5_1n_4ud10_4r3_fun!}

## Fractonacci

```bash
Beautiful. Red. Fractonacci. What could this mean?? Attachment: https://drive.google.com/uc?export=download&id=107UBxD4n45kDfFAQFLfE5_1rc6yVnW1c
```

翻译： 美丽。红色。分形数列。这能意味着什么？？

感觉就是在提示red通道的数据，分型数列？暂且不知。

我首先是用binwalk提取图片数据，得到一个后缀为.zlib的文件，询问哈基米它告诉我这些数据没有什么作用，就是**正常的图像数据**本身。接着去询问哈基米思路。

Fractonacci，这是一个合成词，由 Fractal（分形）和 Fibonacci（斐波那契）组成。给出哈基米的分析：

#### 1. “Red”（红色）

- **含义：** 图片是由像素组成的，每个像素通常由 R（红）、G（绿）、B（蓝）三个通道组成。
- **推断：** 题目明确指向“Red”，说明**秘密信息只藏在红色通道里**。绿色（G）和蓝色（B）通道的数据都是干扰项或者只是为了显示图片用的，解题时应该直接丢弃，只提取所有像素的 R 值。

#### 2. “Fractonacci”（分形 + 斐波那契）

- **含义：** 这是一个合成词，由 Fractal（分形）和 Fibonacci（斐波那契）组成。
- **推断：**
- **Fibonacci（斐波那契数列）：** 1, 1, 2, 3, 5, 8, 13, 21… 这个数列在 CTF 中非常常见。
- **隐写逻辑：** 通常隐写是按顺序读取像素（第1个、第2个、第3个…）。但这里暗示我们需要**跳着读**。
- **核心算法：** 我们只读取位于斐波那契数列索引位置上的像素。比如读取第 1 个、第 2 个、第 3 个、第 5 个、第 8 个像素……

#### 3. “Beautiful”（美丽）

- **含义：** 这个词在这里其实是个“双关语”或者“气氛组”。
- 它可能指斐波那契螺旋线（黄金螺旋）非常美丽。
- 但在解密技术上，它没有提供额外的算法支持，主要是为了引出后面的 “Fractonacci”。

所以flag就是被藏在Red通道里，然后配合斐波那契数列的值，去红像素列表（将红色通道解析为一个大列表）里抓数据,通俗表示：

```bash
像素列表：[像素0, 像素1, 像素2, 像素3, 像素4, 像素5, ...]
斐波那契：         ↑     ↑     ↑             ↑
提取出： 像素1, 像素2, 像素3, 像素5...
```

像素的值是一个在[0,255]区间的整数，将从像素列表里提取的整数转化为ASCII里面对应的字符即可。

给出解题脚本：

```python
from PIL import Image

def fibonacci_gen():
    """生成斐波那契数列: 1, 1, 2, 3, 5..."""
    a, b = 1, 1
    while True:
        yield a
        a, b = b, a + b

def solve():
    img_path = 'challenge.png'  # 请确保文件名正确
    try:
        img = Image.open(img_path)
    except FileNotFoundError:
        print(f"错误：找不到文件 {img_path}，请确认脚本和图片在同一目录，或者修改代码中的路径。")
        return

    # 强制转换为 RGB 模式，丢弃透明度通道，防止报错
    img = img.convert('RGB')

    width, height = img.size
    print(f"图片尺寸: {width}x{height}, 模式: {img.mode}")

    # 将图片像素展平为一维列表，只取红色通道 (Red)
    # 提示是 "Red"，所以我们只关心 R 值
    red_pixels = []

    # 获取所有像素数据 (比双重循环 getpixel 快很多)
    all_pixels = list(img.getdata())

    for p in all_pixels:
        # p 是 (r, g, b)
        red_pixels.append(p[0])

    print(f"总像素数: {len(red_pixels)}")

    # 【核心逻辑】根据斐波那契数列提取内容
    fib = fibonacci_gen()
    decoded_chars = ""

    print("\n正在尝试解码 (Red通道 @ 斐波那契位置 -> ASCII)...")

    try:
        for index in fib:
            # 斐波那契数列增长极快，防止越界
            if index >= len(red_pixels):
                break

            # 获取对应位置的红色通道值
            r_value = red_pixels[index]

            # 将数值转为字符
            # 注意：如果提取出来是乱码，可能不是直接转chr，而是LSB隐写
            decoded_chars += chr(r_value)

    except Exception as e:
        print(f"发生错误: {e}")

    print("-" * 30)
    print("提取结果:")
    print(decoded_chars)
    print("-" * 30)

    # 如果结果看起来像 flag 但不对，可以检查一下是否从 index-1 开始（有些题目把数列当做 1, 2, 3... 对应数组下标 0, 1, 2...）

if __name__ == '__main__':
    solve()
```

得到：

```bash
提取结果:
llag{n3wt0n_fr4c74l5_4r3_b34u71ful}lp
```

### flag就是：

```bash
flag{n3wt0n_fr4c74l5_4r3_b34u71ful}
```

## 404: Friend Not Found

```bash
Author: lime_for_snake

My friend is really adventurous and a total sucker for a thrill and sci-fi movie-type action. He used to tell me how he would come to this spot in the image and just enjoy the unique view, and his mother would worry all evening. Now, he's gone MIA again. He loves to be alone and gatekeep these secret locations he has fun at.

Now I can't contact him at all and his mother is really worried. Find out for me where he has gone... I am sure he is posting about this trip on some secret social account."

Flag Format: The flag is composed of three parts joined by underscores:

Coordinates: The location coordinates of the first image up to 3 decimal places.(35.567, 108.321)

Username: The username of the secret account. (eg. fanboy_g4m1n6_30)

Place: The name of the location where he went aloof. (Mount Abu)

Example Flag: flag{35.567_108.321_fanboy_g4m1n6_30_mount_abu}

Source File

Hint:
Did I mention he’s obsessed with hacker movies? He literally types in their language, replacing letters with numbers just to gatekeep. It is almost as annoying as his obsession with that giant creature (if you know you know)
```

当时做这道题目的时候已经10钟了，出hint的时候我已经睡觉了😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😪😪😪

![image-20251207220311228](./images/05.webp)

找到位置是

![image-20251207215345802](./images/06.webp)

```bash
https://earth.app.goo.gl/?apn=com.google.earth&isi=293622097&ius=googleearth&link=https%3a%2f%2fearth.google.com%2fweb%2fsearch%2f%25e7%2594%25b0%25e8%2588%258e%25e9%25a4%25a8%25e6%259d%2591%2b%25e7%2594%25b0%25e3%2582%2593%25e3%2581%25bc%25e3%2582%25a2%25e3%2583%25bc%25e3%2583%2588%25e7%25ac%25ac1%25e4%25bc%259a%25e5%25a0%25b4%2b%25e5%25b1%2595%25e6%259c%259b%25e5%25a1%2594%2f%4040.63429662,140.57401694,35.38153458a,0d,60y,188.76109232h,80.77385277t,0r%2fdata%3dCiwiJgokCbz3mTE4U0RAES_NvfQVU0RAGUtKU2yLkWFAISLBSxh0kWFAQgIIASIaChZueUxaYi03OUU3MUp4VzFpancwNnRREAIyKQonCiUKITF2Q2xUTzgxUWNtMFFoNi0temJYT0RmeVlzalVIWi00bCABOgMKATBCAggASggIjrfi-gQQAQ
```

![image-20251207215656882](./images/07.webp)

![image-20251207215831217](./images/08.webp)

得吃。。。

40.634

140.574

easy 🤣👌

### 找username

暂且思路没有……，尝试拿附件去谷歌搜图上搜，添加关键字social media post,发现没有什么软用。。。

大海捞针了属于是。。。。。😒😒😒🥲🥲🥲

结束之后去官方频道看了一看：

404: part 1 is google lens part 2 is so scuffed but basically if u serach godzilla leeted on insta u find the account its like godzilla rice paddy 2016 or smn like that part 3: gemini one shots the image on insta

404: 第一部分是谷歌镜头 第二部分很粗糙，但基本上，如果你在 Instagram 上搜索“godzilla leeted”，就能找到那个账号。 就像 2016 年的哥斯拉稻田之类的。 第三部分：双子座在 Instagram 上发布了一张照片

[60dz1ll4 fan account 🦖 (@godzilla_r1c3_p4ddy_2016) · Instagram 照片和视频](https://www.instagram.com/godzilla_r1c3_p4ddy_2016/#)

![image-20251218213539224](./images/09.webp)

`username`:`godzilla_r1c3_p4ddy_2016`

### Place

![image-20251218214536485](./images/10.webp)

```bash
The trees whisper different stories up here. Walking towards the spark that froze in time.
Finally above the noise. Where the forest ends, the concrete begins to breathe. Feels like something landed here long ago.
```

![image-20251219142728348](./images/11.webp)

帖子里最后的图片是这个，图片识别一下：

无论如何确实找不到flag里面的地点。这道题感觉没有价值。烂题。

## exp-golomb

上水课的时候做的，下载附件，解压之后最外层是`video_raw.hevc`,直接拿potplayer播放报错。询问哈基米思路，提示我需要从`nal_units`目录下的A，B，C三个子文件夹当中的.hed文件去修复video_raw.hevc才能得到原视频，对应题目描述说 “piece these things up“。

`nal_units\A`目录下a.hed文件：

![image-20251208185655472](./images/12.webp)

根据头数据，这是一个 **HEVC 的 NAL Unit（网络抽象层单元）**，而且通过解析它的头部，可以确定它是 **SPS (Sequence Parameter Set，序列参数集)**

`nal_units\B`目录下a.hed文件:

![image-20251208185813208](./images/13.webp)

它包含了 **PPS** (Type 34) 和 **SEI** (Type 39)

`nal_units\C目录下a.hed文件:

![image-20251208190147938](./images/14.webp)

看最开头的字节：00 00 00 01 40 01

- 00 00 00 01: 起始码。
- 40 01 (Hex) -> 0100 0000 (Binary)
- Type (中间6位): 100000 -> **32** (十进制)
- **含义**: HEVC NAL Unit Type 32 是 **VPS (Video Parameter Set，视频参数集)**

在 HEVC (H.265) 视频流中，正确的解码顺序有着严格的层级规定，必须是：**VPS (32) -> SPS (33) -> PPS (34) -> SEI -> Slice Data (视频数据)**

让我们回顾一下三个文件的位置和内容：

- **文件夹 C (a.hed)**: Type 32 -> **VPS** (这是最最开始的部分！)
- **文件夹 A (a.hed)**: Type 33 -> **SPS**
- **文件夹 B (a.hed)**: Type 34 -> **PPS** + SEI

刚开始想的是将A，B，C内的文件直接按照A文件夹里面的所有.hed文件合成一个，然后其他也一样直接拼接到video_raw.hevc上面，但是会直接报错：

![image-20251208191238096](./images/15.webp)

最终解法是：A文件夹有5个.hed文件，B有3，C有3个，有`5*3*3`种组合（45种）。让AI写一个组合脚本：

```python
import os
import subprocess
import itertools

BASE = "./"   # 解压后的总目录
NAL = os.path.join(BASE, "nal_units")
RAW = os.path.join(BASE, "video_raw.hevc")

# 各类 NAL 对应目录
VPS_DIR = os.path.join(NAL, "C")   # VPS
SPS_DIR = os.path.join(NAL, "A")   # SPS
PPS_DIR = os.path.join(NAL, "B")   # PPS

# 读取文件列表
vps_files = sorted([os.path.join(VPS_DIR, f) for f in os.listdir(VPS_DIR) if f.endswith(".hed")])
sps_files = sorted([os.path.join(SPS_DIR, f) for f in os.listdir(SPS_DIR) if f.endswith(".hed")])
pps_files = sorted([os.path.join(PPS_DIR, f) for f in os.listdir(PPS_DIR) if f.endswith(".hed")])

OUTPUT_DIR = "./hevc_candidates"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def concat_to(tmpout, vps, sps, pps):
    """按 VPS → SPS → PPS → RAW 顺序拼接"""
    with open(tmpout, "wb") as w:
        for f in [vps, sps, pps, RAW]:
            with open(f, "rb") as r:
                w.write(r.read())

FFPROBE = r"C:\Users\Tian\Downloads\ffmpeg-8.0.1-essentials_build (1)\ffmpeg-8.0.1-essentials_build\bin\ffprobe.exe"

def can_decode(path):
    cmd = [
        FFPROBE,
        "-v", "error",
        "-select_streams", "v:0",
        "-count_frames",
        "-show_entries", "stream=nb_read_frames",
        "-of", "default=nokey=1:noprint_wrappers=1",
        path
    ]

    try:
        output = subprocess.check_output(cmd, stderr=subprocess.STDOUT).decode().strip()
        if output.isdigit() and int(output) > 0:
            return int(output)
    except subprocess.CalledProcessError:
        pass
    return 0

# 遍历所有组合
combo_id = 0
for vps, sps, pps in itertools.product(vps_files, sps_files, pps_files):

    tmp_out = os.path.join(OUTPUT_DIR, f"combo_{combo_id}.hevc")
    concat_to(tmp_out, vps, sps, pps)

    frame_count = can_decode(tmp_out)
    print(f"[{combo_id}] VPS={os.path.basename(vps)}, SPS={os.path.basename(sps)}, PPS={os.path.basename(pps)} → Frames={frame_count}")

    if frame_count > 0:
        print("  ==> VALID STREAM FOUND!")
        # 你可以在此处执行额外操作，如自动导帧
    combo_id += 1

print("\n=== Finished searching 45 combinations ===")
```

结果得到：

```bash
[33] VPS=c.hed, SPS=b.hed, PPS=a.hed → Frames=45
  ==> VALID STREAM FOUND!
```

找到第三十三个视频即可：

![image-20251208203937207](./images/16.webp)

flag{h265_3nc0d1ng_1s_r34lly_g00d_f0r_4K_v1d}

# Mizuhashi Simple Domain

```bash
Lab no - 0x37, tired but here is another one, what was the mode again?, resistance, impedance, admittance, oh wait....
实验编号 - 0x37，虽然疲惫但这里又有一个，刚才的模式是什么来着？电阻，阻抗，导纳，哦等等……
```

Misc always not easy to slove,when I was trying to solve it ,my head told me ,this never i can slove without GPT.😂😂Sad.

So the type of this file is `s3p`,i have never seen before.我尝试去提问GPT，得知**S3P文件**是一种用于描述三端口网络器件的S参数文件，属于`Touchstone`文件格式的一种扩展。S参数（散射参数）是射频工程中常用的参数，用于表征网络器件的电气特性。S3P文件具体用于三端口器件的仿真和测试数据存储。但是这数据意味着什么，意味着`flag`就被写入在这些数据流中，头部在附件的头部`# Hz S RI R 50`，问GPT他告诉我：

```bash
Hz  频率单位是 Hz
S   数据类型是 S 参数
RI  采用 实部 / 虚部（Real / Imag） 格式
R 50    参考阻抗是 50 Ω
```

由于是复现，我参考了别人的思路([水桥简单领域 – 后门夺取2025 |ShetCode](https://shetcode.netlify.app/writeups/backdoorctf/2025/mizuhashi-simple-domain/))，在文章当中，作者说有个三端口，这每个频率的3端口网络共有9个S参数，每个S参数是一个3×3矩阵，每个S参数是一个复数个。S参数有各种图表，比如幅度（dB）与频率、史密斯图、相位与频率等，作者最终在史密斯图标中找到了特征，也向出题人确认了这一点是对的。

史密夫图表由三个圆系构成，用以在传输线和某些波导问题中利用图解法求解，以避免繁琐的运算，特点便是省略一些计算程序，能直观地显示出数据的特征。我用GPT给出了画史密斯图的脚本(建议创建虚拟环境来运行)：

```bash
pip install scikit-rf matplotlib numpy
```

```python
import skrf as rf
import matplotlib.pyplot as plt

# ===== 配置 =====
FILE = "su1.s3p"   # 改成你的 sNp 文件
# =================

# 读取 S 参数网络
ntw = rf.Network(FILE)

nports = ntw.nports     # 端口数
freqs = ntw.f           # 频率 (Hz)

# 创建 Smith 图
fig, ax = plt.subplots(figsize=(8, 8))
rf.plotting.smith(ax=ax)

# 颜色表
colors = plt.cm.tab10(range(nports))

# 逐个端口画 Spp
for p in range(nports):
    gamma = ntw.s[:, p, p]   # Spp = 反射系数 Γ

    ax.plot(
        gamma.real,
        gamma.imag,
        '-o',                # 连线 + 点
        linewidth=1.5,
        markersize=3,
        color=colors[p],
        label=f"S{p+1}{p+1}"
    )

    # 标注起止点
    ax.plot(gamma[0].real, gamma[0].imag, 'o', color=colors[p], markersize=6)
    ax.plot(gamma[-1].real, gamma[-1].imag, 's', color=colors[p], markersize=6)

ax.set_title(
    f"Smith Chart of All Reflection S-Parameters\n"
    f"{freqs[0]/1e9:.3f} GHz → {freqs[-1]/1e9:.3f} GHz"
)

ax.legend()
plt.tight_layout()
plt.show()
```

![](https://kaliyizhong.oss-cn-beijing.aliyuncs.com/BackDoorCTF/%E5%B1%8F%E5%B9%95%E6%88%AA%E5%9B%BE%202025-12-29%20221247.png)

所以接下来的注意力放在S11数据集上。参考文章的作者尝试了各种S11数据的可视化，然后所有图表不可读，他询问了出题人：

![](https://shetcode.netlify.app/assets/wu/backdoorctf/2025/help.png)

作者说没必要绘制r11、y11或z11的频率（原文章作者将S11的数据转化成图表，比如阻抗（z）、导纳（y）或电阻（r））直接按原样绘制即可。即只需要绘制复平面图即可，我们让AI给出S11子数据的复平面图脚本：

```python
import numpy as np
import matplotlib.pyplot as plt
import skrf as rf

# ===== 配置 =====
FILE = "su1.s3p"  # 你的 touchstone 文件
Z0 = 50           # 参考阻抗（一般是 50Ω，文件里也常写 R 50）
# =================

# 读取网络
ntw = rf.Network(FILE)
ntw.z0 = Z0

# 取 S11（复数序列）
s11 = ntw.s[:, 0, 0]  # 端口1的反射系数 Γ

# S11 -> z11 -> y11
# z = Z/Z0 (归一化阻抗)，若你想要欧姆值，把 z*Z0
z11_norm = (1 + s11) / (1 - s11)
z11 = z11_norm * Z0

# y = 1/z (导纳，单位 S)
y11 = 1 / z11

# 分离实部/虚部
s_re, s_im = np.real(s11), np.imag(s11)
r, x = np.real(z11), np.imag(z11)
g, b = np.real(y11), np.imag(y11)

# ===== 画图 =====
fig, axs = plt.subplots(3, 1, figsize=(10, 16))

# Plot 1: S11 complex plane
axs[0].set_title("S11 Complex Plane (Re vs Im)")
axs[0].set_xlabel("Re(S11)")
axs[0].set_ylabel("Im(S11)")
axs[0].plot(s_re, s_im, linestyle="None", marker=".", markersize=3)
axs[0].grid(True)

# Plot 2: Impedance z11 complex plane
axs[1].set_title("Impedance Complex Plane (R vs X)")
axs[1].set_xlabel("Resistance R (Ohm)")
axs[1].set_ylabel("Reactance X (Ohm)")
axs[1].plot(r, x, linestyle="None", marker=".", markersize=3)
axs[1].grid(True)

# Plot 3: Admittance y11 complex plane
axs[2].set_title("Admittance Complex Plane (G vs B)")
axs[2].set_xlabel("Conductance G (S)")
axs[2].set_ylabel("Susceptance B (S)")
axs[2].plot(g, b, linestyle="None", marker=".", markersize=3)
axs[2].grid(True)

plt.tight_layout()
plt.show()
```

![](https://kaliyizhong.oss-cn-beijing.aliyuncs.com/BackDoorCTF/%E5%B1%8F%E5%B9%95%E6%88%AA%E5%9B%BE%202025-12-29%20224235.png)

在导纳图（第三个）中间密集而周围有分散的点，遍历不同频率的所有导纳值（y11），检查它们在中心是`密集区`还是`散射区`，根据这些，可以给每个导纳点分配0或1值，会形成一个二进制字符串，用 0x37 对每个二进制字符串字节进行 XOR 处理,转换成ASCII来获得`flag`

```python
import numpy as np
import skrf as rf
import string

PRINTABLE = set(string.printable)

def printable_ratio(s):
    if not s:
        return 0
    return sum(c in PRINTABLE for c in s) / len(s)

ntw = rf.Network("su1.s3p")

# S11 -> Z -> Y
s11 = ntw.s[:, 0, 0]
z11 = (1 + s11) / (1 - s11)
y11 = 1 / z11

# 复平面点
points = np.column_stack((np.real(y11), np.imag(y11)))
center = points.mean(axis=0)

# 两种距离定义
distance_modes = {
    "center_dist": np.linalg.norm(points - center, axis=1),
    "abs_y11": np.abs(y11),
}

threshold_modes = {
    "median": lambda d: np.median(d),
    "q55": lambda d: np.quantile(d, 0.55),
    "q60": lambda d: np.quantile(d, 0.60),
    "q65": lambda d: np.quantile(d, 0.65),
}

best = ("", 0)

for dist_name, distances in distance_modes.items():
    for th_name, th_fn in threshold_modes.items():
        T = th_fn(distances)

        for invert in [False, True]:
            bits = []
            for d in distances:
                b = d > T
                if invert:
                    b = not b
                bits.append('1' if b else '0')

            bitstring = ''.join(bits)

            for shift in range(8):
                s = bitstring[shift:]
                out = ""
                for i in range(0, len(s) - 7, 8):
                    val = int(s[i:i+8], 2) ^ 0x37
                    out += chr(val)

                score = printable_ratio(out)

                if score > best[1]:
                    best = (out, score)
                    print(
                        f"[BEST so far] "
                        f"dist={dist_name}, th={th_name}, "
                        f"invert={invert}, shift={shift}, "
                        f"printable={score:.2f}"
                    )
                    print(out)
                    print("-" * 60)

print("\n===== FINAL BEST =====")
print(best[0])
print("printable ratio:", best[1])
```

最后得到flag:`flag{el3c7r1c4l_3ngkn33ring_1s_wund3rb4r}`

数据意义解析->史密斯图表数据特征->数据可视化->数据转化为二进制进行XOR->获得Flag

[BackdoorCTF2025](https://grrchmy.cn/2025/12/30/backdoorctf2025/)
<https://grrchmy.cn/2025/12/30/backdoorctf2025/>

作者
:   清屿

发布于
:   2025年12月30日

更新于
:   2025年12月30日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#BackdoorCTF](https://grrchmy.cn/tag/backdoorctf/)
