---
title: WolvCTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/WolvCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: WolvCTF 2025 writeup 涵盖图片元数据提取、Linux grep 搜索、eval 注入结合 random seed 操纵、KeePass 数据库 hashcat 爆破、steghide 隐写提取及 Chip-8
  模拟器运行游戏、OSINT 地理定位到密歇根大学坐标。
license: 版权归原作者所有
content_hash: sha256:344b568bfc90083e50f86917da617ed095cb1df06afda827bb1eef104f08cadd
---

> **原文标题**：WolvCTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/WolvCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[WolvCTF 2025](https://wolvctf.io/)
>
> 比赛时间：22 Mar 2025 07:00 CST - 24 Mar 2025 07:00 CST
>
> 复现的题目用🔁标注

# Beginner

## PicturePerfect - Forensics

### Challenge

> PicturePerfect - Forensics
>
> Author: carmengh
>
> Wow what a respectful, happy looking lad! Hmmmmmmm, all I see is a snowman… maybe some details from the image file itself will lead us to the flag.
>
> Unlock Hint for 0 points
>
> Images have interesting information in their metadata!

![WolvCTF2025-1](./images/01.webp)

### Solution

直接看元信息即可

bash

```bash
1exiftool-13.25_64>exiftool hi_snowman.jpg
2ExifTool Version Number         : 13.25
3File Name                       : hi_snowman.jpg
4Directory                       : .
5File Size                       : 4.1 MB
6Zone Identifier                 : Exists
7File Modification Date/Time     : 2025:03:23 22:34:32+08:00
8File Access Date/Time           : 2025:03:23 22:57:47+08:00
9File Creation Date/Time         : 2025:03:23 22:57:36+08:00
10File Permissions                : -rw-rw-rw-
11File Type                       : JPEG
12File Type Extension             : jpg
13MIME Type                       : image/jpeg
14JFIF Version                    : 1.01
15Resolution Unit                 : inches
16X Resolution                    : 96
17Y Resolution                    : 96
18Exif Byte Order                 : Big-endian (Motorola, MM)
19Padding                         : (Binary data 268 bytes, use -b option to extract)
20XMP Toolkit                     : Image::ExifTool 11.88
21About                           : uuid:faf5bdd5-ba3d-11da-ad31-d33d75182f1b
22Title                           : wctf{d0_yOU_w@nt_t0_BUiLd_a_Sn0Wm@n}
23Image Width                     : 3024
24Image Height                    : 4032
25Encoding Process                : Baseline DCT, Huffman coding
26Bits Per Sample                 : 8
27Color Components                : 3
28Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
29Image Size                      : 3024x4032
30Megapixels                      : 12.2
```

flag

```
🚩wctf{d0_yOU_w@nt_t0_BUiLd_a_Sn0Wm@n}
```

## DigginDir - Forensics

### Challenge

> DigginDir - Forensics
>
> Author: carmengh
>
> So I tripped on an uneven sidewalk today… and I dropped the flag somewhere (oops). It’s gotta be here somewhere… right?
>
> Unlock Hint for 0 points
>
> I wish there was a linux utility that let me search for stuff...

### Solution

在Linux下搜索

bash

```bash
1grep -r "wctf{" .
```

bash

```bash
1┌──(kali㉿kali)-[~/桌面/challenge]
2└─$ grep -r "wctf{" .
3./pics/WolvCTF2025/EUOlptwlpqPt5qrGlMnFpbat6/.secret:wctf{0h_WOW_tH@Nk5_yOu_f0U^d_1t_xD}
```

或者在 VSCode 搜

![WolvCTF2025-2](./images/02.webp)

flag

```
🚩wctf{0h_WOW_tH@Nk5_yOu_f0U^d_1t_xD}
```

---

# Misc

## Eval is Evil

### Challenge

> Eval is Evil
>
> Author: EmptyBytes
>
> If eval is so bad, then why is it so easy to use?

python

```python
1import random
2
3def main():
4
5    print("Let's play a game, I am thinking of a number between 0 and", 2 ** 64, "\n")
6
7    try:
8        guess = eval(input("What is the number?: "))
9    except:
10        guess = 0
11
12    correct = random.randint(0, 2**64)
13
14    if (guess == correct):
15        print("\nCorrect! You won the flag!")
16        flag = open("flag.txt", "r").readline()
17        print(flag)
18    else:
19        print(guess)
20        print(correct)
21        print("\nYou lost lol")
22
23main()
```

### Solution

这里使用了 random 库来生成随机数，并且将生成的随机数 `correct` 与输入 `guess` 进行了对比，只要想办法让这两者相等就会返回flag了（废话

这里的 `eval()` 就留下了可操作空间

去找了一下 random 库的用法，了解到当设定了 `random.seed()` 的值之后再用 random 库生成伪随机数将会是一个固定值

因此构造出下面这一个 payload，先设定 `random.seed(0)`，然后像源码一样调用 `random.randint(0, 2**64)`，最后再次设定 `random.seed(0)`，这样一来在下一次生成的“随机数”就会是和这次的是一样的

python

```python
1(random.seed(0), random.randint(0, 2**64), random.seed(0))[1]
```

bash

```bash
1E:\Desktop>ncat evalisevil.kctf-453514-codelab.kctf.cloud 1337
2== proof-of-work: disabled ==
3Let's play a game, I am thinking of a number between 0 and 18446744073709551616
4
5What is the number?: (random.seed(0), random.randint(0, 2**64), random.seed(0))[1]
6
7Correct! You won the flag!
8wctf{Why_Gu3ss_Wh3n_Y0u_C4n_CH34T}
```

flag

```
🚩wctf{Why_Gu3ss_Wh3n_Y0u_C4n_CH34T}
```

---

# Forensics

## 🔁Passwords

### Challenge

> Passwords
>
> Author: dree
>
> I heard you’re a hacker. Can you help me get my passwords back?
>
> [Database.kdbx](https://wolvctf.io/files/21058a35157ee169a22fa6526177cc62/Database.kdbx?token=eyJ1c2VyX2lkIjoxMjg4LCJ0ZWFtX2lkIjo2NzMsImZpbGVfaWQiOjI5fQ.Z-Ud_Q.bCltotHgOH4ZXxyYAzONOzkA1rY)

### Solution

附件是一个 KeePass 数据库，尝试爆破

这里用到一个工具[ivanmrsulja/keepass2john](https://github.com/ivanmrsulja/keepass2john)，它可以将 KeePass 数据库（kdbx）转换为 John the Ripper 的格式

bash

```bash
1python keepass2john.py Database.kdbx > hash.txt
```

把得到的`hash.txt`开头的`Database<SHOULD_BE_REMOVED_INCLUDING_COLON>:`删掉，留下下面的部分

text

```
1$keepass$*2*6000*222*5bd85bff1c654df5d8cb8f64b877ea179b66978615917c39faf6edd98444928b*dec1f1a8a46d2257b1c536800ccea618d15523c983162f1a760d0f0e3f32bed6*02dc62f9e295c9a256e4e231b3102c1a*8ed6478291ac58151a98e7465f10a11e8cafc1706d048ef4f94fe51453f091bc*193dd9a5673c4a3f5b33dd59639f27760f03285044f14eacc652f4a441b45413
```

然后用 hashcat 进行破解

bash

```bash
1hashcat -a 0 -m 13400 hash.txt ./pics/WolvCTF2025/wordlists/rockyou.txt
```

这里的`rockyou.txt`是kali自带的字典`/usr/share/wordlists/rockyou.txt.gz`，我把它从虚拟机复制到了我的物理机上

下面是执行命令后的输出

bash

```bash
1hashcat (v6.2.6) starting
2
3* Device #1: WARNING! Kernel exec timeout is not disabled.
4             This may cause "CL_OUT_OF_RESOURCES" or related errors.
5             To disable the timeout, see: https://hashcat.net/q/timeoutpatch
6* Device #2: WARNING! Kernel exec timeout is not disabled.
7             This may cause "CL_OUT_OF_RESOURCES" or related errors.
8             To disable the timeout, see: https://hashcat.net/q/timeoutpatch
9nvmlDeviceGetFanSpeed(): Not Supported
10
11CUDA API (CUDA 12.7)
12====================
13* Device #1: NVIDIA GeForce RTX 4060 Laptop GPU, 7099/8187 MB, 24MCU
14
15OpenCL API (OpenCL 3.0 CUDA 12.7.33) - Platform #1 [NVIDIA Corporation]
16=======================================================================
17* Device #2: NVIDIA GeForce RTX 4060 Laptop GPU, skipped
18
19Minimum password length supported by kernel: 0
20Maximum password length supported by kernel: 256
21
22Hashes: 1 digests; 1 unique digests, 1 unique salts
23Bitmaps: 16 bits, 65536 entries, 0x0000ffff mask, 262144 bytes, 5/13 rotates
24Rules: 1
25
26Optimizers applied:
27* Zero-Byte
28* Single-Hash
29* Single-Salt
30
31Watchdog: Temperature abort trigger set to 90c
32
33Host memory required for this attack: 1475 MB
34
35Dictionary cache built:
36* Filename..: ./pics/WolvCTF2025/wordlists/rockyou.txt
37* Passwords.: 14344392
38* Bytes.....: 139921507
39* Keyspace..: 14344385
40* Runtime...: 1 sec
41
42$keepass$*2*6000*222*5bd85bff1c654df5d8cb8f64b877ea179b66978615917c39faf6edd98444928b*dec1f1a8a46d2257b1c536800ccea618d15523c983162f                                                                                                           f1a760d0f0e3f32bed6*02dc62f9e295c9a256e4e231b3102c1a*8ed6478291ac58151a98e7465f10a11e8cafc1706d048ef4f94fe51453f091bc*193dd9a5673c4a3                                                                                                           3f5b33dd59639f27760f03285044f14eacc652f4a441b45413:goblue1
43
44Session..........: hashcat
45Status...........: Cracked
46Hash.Mode........: 13400 (KeePass 1 (AES/Twofish) and KeePass 2 (AES))
47Hash.Target......: $keepass$*2*6000*222*5bd85bff1c654df5d8cb8f64b877ea...b45413
48Time.Started.....: Thu Mar 27 20:32:01 2025 (1 sec)
49Time.Estimated...: Thu Mar 27 20:32:02 2025 (0 secs)
50Kernel.Feature...: Pure Kernel
51Guess.Base.......: File (./pics/WolvCTF2025/wordlists/rockyou.txt)
52Guess.Queue......: 1/1 (100.00%)
53Speed.#1.........:   181.7 kH/s (9.00ms) @ Accel:8 Loops:256 Thr:256 Vec:1
54Recovered........: 1/1 (100.00%) Digests (total), 1/1 (100.00%) Digests (new)
55Progress.........: 98304/14344385 (0.69%)
56Rejected.........: 0/98304 (0.00%)
57Restore.Point....: 49152/14344385 (0.34%)
58Restore.Sub.#1...: Salt:0 Amplifier:0-1 Iteration:5888-6000
59Candidate.Engine.: Device Generator
60Candidates.#1....: truckin -> Donovan
61Hardware.Mon.#1..: Temp: 49c Util: 28% Core:2535MHz Mem:8000MHz Bus:8
62
63Started: Thu Mar 27 20:31:59 2025
64Stopped: Thu Mar 27 20:32:03 2025
```

因此密码就是`goblue1`

用[KeeWeb](https://app.keeweb.info/)在线打开这个数据库

![WolvCTF2025-3](./images/03.webp)

flag

```
🚩wctf{1_th0ught_1t_w4s_s3cur3?}
```

## 🔁Breakout

### Challenge

> Breakout
>
> Author: Sudojacob
>
> Something fishy about that photo… What could be hidden in this game?

### Solution

![WolvCTF2025-4](./images/04.webp)

bash

```bash
1steghide extract -sf breakout.jpg
```

用 steghide 提取，密码是空的

text

```
1steghide extract -sf breakout.jpg
2Enter passphrase:
3wrote extracted data to "breakout.ch8".
```

提取出一个文件`breakout.ch8`

在网上找了一下，发现 `.ch8` 文件是为 Chip-8 虚拟机设计的程序文件

然后找到了这个在线的模拟器[CHIP-8 Emulator](https://chip.netlify.app/emulator/)，该项目在GitHub开源[eth-p/uni-chip8](https://github.com/eth-p/uni-chip8)

![WolvCTF2025-5](./images/05.webp)

通过这个简单的小游戏就能看到flag了

flag

```
🚩WCTF{GAME_OVER_VMASBKLTNUFMGS}
```

---

# OSINT

## Wintery

### Challenge

> Wintery
>
> Author: pradhamk
>
> As the snow has once again started to fall, I spotted a flag afar. Can you find where this picture was taken? Truncate your coordinates to 3 decimal places.
>
> Flag format: wctf{latitude,longitude}
>
> 查看提示
>
> flag is in format wctf{‌##.##a,##.##b} where a+b == 4
>
> no leading zero, no space

![WolvCTF2025-6](./images/06.webp)

### Solution

从图里的旗帜可以定位到密歇根大学（University of Michigan）

然后在谷歌街景可以找到这个地方[530 S State St - Google 地圖](https://www.google.com/maps/@42.2751995,-83.7407301,3a,61.8y,262.73h,112.33t/data=!3m7!1e1!3m5!1s5bx6B5jo-hX-TlPVAu_Vkg!2e0!6shttps:%2F%2Fstreetviewpixels-pa.googleapis.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D-22.326113520055102%26panoid%3D5bx6B5jo-hX-TlPVAu_Vkg%26yaw%3D262.72939472585983!7i16384!8i8192)

![WolvCTF2025-7](./images/07.webp)

根据照片中的信息推测出拍照地点是这栋楼

![WolvCTF2025-8](./images/08.webp)

选了个附近的点

![WolvCTF2025-9](./images/09.webp)

符合题目条件

flag

```
🚩wctf{42.273,-83.741}
```
