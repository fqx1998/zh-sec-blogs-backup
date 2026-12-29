---
title: UMDCTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/UMDCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: UMDCTF 2025 比赛 writeup，涵盖 Misc、OSINT、Nyt、Reverse 类别，涉及时间戳种子爆破、DNS 查询大小写绕过、OSINT 图像地理定位、填字游戏密钥爆破、汇编反汇编与异或解密等核心技术。
license: 版权归原作者所有
content_hash: sha256:aa93c798bd380c076f87919747978d522dcdcab4c7a53485ee878b7d0d9b5b14
---

> **原文标题**：UMDCTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/UMDCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[UMDCTF 2025](https://umdctf.io/)
>
> 比赛时间：26 Apr 2025 06:00 CST - 28 Apr 2025 06:00 CST

# Misc

## find the seeds

### Challenge

> can u help Alice find her seeds in the bin? She’s pretty sure the bin hasn’t been dumped since it was generated.

python

```python
1import random
2import time
3
4seed = int(time.time())
5random.seed(seed)
6
7plaintext = b"UMDCTF{REDACTED}"
8keystream = bytes([random.getrandbits(8) for _ in range(len(plaintext))])
9ciphertext = bytes([p ^ k for p, k in zip(plaintext, keystream)])
10
11with open("secret.bin", "wb") as f:
12    f.write(ciphertext)
```

### Solution

加密过程使用了 XOR 操作，将 `plaintext` 和一个由随机数生成器（`random.getrandbits(8)`）生成的 `keystream` 进行逐字节异或操作，得到 `ciphertext`。

已知 XOR 的性质：如果 `A ^ B = C`，那么 `C ^ B = A`。因此，如果我们知道 `ciphertext` 和 `keystream`，可以通过 `ciphertext ^ keystream` 还原出 `plaintext`。

因此可以爆破加密时的时间戳，使用该时间戳重新生成 `keystream`，通过 `ciphertext ^ keystream` 还原出 `plaintext`。

python

```python
1import random
2import time
3
4# 读取密文文件
5with open("secret.bin", "rb") as f:
6    ciphertext = f.read()
7
8# 已知明文的固定前缀
9KNOWN_PREFIX = b"UMDCTF{"
10
11# 尝试还原 plaintext
12def recover_plaintext(ciphertext):
13    # 获取当前时间戳
14    current_time = int(time.time())
15
16    # 时间设置长一点进行爆破
17    for seed in range(current_time - 360000, current_time + 1):
18        random.seed(seed)
19
20        # 重新生成 keystream
21        keystream = bytes([random.getrandbits(8) for _ in range(len(ciphertext))])
22
23        # 还原 plaintext
24        plaintext = bytes([c ^ k for c, k in zip(ciphertext, keystream)])
25
26        # 检查 plaintext 是否以已知前缀开头
27        if plaintext.startswith(KNOWN_PREFIX):
28            print(f"Seed found: {seed}")
29            return plaintext
30
31    return None
32
33# 还原 plaintext
34plaintext = recover_plaintext(ciphertext)
35print(plaintext.decode('utf-8'))
```

text

```
1Seed found: 1745447710
2UMDCTF{pseudo_entropy_hidden_seed}
```

flag

```
🚩UMDCTF{pseudo_entropy_hidden_seed}
```

## tiktok-ban

### Challenge

> Oh snap! Oh crap! TikTok is banned in Ohio!
>
> nc challs.umdctf.io 32300

### Solution

服务端运行了一个 `dnsmasq` 实例，配置了一个 值为 `flag` 的TXT 记录 `tiktok.com` 。

服务端首先读取 4 字节的长度信息（大端格式），然后根据该长度读取后续的数据。

如果数据中包含 `tiktok\x03com`（即 DNS 查询格式中的 `tiktok.com`），服务器会返回一段固定的错误消息，否则就返回 flag。

因此我们需要构造一个 DNS 请求，绕过检查查询 `tiktok.com` 的 TXT 记录，从而获取 `flag`。

注意到服务端使用 `if b'tiktok\x03com' in req` 进行检查，域名是不区分大小写的，然而这里的判断是区分大小写的，因此我们可以通过利用大小写绕过构造一个等价的域名。

python

```python
1from pwn import *
2import struct
3
4HOST = "challs.umdctf.io"
5PORT = 32300
6
7# 构造 DNS 查询请求
8def create_dns_query():
9    # DNS Header (固定字段)
10    transaction_id = b"\x12\x34" # 事务 ID，可以随意设置
11    flags = b"\x01\x00"          # 标志位：标准查询
12    questions = b"\x00\x01"      # 问题数：1
13    answer_rrs = b"\x00\x00"     # 回答资源记录数：0
14    authority_rrs = b"\x00\x00"  # 权威资源记录数：0
15    additional_rrs = b"\x00\x00" # 附加资源记录数：0
16    header = transaction_id + flags + questions + answer_rrs + authority_rrs + additional_rrs
17
18    # DNS Question (查询部分)
19    qname = b"\x06Tiktok\x03com\x00"  # 域名：Tiktok.com(大小写绕过)
20    qtype = b"\x00\x10"               # 查询类型：TXT (16)
21    qclass = b"\x00\x01"              # 查询类：IN (1)
22    question = qname + qtype + qclass
23
24    # 组合完整的 DNS 请求
25    dns_query = header + question
26    return dns_query
27
28def main():
29    conn = remote(HOST, PORT)
30    dns_query = create_dns_query()
31
32    # 发送长度信息和 DNS 请求
33    conn.send(struct.pack(">I", len(dns_query)))  # 大端格式的长度
34    conn.send(dns_query)
35
36    response = conn.recvall()
37    print(response.decode())
38    conn.close()
39
40if __name__ == "__main__":
41    main()
```

---

# OSINT

## swag-like-ohio

### Challenge

> swag like ohio. down in ohio. swag like ohio. down in ohio. anyway we seem to be on a bridge. what’s the address of the bridge?
>
> flag will look like: UMDCTF{Boulder Bridge, Washington, DC 20008}

![UMDCTF2025-1](./images/01.webp)

### Solution

![UMDCTF2025-2](./images/02.webp)

先识图找ohio找到这篇文章[Vacancies — Marietta Main Street](https://www.mariettamainstreet.org/vacancies)

再用这篇文章里的图接着搜

![UMDCTF2025-3](./images/03.webp)

再找到维基百科上的这张图[File:Ohio - Marietta - Dime Bank.jpg - Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ohio_-_Marietta_-_Dime_Bank.jpg)，得知这个建筑是 `Marietta Dime Bank`

![UMDCTF2025-4](./images/04.webp)

在这里[200 Putnam Street in Historic Downtown Marietta, OH](https://www.promanco.com/property/200-putnam-street)找到地址 `200 Putnam Street, Marietta, OH 45750`

![UMDCTF2025-5](./images/05.webp)

到谷歌地图直接搜

![UMDCTF2025-6](./images/06.webp)

[Putnam Bridge - Google 地圖](https://www.google.com/maps/place/Putnam+Bridge,+Marietta,+OH+45750%E7%BE%8E%E5%9C%8B/@39.413666,-81.457451,3a,47.1y,48.97h,91.05t/data=!3m7!1e1!3m5!1scXOPPQ9-tGSd5R0u1q9RpQ!2e0!6shttps:%2F%2Fstreetviewpixels-pa.googleapis.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D-1.0450141252124752%26panoid%3DcXOPPQ9-tGSd5R0u1q9RpQ%26yaw%3D48.97438645219459!7i16384!8i8192!4m6!3m5!1s0x8849cb8ee15ee47b:0x66d0d12226b0160f!8m2!3d39.4135574!4d-81.4576844!16s%2Fg%2F11xl7g3mw)

flag

```
🚩UMDCTF{Putnam Bridge, Marietta, OH 45750}
```

## sunshine

### Challenge

> what a nice sunny day. what is the full address of house number 356?
>
> flag will look like: UMDCTF{3983 Campus Dr, College Park, MD 20742}

![UMDCTF2025-7](https://img.aristore.eu.org/UMDCTF2025-7.webp)

### Solution

![UMDCTF2025-8](./images/07.webp)

搜索题目给定的这栋房子发现它是篮球篮球运动员 `LeBron James` 童年的住所

在第一个搜索结果[Where LeBron James Lives: A Peek Into LeBron’s Homes Interbasket](https://www.interbasket.net/news/where-does-lebron-james-live/37678/)中发现 `LeBron’s Childhood Home in Akron, Ohio`

进一步搜索

![UMDCTF2025-9](./images/08.webp)

在第一个搜索结果[LeBron James’ childhood home in Akron, OH (Google Maps)](https://virtualglobetrotting.com/map/lebron-james-childhood-home/view/google/)中找到题目给定的地址（甚至街景都一模一样）

[356 Hillwood Dr - Google 地圖](https://maps.google.com/maps/@41.0882483,-81.5455969,0a,73.7y,276.12h,90.49t/data=!3m4!1e1!3m2!1sm51NF7FUJB2mgYQk2Cwexg!2e0?source=apiv3)

![UMDCTF2025-10](./images/09.webp)

位于 `356 Hillwood Dr, Akron, OH 44320美國`

flag

```
🚩UMDCTF{356 Hillwood Dr, Akron, OH 44320}
```

## beauty

### Challenge

> truly a beautiful panorama. ohio is not always ugly. i really wanna know who made this pano tho. what’s their name?
>
> flag will look like: UMDCTF{Darryll Pines}

![UMDCTF2025-11](https://img.aristore.eu.org/UMDCTF2025-11.webp)

### Solution

![UMDCTF2025-12](./images/10.webp)

搜到这篇百科[List of tallest buildings in Ohio - Wikipedia](https://en.wikipedia.org/wiki/List_of_tallest_buildings_in_Ohio)

![UMDCTF2025-13](./images/11.webp)

找到这个建筑[AEP Building - Wikipedia](https://en.wikipedia.org/wiki/AEP_Building)，然后到谷歌地图上搜

![UMDCTF2025-14](./images/12.webp)

[Battelle Riverfront Park - Google 地圖](https://www.google.com/maps/place/AEP+Building,+1+Riverside+Plaza,+Columbus,+OH+43215%E7%BE%8E%E5%9C%8B/@39.9622967,-83.0058701,3a,75y,90.66h,90t/data=!3m8!1e1!3m6!1sCIHM0ogKEICAgIC-xcOodw!2e10!3e11!6shttps:%2F%2Flh3.googleusercontent.com%2Fgpms-cs-s%2FAIMqDu2ikBdHwBfib4hiv06GncVvVVJdnVZSfnuHGIDJDlIamgBGfsKWsDPq23IyQ3o_DI_BVxdRn4tOrI3OcbsWrBtVxQ2wQOj5DpnTkxmZ4M1iUFn7vp5SO5ZIqzwRG9kN5BJKVwLt%3Dw900-h600-k-no-pi0-ya90.65540417635094-ro0-fo100!7i8192!8i4096!4m6!3m5!1s0x88388f3ad267456b:0xf3396b74a3905c4f!8m2!3d39.9650383!4d-83.0064261!16s%2Fm%2F04g1hz0)

flag

```
🚩UMDCTF{Neil Larimore}
```

## the-master

### Challenge

> trust me bro, i know what im talking about. im the master when it comes to these things. what street are we on?
>
> flag will look like: `UMDCTF{Campus Dr, College Park, MD 20742}`

![UMDCTF2025-15](./images/13.webp)

### Solution

![UMDCTF2025-16](./images/14.webp)

识图找到维基百科上的这张图片[File:Lore City UMC.jpg - Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lore_City_UMC.jpg)

下面给出了拍摄这张图时所在的坐标[GeoHack - File:Lore City UMC.jpg](https://geohack.toolforge.org/geohack.php?pagename=File:Lore_City_UMC.jpg&params=039.983889_N_-081.458889_E_globe:Earth_type:camera__&language=en)

打开谷歌地图[39°59’02.0”N 81°27’32.0”W - Google Maps]([39°59’02.0”N 81°27’32.0”W - Google Maps](https://www.google.com/maps?ll=39.983889,-81.458889&q=39.983889,-81.458889&hl=en&t=m&z=15))

最终可以定位到这里[190 Main St - Google Maps](https://www.google.com/maps/@39.9841877,-81.4592809,3a,75y,124.2h,95.78t/data=!3m7!1e1!3m5!1spPe_95yKHPKovz_FkquPiQ!2e0!6shttps:%2F%2Fstreetviewpixels-pa.googleapis.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D-5.7819677452202285%26panoid%3DpPe_95yKHPKovz_FkquPiQ%26yaw%3D124.19571111928842!7i16384!8i8192)

flag

```
🚩UMDCTF{Main St, Lore City, OH 43755}
```

---

# Nyt

## the-mini

### Challenge

> Joel Fagliano has nothing on me. (flag is all caps)

### Solution

![UMDCTF2025-17](./images/15.webp)

这是个填字游戏

![UMDCTF2025-18](./images/16.webp)

并且它的 solution 被锁住了

然而这里的 key 只有 4 位数，因此直接爆破

在 GitHub 上找了个处理 `.puz` 的 Python 库[alexdej/puzpy](https://github.com/alexdej/puzpy)，然后就是写脚本调用接口爆破了

python

```python
1import puz
2
3def brute_force_unlock(puzzle, max_key=10000):
4    """
5    尝试暴力破解锁定的谜题。
6
7    :param puzzle: puz.Puzzle 对象
8    :param max_key: 最大密钥值，默认为 10000
9    :return: 解锁后的谜题对象（如果成功），否则返回 None
10    """
11    for key in range(max_key):
12        if puzzle.unlock_solution(key):
13            print(f"成功解锁！密钥为: {key}")
14            return puzzle
15    print("未能找到正确的密钥。")
16    return None
17
18def main():
19    # 文件路径
20    file_path = "the_mini.puz"
21
22    try:
23        # 读取 .puz 文件
24        puzzle = puz.read(file_path)
25
26        # 检查是否被锁定
27        if puzzle.is_solution_locked():
28            print("谜题被锁定，尝试暴力破解...")
29            unlocked_puzzle = brute_force_unlock(puzzle)
30
31            if unlocked_puzzle:
32                # 输出解锁后的解决方案
33                print("解锁后的解决方案:")
34                print(unlocked_puzzle.solution)
35            else:
36                print("暴力破解失败。")
37        else:
38            print("谜题未被锁定，直接输出解决方案:")
39            print(puzzle.solution)
40
41    except puz.PuzzleFormatError as e:
42        print(f"读取谜题文件时发生错误: {e}")
43    except Exception as e:
44        print(f"发生未知错误: {e}")
45
46if __name__ == "__main__":
47    main()
```

运行得到输出

text

```
1谜题被锁定，尝试暴力破解...
2成功解锁！密钥为: 5727
3解锁后的解决方案:
4UMDCTFCANYOUBEATMYTIME...
```

flag

```
🚩UMDCTF{CANYOUBEATMYTIME}
```

---

# Reverse

## deobfuscation

### Challenge

> the chall is not that complex. the key is to read ASSEMBLY!

### Solution

![UMDCTF2025-19](./images/17.webp)

入口函数的分析如图，只要提取固定数组 `byte_402000` 和 `byte_402034`，然后通过异或运算就可以还原出正确的输入，下面是提取出的 `byte_402000` 和 `byte_402034` 的内容

text

```
1.data:0000000000402000 20                            byte_402000 db 20h                      ; DATA XREF: LOAD:00000000004000C0↑o
2.data:0000000000402000                                                                       ; start:loc_40105D↑r
3.data:0000000000402001 22                            db  22h ; "
4.data:0000000000402002 20                            db  20h
5.data:0000000000402003 26                            db  26h ; &
6.data:0000000000402004 35                            db  35h ; 5
7.data:0000000000402005 37                            db  37h ; 7
8.data:0000000000402006 14                            db  14h
9.data:0000000000402007 07                            db    7
10.data:0000000000402008 46                            db  46h ; F
11.data:0000000000402009 00                            db    0
12.data:000000000040200A 5A                            db  5Ah ; Z
13.data:000000000040200B 17                            db  17h
14.data:000000000040200C 44                            db  44h ; D
15.data:000000000040200D 35                            db  35h ; 5
16.data:000000000040200E 52                            db  52h ; R
17.data:000000000040200F 0C                            db  0Ch
18.data:0000000000402010 70                            db  70h ; p
19.data:0000000000402011 28                            db  28h ; (
20.data:0000000000402012 37                            db  37h ; 7
21.data:0000000000402013 1C                            db  1Ch
22.data:0000000000402014 5B                            db  5Bh ; [
23.data:0000000000402015 1D                            db  1Dh
24.data:0000000000402016 70                            db  70h ; p
25.data:0000000000402017 16                            db  16h
26.data:0000000000402018 76                            db  76h ; v
27.data:0000000000402019 50                            db  50h ; P
28.data:000000000040201A 69                            db  69h ; i
29.data:000000000040201B 5C                            db  5Ch ; \
30.data:000000000040201C 6E                            db  6Eh ; n
31.data:000000000040201D 6C                            db  6Ch ; l
32.data:000000000040201E 1B                            db  1Bh
33.data:000000000040201F 12                            db  12h
34.data:0000000000402020 54                            db  54h ; T
35.data:0000000000402021 69                            db  69h ; i
36.data:0000000000402022 2D                            db  2Dh ; -
37.data:0000000000402023 38                            db  38h ; 8
38.data:0000000000402024 06                            db    6
39.data:0000000000402025 23                            db  23h ; #
40.data:0000000000402026 11                            db  11h
41.data:0000000000402027 3D                            db  3Dh ; =
42.data:0000000000402028 2F                            db  2Fh ; /
43.data:0000000000402029 00                            db    0
44.data:000000000040202A 02                            db    2
45.data:000000000040202B 4A                            db  4Ah ; J
46.data:000000000040202C 68                            db  68h ; h
47.data:000000000040202D 45                            db  45h ; E
48.data:000000000040202E 3B                            db  3Bh ; ;
49.data:000000000040202F 64                            db  64h ; d
50.data:0000000000402030 1A                            db  1Ah
51.data:0000000000402031 20                            db  20h
52.data:0000000000402032 55                            db  55h ; U
53.data:0000000000402033 05                            db    5
54.data:0000000000402034                               ; char byte_402034[52]
55.data:0000000000402034 75                            byte_402034 db 75h                      ; DATA XREF: start+43↑r
56.data:0000000000402035 6F                            db  6Fh ; o
57.data:0000000000402036 64                            db  64h ; d
58.data:0000000000402037 65                            db  65h ; e
59.data:0000000000402038 61                            db  61h ; a
60.data:0000000000402039 71                            db  71h ; q
61.data:000000000040203A 6F                            db  6Fh ; o
62.data:000000000040203B 75                            db  75h ; u
63.data:000000000040203C 75                            db  75h ; u
64.data:000000000040203D 76                            db  76h ; v
65.data:000000000040203E 69                            db  69h ; i
66.data:000000000040203F 45                            db  45h ; E
67.data:0000000000402040 60                            db  60h ; `
68.data:0000000000402041 70                            db  70h ; p
69.data:0000000000402042 7F                            db  7Fh ; 
70.data:0000000000402043 65                            db  65h ; e
71.data:0000000000402044 54                            db  54h ; T
72.data:0000000000402045 77                            db  77h ; w
73.data:0000000000402046 63                            db  63h ; c
74.data:0000000000402047 74                            db  74h ; t
75.data:0000000000402048 68                            db  68h ; h
76.data:0000000000402049 42                            db  42h ; B
77.data:000000000040204A 53                            db  53h ; S
78.data:000000000040204B 54                            db  54h ; T
79.data:000000000040204C 45                            db  45h ; E
80.data:000000000040204D 03                            db    3
81.data:000000000040204E 3D                            db  3Dh ; =
82.data:000000000040204F 7F                            db  7Fh ; 
83.data:0000000000402050 31                            db  31h ; 1
84.data:0000000000402051 58                            db  58h ; X
85.data:0000000000402052 75                            db  75h ; u
86.data:0000000000402053 46                            db  46h ; F
87.data:0000000000402054 75                            db  75h ; u
88.data:0000000000402055 44                            db  44h ; D
89.data:0000000000402056 60                            db  60h ; `
90.data:0000000000402057 78                            db  78h ; x
91.data:0000000000402058 6A                            db  6Ah ; j
92.data:0000000000402059 74                            db  74h ; t
93.data:000000000040205A 51                            db  51h ; Q
94.data:000000000040205B 4F                            db  4Fh ; O
95.data:000000000040205C 1C                            db  1Ch
96.data:000000000040205D 5F                            db  5Fh ; _
97.data:000000000040205E 76                            db  76h ; v
98.data:000000000040205F 79                            db  79h ; y
99.data:0000000000402060 0B                            db  0Bh
100.data:0000000000402061 2D                            db  2Dh ; -
101.data:0000000000402062 75                            db  75h ; u
102.data:0000000000402063 45                            db  45h ; E
103.data:0000000000402064 4B                            db  4Bh ; K
104.data:0000000000402065 55                            db  55h ; U
105.data:0000000000402066 66                            db  66h ; f
106.data:0000000000402067 78                            db  78h ; x
```

编写脚本还原

python

```python
1byte_402000 = [
2    0x20, 0x22, 0x20, 0x26, 0x35, 0x37, 0x14, 0x07,
3    0x46, 0x00, 0x5A, 0x17, 0x44, 0x35, 0x52, 0x0C,
4    0x70, 0x28, 0x37, 0x1C, 0x5B, 0x1D, 0x70, 0x16,
5    0x76, 0x50, 0x69, 0x5C, 0x6E, 0x6C, 0x1B, 0x12,
6    0x54, 0x69, 0x2D, 0x38, 0x06, 0x23, 0x11, 0x3D,
7    0x2F, 0x00, 0x02, 0x4A, 0x68, 0x45, 0x3B, 0x64,
8    0x1A, 0x20, 0x55, 0x05
9]
10
11byte_402034 = [
12    0x75, 0x6F, 0x64, 0x65, 0x61, 0x71, 0x6F, 0x75,
13    0x75, 0x76, 0x69, 0x45, 0x60, 0x70, 0x7F, 0x65,
14    0x54, 0x77, 0x63, 0x74, 0x68, 0x42, 0x53, 0x54,
15    0x45, 0x03, 0x3D, 0x7F, 0x31, 0x58, 0x75, 0x46,
16    0x75, 0x44, 0x60, 0x78, 0x6A, 0x74, 0x51, 0x4F,
17    0x1C, 0x5F, 0x76, 0x79, 0x0B, 0x2D, 0x75, 0x45,
18    0x4B, 0x55, 0x66, 0x78
19]
20
21correct_input = []
22for i in range(len(byte_402000)):
23    correct_input.append(byte_402000[i] ^ byte_402034[i])
24
25print("".join(chr(c) for c in correct_input))
```

flag

```
🚩UMDCTF{r3v3R$E-i$_Th3_#B3ST#_4nT!-M@lW@r3_t3chN!Qu3}
```
