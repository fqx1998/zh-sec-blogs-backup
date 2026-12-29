---
title: 第二届“Parloo”CTF应急响应挑战赛
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/palucup2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 第二届Parloo CTF应急响应挑战赛题解，涵盖Misc（量子比特二进制、时间戳XOR爆破、base64隐藏、iOS截图修复、GIF几何体编码、API反馈验证、时间循环十六进制、二进制时间戳解析、jsteg隐写）、Web（转账金额篡改漏洞）、Reverse（位置索引异或、flat加密逆向）等12道题目的解题思路与fl...
license: 版权归原作者所有
content_hash: sha256:867ac9a339594fff97cd040823fd0e54e0ec1476b0abbb37a044c37532592de0
---

> **原文标题**：第二届“Parloo”CTF应急响应挑战赛
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/palucup2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Misc

## 量子迷宫

### Challenge

> 未来量子实验室的AI将机密数据加密成了量子迷宫，每一行代表一个量子比特操作。只有通过逆向坍缩观测，才能还原出被量子噪声掩盖的密钥。实验室遗留的日志文件似乎隐藏着关键线索（flag格式：palu{32位md5}）

### Solution

![palucup2025-1](./images/01.webp)

提取出QUBIT|后面的字符（索引为6）并连接->二进制转字符（字节长度为8）

python

```python
1data = """
2QUBIT|0⟩ → X Gate
3QUBIT|1⟩ → Y Gate PHOTON: 2492°
4QUBIT|1⟩ → X Gate
5...
6"""
7
8bits = ''.join([line[6] for line in data.splitlines() if len(line) > 6])
9for i in range(0, len(bits), 8):
10    chunk = bits[i:i+8]
11    char = chr(int(chunk, 2))
12    print(char,end="")
```

flag

```
🚩palu{aea437c12b149750383fe56727ec5344}
```

## 时间折叠

### Challenge

> 某服务器系统日志中发现异常的时间戳记录，所有时间均显示为”1970-01-01 08:00:00”。技术员发现日志中存在与时间无关的二进制干扰信号，你能从被折叠的时空中找到隐藏的flag吗？

### Solution

python

```python
1data = """
2[1970-01-01 08:00:00] System boot sequence initiated
3[1970-01-01 08:00:00] SYSTEM ALERT: Time anomaly detected at 00000000fe ns
4[1970-01-01 08:00:00] SYSTEM ALERT: Time anomaly detected at 10000000ef ns
5...
6[1970-01-01 08:00:00] SYSTEM ALERT: Time anomaly detected at 380000000f3 ns
7[1970-01-01 08:00:00] System entering chronostasis mode
8"""
9
10result = ' '.join([line[-5:-3] for line in data.splitlines() if len(line) > 60])
11
12# 将十六进制字符串转换为字节数组
13byte_data = bytes.fromhex(result)
14
15# 尝试 XOR 解密
16def xor_decrypt(data, key):
17    return bytes([b ^ key for b in data])
18
19# 假设密钥是一个单字节值（0x00 到 0xFF）
20for key in range(256):
21    decrypted_data = xor_decrypt(byte_data, key)
22    try:
23        decrypted_string = decrypted_data.decode('utf-8')
24        if decrypted_string.startswith("palu"):
25            print(f"找到匹配的密钥: {key}")
26            print("还原的目标字符串:", decrypted_string)
27            break
28    except UnicodeDecodeError:
29        continue
30else:
31    print("未找到以 'palu' 开头的字符串")
```

XOR解密，爆破得到密钥为142

flag

```
🚩palu{This_is_A_Sample_Flag_Change_Me!!}
```

## TopSecret

### Challenge

> 你从某机密设施偷取了一份文件,但你被发现了,最后只收到一份乱码,你能从中提取到有用的信息吗?

### Solution

看着就像base64，直接搜`cGFsd`

![palucup2025-2](./images/02.webp)

`cGFsdXtZb3VfcmVfYV9yZWFsXzUwd30=`复制下来拿去解码

![palucup2025-3](./images/03.webp)

flag

```
🚩palu{You_re_a_real_50w}
```

## screenshot

### Challenge

> 有个笨比截图flag的时候不小心发到群里了,细心和反回撤的群友已经偷偷记录下来了

### Solution

苹果手机的无效打码还挺有名的，改一下曝光亮度那些就能出

不过因为我懒得调参数所以就用StegSolve了

![palucup2025-4](./images/04.webp)

flag

```
🚩palu{why_you_spy_me}
```

## 几何闪烁的秘密

### Challenge

> 我们找到了一张神秘的GIF图片，里面似乎隐藏着重要信息。仔细观察，你会发现四个几何体在不同时刻闪现出一些奇怪的字符。你能从中提取出完整的Flag吗？

### Solution

在蓝色圆圈发现flag头经过base64编码后的结果`cGFsd`

分别提取图片里的字母

> 圆形：cGFsXttcFsdXtcGFdXtt
>
> 方形：YXN0XJfYN0ZXfYXNZXJf
>
> 三角形：b2Zf2VvbZfZ2vb2ZZ2Vv
>
> 五边形：bWV0nl9bV0cn9bWVcnl9

这里拿圆形举例

> cGFsXttcFsdXtcGFdXtt ->
>
> cGFsXtt cFsdXt cGFdXtt ->
>
> 求同存异得到 cGFsdXtt

同理得到其他几个图形对应的字符串，拼接得到`cGFsdXttYXN0ZXJfb2ZfZ2VvbWV0cnl9`

解码得到flag

flag

```
🚩palu{master_of_geometry}
```

## dorodoro

### Challenge

### Solution

![palucup2025-5](./images/05.webp)

![palucup2025-6](./images/06.webp)

python

```python
1import requests
2
3url = "http://challenge.qsnctf.com:31868/check"
4
5data_template = {
6    "part1": "",
7    "part2": "",
8    "part3": "",
9    "part4": ""
10}
11
12def orange(part):
13    for n in range(1, 100): # "哦润吉"重复n次
14        data_template[f"part{part}"] = "哦润吉" * n
15
16        response = requests.post(url, json=data_template)
17
18        result = response.json()
19
20        if result.get("feedback", {}).get(f"part{part}") == True:
21            print(f"[*] 找到了正确的 part{part} 值！")
22            print(data_template[f'part{part}'])
23            return result
24
25# print(orange(1))
26# print(orange(2))
27# print(orange(3))
28print(orange(4))
```

## 时间循环的信使

### Challenge

> 某神秘组织通过时间循环传递加密信息，我们在捕获的流量日志中发现异常时间戳。日志文件显示：“在错误的时间做正确的事，在正确的时间解开谜题”，flag格式为palu{xxx}

### Solution

先把附件丢给AI让它帮忙按时间从小到大排序，然后手动清理数据，只留下循环的

然后把循环的数字拼起来（这里的操作是取每行的最后一个字符）

python

```python
1data = """
21745396077|77777777
31745396138|00000000
41745396199|66666666
51745396260|11111111
61745396321|66666666
71745396382|cccccccc
81745396443|77777777
91745396504|55555555
101745396565|77777777
111745396626|bbbbbbbb
121745396687|55555555
131745396748|44444444
141745396809|66666666
151745396870|99999999
161745396931|66666666
171745396992|dddddddd
181745397053|66666666
191745397114|55555555
201745397175|55555555
211745397236|ffffffff
221745397297|33333333
231745397358|11111111
241745397419|77777777
251745397480|33333333
261745397541|55555555
271745397602|ffffffff
281745397663|66666666
291745397724|33333333
301745397785|77777777
311745397846|99999999
321745397907|66666666
331745397968|33333333
341745398029|66666666
351745398090|cccccccc
361745398151|33333333
371745398212|11111111
381745398273|66666666
391745398334|33333333
401745398395|44444444
411745398456|00000000
421745398517|66666666
431745398578|cccccccc
441745398639|55555555
451745398700|ffffffff
461745398761|33333333
471745398822|00000000
481745398883|77777777
491745398944|88888888
501745399005|77777777
511745399066|dddddddd
52"""
53
54last_chars = [line[-1] for line in data.splitlines() if line]
55print(''.join(last_chars))
```

拼起来得到`70616c757b54696d655f31735f6379636c3163406c5f30787d`，拿去CyberChef十六进制转字符串

![palucup2025-7](./images/07.webp)

flag

```
🚩palu{Time_1s_cycl1c@l_0x}
```

## 时间交织的密语

### Challenge

> 我们在暗网服务器中发现了一个神秘文件，据说是某个黑客组织的「时空密钥」，文件内容似乎由大量时间戳构成。情报显示，只有将时间维度与二进制低语结合才能解开秘密。线索隐藏在时空的起点与终点之间。

### Solution

“文件内容似乎由大量时间戳构成”提示了要把十六进制转为十进制得到时间戳

“将时间维度与二进制低语结合”提示了要取时间戳的最后两位

“线索隐藏在时空的起点与终点之间”提示了最终解出来的结果要把第一个和最后一个字符去除，保留中间的部分

python

```python
1import struct
2
3with open("timestream.bin", 'rb') as f:
4    data = f.read()
5
6hex_result = ''
7
8for i in range(0, len(data), 4):
9    chunk = data[i:i+4]
10    # 使用大端模式解包为无符号整数（UNIX 时间戳）
11    timestamp, = struct.unpack('>I', chunk)
12
13    # 取模后转为十六进制，去掉前缀 '0x'
14    hex_digit = format(timestamp % 100, 'x') # 取最后两位
15    hex_result += hex_digit
16
17flag = bytes.fromhex(hex_result[1:-1]).decode('utf-8') # 保留中间部分
18print(flag)
```

flag

```
🚩palu{Time_1s_B1nary_Whisper}
```

## 最弱帕鲁

### Challenge

> 刚学习网络安全的帕鲁下班回来天塌了，自己珍藏的文件居然忘记了密码！不对…知道密码也没用啊！

### Solution

jsteg隐写，工具下载[lukechampine/jsteg](https://github.com/lukechampine/jsteg/releases)

> jsteg.exe reveal 弱帕鲁.jpg
> SuperPassw0rdNeverGuess

得到解压密码`SuperPassw0rdNeverGuess`

> NOTE
>
> 等WP复现ing

---

# Web

## CatBank

### Challenge

> 🐱 欢迎光临猫猫银行！
> 一家由 喵星人 运营的银行！你励志要 赚一百万，但……
> 这家银行的代码是猫爪写的 🐾💻，好像有漏洞？
> 猫猫银行最近有网络波动 在被未知势力攻击!!!

### Solution

先注册两个号，就分别叫1和2吧

登录账号2给1转账0.01元

![palucup2025-8](./images/08.webp)

抓包找到这条记录，修改金额后重新发送（金额要大于等于一百万）

![palucup2025-9](./images/09.webp)

然后登录账号1，此时给任意一个用户转账一百万就会显示flag

![palucup2025-10](./images/10.webp)

flag

```
🚩palu{4e730efb2ca3433e806f150c53f4bfa2}
```

---

# Reverse

## PosltionalXOR

### Chall

> qcoqVh{ebccocH^@Lgt{gt|g

### Solution

根据加密算法分析，每个字符的加密密钥为其在字符串中的位置索引加1。因此，解密时需将每个密文字符与其位置索引加1后的值进行异或运算。

python

```python
1ciphertext = "qcoq~Vh{e~bccocH^@Lgt{gt|g"
2transformed = []
3for idx, char in enumerate(ciphertext):
4    position = idx + 1
5    original_ascii = ord(char)
6    new_ascii = original_ascii ^ position
7    transformed_char = chr(new_ascii)
8    transformed.append(transformed_char)
9print(''.join(transformed))
```

flag

```
🚩palu{PosltionalXOR_sample}
```

## PaluFlat

### Challenge

> 帕鲁不是死肥宅，帕鲁不胖！帕鲁头晕目眩绝对不是炫多了！

### Solution

用010editor打开附件发现是7z压缩包，改后缀解压后用IDA分析。

我们通过静态分析发现，函数的大致流程如下：

对于每个字符 `a1[i]`：

1. 使用 `"flat"` 或 `"palu"` 中的一个字符串循环异或：

   c

   ```c
   1char key = flat_or_palu[i % len];
   2char tmp = a1[i] ^ key;
   ```
2. 对异或后的 `tmp` 做一些变换：

   - 可能是 nibble swap（交换高低 4 位）
   - 可能减去 85
   - 可能按位取反

这些操作根据 `n12345` 的比特位动态选择。

不过，由于 `n12345 = 12345` 是固定的，因此每一步的操作是固定的。

既然整个过程是确定性的，我们可以直接暴力枚举所有可能的 ASCII 字符，找到经过 sub_401550() 后等于 v5[i] 的字符即可。

python

```python
1def encrypt_char(c, index):
2    # 模拟 sub_401550 的单个字符处理逻辑
3    # 根据 index 决定使用哪个 key 字符串
4    key_str = "flat" if (index & 1) else "palu"
5    key = key_str[index % len(key_str)]
6    tmp = c ^ ord(key)
7    tmp = ((tmp << 4) & 0xF0) | ((tmp >> 4) & 0x0F)  # Nibble swap
8    tmp -= 85
9    tmp = ~tmp & 0xFF  # 取反并保持在 byte 范围
10    return tmp
11
12# v5 数组
13v5 = [
14    84, -124, 84, 68, -92, -78, -124, 84,
15    98, 50, -113, 84, 98, -78, 84, 3,
16    20, -128, 67, 19
17]
18
19# 转换为无符号字节
20v5_bytes = [b & 0xFF for b in v5]
21
22flag = ''
23for i in range(len(v5_bytes)):
24    target = v5_bytes[i]
25    found = False
26    for c in range(32, 127):  # 可打印 ASCII 范围
27        if encrypt_char(c, i) == target:
28            flag += chr(c)
29            found = True
30            break
31    if not found:
32        flag += '?'
33
34print(flag)
```

flag

```
🚩palu{Fat_N0t_Flat!}
```
