---
title: CodeVinci Beginner CTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/CodeVinciBeginnerCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: CodeVinci Beginner CTF 2025 解题记录，涵盖隐写零宽字符、HTML 截获、Python 代码注入、pygyat 反混淆、XOR 解密、UPX 脱壳及 Rot13 解码等技巧。
license: 版权归原作者所有
content_hash: sha256:a5212c0136df46db3a0d2f438cc8a1f405b393a09660020c5b9008588746afe1
---

> **原文标题**：CodeVinci Beginner CTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/CodeVinciBeginnerCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[CodeVinciCTF](https://codevincictf.itis.pr.it/)
>
> 比赛时间：29 Mar 2025 21:00 CST - 30 Mar 2025 21:00 CST
>
> 复现的题目用🔁标注

# Intro

## Sanity Check

### Challenge

> Sanity Check
>
> misc
>
> I’m in a hurry, I’ll leave you the message in the attachments…

text

```
1‌‌‌‌‍‌‌﻿‌‌‌‌‍‬﻿﻿Welcome‌‌‌‌‍‬‍‌‌‌‌‌‍‬‍‍‌‌‌‌‍‍‍‬‌‌‌‌‍‬‬‍‌‌‌‌‍‬﻿‬‌‌‌‌‍‬‌﻿ ‌‌‌‌‍‬‬‍to‌‌‌‌‍‌‌﻿‌‌‌‌‍‍‍‌ CodeVinci‌‌‌‌‍‌‍‬ ‌‌‌‌‍﻿‬﻿Beginner‌‌‌‌‍‬‍‬‌‌‌‌‍‬﻿‌‌‌‌‌‍‬‌‍‌‌‌‌‍‬‍﻿ ‌‌‌‌‍‍﻿﻿‌‌‌‌‍‬‬‍‌‌‌‌‍﻿‌﻿‌‌‌‌‍‍﻿﻿CTF‌‌‌‌‍‬‬‌ ‌‌‌‌‍‬‍‍‌‌‌‌‍﻿‌‬‌‌‌‌‍‬‍‍‌‌‌‌‍‍﻿﻿2025. ‌‌‌‌‍‬‍‬‌‌‌‌‍‬﻿﻿‌‌‌‌‍﻿‌‬The‌‌‌‌‍‍﻿﻿‌‌‌‌‍﻿‌‬‌‌‌‌‍‬‍‍ ‌‌‌‌‍‬‌‍flag‌‌‌‌‍‬﻿‌ ‌‌‌‌‍‍﻿﻿is‌‌‌‌‍﻿‬‬‌‌‌‌‌﻿‬‌‌‌‌‌‍﻿‌‍‌‌‌‌‌﻿‌‬ ‌‌‌‌‍‬‬﻿‌‌‌‌‍﻿﻿‍here.
```

### Solution

零宽字符解密

flag

```
🚩CodeVinciCTF{flag_is_here_for_real_z8q2k}
```

## parma

### Challenge

> parma
>
> some infos about benjamin’s city
>
> [parma.html](https://codevincictf.itis.pr.it/files/a849ae77752b4c2875ed03d7cf369875/parma.html?token=eyJ1c2VyX2lkIjoxNzcsInRlYW1faWQiOjcxLCJmaWxlX2lkIjo1MX0.Z-jSUg.9bTcUmsR2JkEO6XYlIPoPB15pew)

html

```html
1<!DOCTYPE html>
2<html lang="en">
3<head>
4    <meta charset="UTF-8">
5    <meta name="viewport" content="width=device-width, initial-scale=1.0">
6    <title>Obscured Flag - History of Parma</title>
7    <style>
8        body {
9            font-family: 'Times New Roman', serif;
10            background-color: #f4e1c1;
11            color: #5a3e1b;
12            margin: 40px;
13            text-align: center;
14        }
15        .container {
16            max-width: 800px;
17            margin: auto;
18            background: #fff;
19            padding: 20px;
20            border-radius: 10px;
21            box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.1);
22        }
23        h1 {
24            font-size: 32px;
25            color: #7a4828;
26        }
27        p {
28            font-size: 18px;
29            line-height: 1.6;
30        }
31        .obscured {
32            color: black;
33            background-color: black;
34            user-select: none;
35        }
36        .flag-container {
37            margin-top: 20px;
38            font-size: 24px;
39            font-weight: bold;
40            background: #ddd;
41            padding: 10px;
42            border-radius: 5px;
43            display: inline-block;
44        }
45    </style>
46</head>
47<body>
48    <div class="container">
49        <h1>The History of Parma</h1>
50        <p>
51            Parma, one of the oldest cities in Italy, has a history dating back to Roman times.
52            Founded in 183 BC, it became an important economic and cultural center of Northern Italy.
53            During the Renaissance, under the rule of the Farnese family, the city flourished artistically and politically.
54            Even today, Parma is renowned for its culture, architecture, and gastronomy,
55            being the home of the famous Prosciutto di Parma and Parmigiano Reggiano.
56        </p>
57        <div class="flag-container">
58            <span class="obscured">C</span>
59            <span class="obscured">o</span>
60            <span class="obscured">d</span>
61            <span class="obscured">e</span>
62            <span class="obscured">V</span>
63            <span class="obscured">i</span>
64            <span class="obscured">n</span>
65            <span class="obscured">c</span>
66            <span class="obscured">i</span>
67            <span class="obscured">C</span>
68            <span class="obscured">T</span>
69            <span class="obscured">F</span>
70            <span class="obscured">{</span>
71            <span class="obscured">P</span>
72            <span class="obscured">a</span>
73            <span class="obscured">r</span>
74            <span class="obscured">m</span>
75            <span class="obscured">a</span>
76            <span class="obscured">_</span>
77            <span class="obscured">i</span>
78            <span class="obscured">s</span>
79            <span class="obscured">_</span>
80            <span class="obscured">t</span>
81            <span class="obscured">h</span>
82            <span class="obscured">e</span>
83            <span class="obscured">_</span>
84            <span class="obscured">l</span>
85            <span class="obscured">a</span>
86            <span class="obscured">s</span>
87            <span class="obscured">t</span>
88            <span class="obscured">_</span>
89            <span class="obscured">i</span>
90            <span class="obscured">n</span>
91            <span class="obscured">t</span>
92            <span class="obscured">r</span>
93            <span class="obscured">o</span>
94            <span class="obscured">}</span>
95        </div>
96    </div>
97</body>
98</html>
99
100
```

### Solution

写个脚本提取一下就好了

python

```python
1# 假设数据存储在一个列表中，每行是一个字符串
2lines = """            <span class="obscured">C</span>
3            <span class="obscured">o</span>
4            <span class="obscured">d</span>
5            <span class="obscured">e</span>
6            <span class="obscured">V</span>
7            <span class="obscured">i</span>
8            <span class="obscured">n</span>
9            <span class="obscured">c</span>
10            <span class="obscured">i</span>
11            <span class="obscured">C</span>
12            <span class="obscured">T</span>
13            <span class="obscured">F</span>
14            <span class="obscured">{</span>
15            <span class="obscured">P</span>
16            <span class="obscured">a</span>
17            <span class="obscured">r</span>
18            <span class="obscured">m</span>
19            <span class="obscured">a</span>
20            <span class="obscured">_</span>
21            <span class="obscured">i</span>
22            <span class="obscured">s</span>
23            <span class="obscured">_</span>
24            <span class="obscured">t</span>
25            <span class="obscured">h</span>
26            <span class="obscured">e</span>
27            <span class="obscured">_</span>
28            <span class="obscured">l</span>
29            <span class="obscured">a</span>
30            <span class="obscured">s</span>
31            <span class="obscured">t</span>
32            <span class="obscured">_</span>
33            <span class="obscured">i</span>
34            <span class="obscured">n</span>
35            <span class="obscured">t</span>
36            <span class="obscured">r</span>
37            <span class="obscured">o</span>
38            <span class="obscured">}</span>"""
39
40flag = ''.join([line[len('            <span class="obscured">')] for line in lines.split("\n")])
41print(flag)
```

---

# Misc

## Insanity Check

### Challenge

> Human Verification
>
> You have to verify yourself by completing this easy function:
>
> text
>
> ```
> 1def sumlist(l: list) -> int:
> 2    [your_input]
> ```
>
> I will send a random list to this function and check the result!

### Solution

只能用一句话，要尽可能简短，不能引入库，不能使用`sum()`

写一个单行循环就好了

python

```python
1def sumlist(l: list) -> int:
2    t=0;[t:=t+x for x in l];return t
```

![CodeVinciBeginnerCTF2025-1](./images/01.webp)

flag

```
🚩CodeVinciCTF{y0uv3_b3en_v3rif1ed!!}
```

## FlagGyatter

### Challenge

> FlagGyatter
>
> On skibidi Ohio NPC rizz you really think you can solve this? If you do you’re officially cooked and need to say goodbye to your rizz. Your only hope? Touching some grass before the irreversible damage sets in.
>
> Author: @xairae
>
> text
>
> ```
> 1nc codevincictf.itis.pr.it 9967
> ```
>
> [chall.gyat](https://codevincictf.itis.pr.it/files/0128739552ac56a1b74be367102c2786/chall.gyat?token=eyJ1c2VyX2lkIjoxNzcsInRlYW1faWQiOjcxLCJmaWxlX2lkIjo0OH0.Z-irvA.noVEqgGkNd4nrsXt7Gu6BhTTEb0)

gyat

```
1glaze signal, base64; from secret glaze FLAG;
2yap("""
3,------.,--.                    ,----.                    ,--.    ,--.
4|  .---'|  | ,--,--. ,---.     '  .-./pics/CodeVinciBeginnerCTF2025/  ,--. ,--.,--,--.,-'  '-.,-'  '-. ,---. ,--.--.
5|  `--, |  |' ,-.  || .-. |    |  | .---.\  '  /' ,-.  |'-.  .-''-.  .-'| .-. :|  .--'
6|  |`   |  |\ '-'  |' '-' '    '  '--'  | \   ' \ '-'  |  |  |    |  |  \   --.|  |
7`--'    `--' `--`--'.`-  /      `------'.-'  /   `--`--'  `--'    `--'   `----'`--'
8                    `---'               `---'
9
10-----------------------------------------------------------------------
11
12Bro really thinks he can try solving this :skull:
13Remember: try not to hit by the great meme depression of 2025.""")
14chat is this real __name__ == "__main__": signal.alarm(300); yap("Yah, you'd win " + FLAG) chat is this real(len(base64.b85encode(input("Rizz me up: ").encode()).hex()) == len(base64.b64encode("According to all known laws of aviation, there is no way a bee should be able to fly. Its wings are too small to get its fat little body off the ground. The bee, of course, flies anyway because bees don't care what humans think is impossible. Yellow, black. Yellow, black. Yellow, black. Yellow, black. Ooh, black and yellow! Let's shake it up a little. Barry! Breakfast is ready! Coming! Hang on a second. Hello? - Barry? - Adam? - Can you believe this is happening? - I can't. I'll pick you up. Looking sharp. Use the stairs. Your father paid good money mewing those. Sorry. I'm excited. Here's the graduate. We're very proud of you, son. A perfect report card, all B's. Very proud. Ma! I got a thing going here. - You got lint on your fuzz. - Ow! That's me! - Wave to us! We'll be diddy row 118,000. - Bye!".encode()).hex())) only in ohio yap("Bro thinks he can get me to spill the flag, get your unemployed ahhh out of here.")
```

### Solution

在网上搜了一下gyat发现了这个项目[shamith09/pygyat](https://github.com/shamith09/pygyat)

主要就是把Python的一些关键字映射转化成另一个词，并且这个过程是可逆的

在这个项目的官网找到了这个PyPI包[pygyat · PyPI](https://pypi.org/project/pygyat/)

bash

```bash
1pip install pygyat
```

安装下来之后用`pygyat -h`查看到有下面的功能

text

```
1┌──(kali㉿kali)-[~/桌面]
2└─$ pygyat -h
3usage: pygyat [-h] [-V] [-v] [-c] [-k] [-2] [-o OUTPUT] input ...
4
5PyGyat is a python preprosessor that translates braces into indentation
6
7positional arguments:
8  input                 pygyat files to process
9  args                  arguments to script
10
11options:
12  -h, --help            show this help message and exit
13  -V, --version         show program's version number and exit
14  -v, --verbose         print progress
15  -c, --compile         translate to python only (don't run files)
16  -k, --keep            keep generated python files
17  -2, --python2         use python2 instead of python3 (default)
18  -o OUTPUT, --output OUTPUT
19                        specify name of output file (if -c is present)
```

可以看到`-c`方法可以把它还原成Python代码

bash

```bash
1pygyat -c chall.gyat
```

得到的代码经过格式化后如下

python

```python
1import signal, base64
2from secret import FLAG
3
4# 打印 ASCII 艺术标题和提示信息
5print("""
6,------.,--.                    ,----.                    ,--.    ,--.
7|  .---'|  | ,--,--. ,---.     '  .-./pics/CodeVinciBeginnerCTF2025/  ,--. ,--.,--,--.,-'  '-.,-'  '-. ,---. ,--.--.
8|  `--, |  |' ,-.  || .-. |    |  | .---.\  '  /' ,-.  |'-.  .-''-.  .-'| .-. :|  .--'
9|  |`   |  |\ '-'  |' '-' '    '  '--'  | \   ' \ '-'  |  |  |    |  |  \   --.|  |
10`--'    `--' `--`--'.`-  /      `------'.-'  /   `--`--'  `--'    `--'   `----'`--'
11                    `---'               `---'
12
13-----------------------------------------------------------------------
14
15Bro really thinks he can try solving this :skull:
16Remember: try not to hit by the great meme depression of 2025.
17""")
18
19# 主程序入口
20if __name__ == "__main__":
21    # 设置超时时间为 300 秒（5 分钟）
22    signal.alarm(300)
23
24    # 提示用户输入，并对输入进行编码
25    user_input = input("Rizz me up: ")
26    encoded_user_input = base64.b85encode(user_input.encode()).hex()
27
28    # 定义固定的字符串并对其进行编码
29    fixed_string = (
30        "According to all known laws of aviation, there is no way a bee should be "
31        "able to fly. Its wings are too small to get its fat little body off the ground. "
32        "The bee, of course, flies anyway because bees don't care what humans think is "
33        "impossible. Yellow, black. Yellow, black. Yellow, black. Yellow, black. Ooh, "
34        "black and yellow! Let's shake it up a little. Barry! Breakfast is ready! Coming! "
35        "Hang on a second. Hello? - Barry? - Adam? - Can you believe this is happening? "
36        "- I can't. I'll pick you up. Looking sharp. Use the stairs. Your father paid "
37        "good money for those. Sorry. I'm excited. Here's the graduate. We're very proud "
38        "of you, son. A perfect report card, all B's. Very proud. Ma! I got a thing going "
39        "here. - You got lint on your fuzz. - Ow! That's me! - Wave to us! We'll be in "
40        "row 118,000. - Bye!"
41    )
42    encoded_fixed_string = base64.b64encode(fixed_string.encode()).hex()
43
44    # 比较两个编码后的字符串长度
45    if len(encoded_user_input) == len(encoded_fixed_string):
46        print("Yah, you'd win " + FLAG)
47    else:
48        print(
49            "Bro thinks he can get me to spill the flag, "
50            "get your unemployed ahhh out of here."
51        )
```

这里将用户的输入经过Base85转16进制，将题目的字符串经过Base64转16进制，然后把这两者的长度进行对比，如果相同就输出flag

构造出来的输入如下

text

```
111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
```

flag

```
🚩CodeVinciCTF{my_br41n_1snt_r0tt3n_3nough_f0r_th1s_}
```

## 🕵️‍♂️Undetectable Data Phantom🕵️‍♂️

### Challenge

> 🕵️‍♂️Undetectable Data Phantom🕵️‍♂️
>
> medium
>
> I found a new way to share secrets data, they are undetectable!
>
> Author: @benjamin
>
> [Undetectable_Data_Phantom](https://codevincictf.itis.pr.it/files/0c4cb58303ddc9fa5a3209c3bf78677c/Undetectable_Data_Phantom?token=eyJ1c2VyX2lkIjoxNzcsInRlYW1faWQiOjcxLCJmaWxlX2lkIjoyOH0.Z-jWGQ.FG4cURO13aq6qyFEG2ybopOilJQ)

### Solution

附件是一个ELF文件

用IDA打开后发现这是一个用Pyinstaller打包的应用

![CodeVinciBeginnerCTF2025-2](./images/02.webp)

先用pyinstxtractor解包

bash

```bash
1python pyinstxtractor.py Undetectable_Data_Phantom
```

然后用pycdc逆向得到的main.pyc

bash

```bash
1pycdc main.pyc > main.py
```

得到代码

python

```python
1# Source Generated with Decompyle++
2# File: main.pyc (Python 3.12)
3
4import socket
5import time
6ENCODED_FLAG = b"\x02+%!\x17-/'(\x07\x15\x02:+\x0c#\x1e1\x1ep3w\x1e%\x0f\x1b\x14%\x14\x1e\t q5w39"
7KEY = b'ADADADADADADADADADADADADADA'
8TARGET_IP = '127.0.0.1'
9TARGET_PORT = 4444
10
11def xor_crypt(data, key):
12    ''' Esegue XOR tra i byte dei dati e la chiave '''
13    pass
14# WARNING: Decompyle incomplete
15
16
17def send_udp_packet():
18    pass
19# WARNING: Decompyle incomplete
20
21if __name__ == '__main__':
22    send_udp_packet()
23    return None
```

接下来只要解开这个XOR加密就能拿到flag了

python

```python
1def xor_decrypt(ciphertext_hex, key_hex):
2    ciphertext_bytes = bytes.fromhex(ciphertext_hex)
3    key_bytes = bytes.fromhex(key_hex)
4
5    decrypted_bytes = bytes([c ^ key_bytes[i % len(key_bytes)] for i, c in enumerate(ciphertext_bytes)])
6
7    try:
8        return decrypted_bytes.decode('utf-8')
9    except UnicodeDecodeError:
10        return decrypted_bytes.hex()
11
12ENCODED_FLAG = b"\x02+%!\x17-/'(\x07\x15\x02:+\x0c#\x1e1\x1ep3w\x1e%\x0f\x1b\x14%\x14\x1e\t q5w39".hex()
13KEY = b'ADADADADADADADADADADADADADA'.hex()
14
15# 示例
16if __name__ == "__main__":
17    print(xor_decrypt(ENCODED_FLAG, KEY))
```

flag

```
🚩CodeVinciCTF{oMg_u_4r3_aN_UdP_Ma5t3r}
```

---

# Binary

## 🔐🛡️Password Manager🛡️🔐

### Challenge

> 🔐🛡️Password Manager🛡️🔐
>
> easy
>
> upx! I forgot to write the description.
>
> Author: @benjamin
>
> [passwordManager](https://codevincictf.itis.pr.it/files/36db751c67bb0c67e3ef94b37f90ec74/passwordManager?token=eyJ1c2VyX2lkIjoxNzcsInRlYW1faWQiOjcxLCJmaWxlX2lkIjozMH0.Z-jasA.BZBjNGA0wKDPEDA4EMyEHonX89k)

### Solution

先用upx脱壳

bash

```bash
1upx -d passwordManager
```

然后用IDA打开

![CodeVinciBeginnerCTF2025-3](./images/03.webp)

发现这行代码，拼好就是flag了

flag

```
🚩CodeVinciCTF{d0n7_u5e_UpX_FoR_r3m0v3_1nFoS_}
```

## Compiled Rome

### Challenge

> Compiled Rome
>
> Rome has been compiled please help us reconquer it!
>
> Check if there is any data inside that could endanger our enemies
>
> [RomaCompilata](https://codevincictf.itis.pr.it/files/b89211072ae9cc4ef26d6af3a26587e9/RomaCompilata?token=eyJ1c2VyX2lkIjoxNzcsInRlYW1faWQiOjcxLCJmaWxlX2lkIjo1Mn0.Z-jcOw._9QwdAxYJ86EIitYo1IJuOop1r8)

### Solution

刚用IDA打开就看到flag了

![CodeVinciBeginnerCTF2025-4](./images/04.webp)

text

```
1PbqrIvapvPGS{I3av_ivQ1_P0zc1y1}
```

![CodeVinciBeginnerCTF2025-5](./images/05.webp)

直接Rot13解码拿到flag

flag

```
🚩CodeVinciCTF{V3ni_viD1_C0mp1l1}
```
