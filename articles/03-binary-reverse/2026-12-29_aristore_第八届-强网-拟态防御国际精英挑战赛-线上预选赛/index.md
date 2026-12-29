---
title: 第八届“强网”拟态防御国际精英挑战赛-线上预选赛
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/QiangwangMimicQuals2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 第八届“强网”拟态防御国际精英挑战赛线上预选赛的Misc题通过GitHub信息泄露、commit历史爆破恢复删除的私人仓库，逆向自定义AES加密算法完成解密；低空经济网络安全题分析MAVLink v1协议流量，按序列号提取隐藏flag。
license: 版权归原作者所有
content_hash: sha256:ba1e3652d1c0725dd01f8751c2cf0b1267cf445cebe862542d4652127e104f58
---

> **原文标题**：第八届“强网”拟态防御国际精英挑战赛-线上预选赛
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/QiangwangMimicQuals2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Misc

## Ciallo_Encrypt

### Challenge

> 我的第一个项目终于上线了，上线前我加密了一个小秘密，应该不会被发现吧……
> My first project has finally gone live. Before going live, I encrypted a little secret that shouldn’t have been discovered, right

Hint:

> admin账号邮箱为qq邮箱。(数字@qq.com)例子：[12345@qq.com](mailto:12345@qq.com) The email for the admin account is a QQ email (<number>@qq.com) Example: [12345@qq.com](mailto:12345@qq.com)

### Solution

首先在日志（`/logs`）发现部分代码在远程仓库，`5qC45b+D5Luj56CB5oiR5bey5bCG5YW25pS+6L+b5LqGZm9ya+eahOengeS6uuS7k+W6k+mHjA==` base64解码得到 `核心代码我已将其放进了fork的私人仓库里`

![QiangwangMimicQuals2025-1](./images/01.webp)

因此直接搜索页面底部的 `Yu2ul0ver` 发现项目 <https://github.com/Yu2ul0ver/Ciallo_Encrypt0r>

![QiangwangMimicQuals2025-2](./images/02.webp)

查看 commit 记录发现后台的账号密码是 `email:md5(Ciallo_Encrypt0r)`

![QiangwangMimicQuals2025-3](./images/03.webp)

md5(Ciallo_Encrypt0r) = f42e16b836b22e83fd3818b603c75dc6这点不必多说

账号的获取方式是非预期解法：

首先在公告看到账号是qq邮箱：

![QiangwangMimicQuals2025-4](./images/04.webp)

接着在之前找到的 commit 记录可以发现是 Uh5ih2 提交的，这个id很眼熟，在两周前刚结束的 `2025年“羊城杯”网络安全大赛` 的题目 `你也是旮旯给木大师？` 中见到过，这题是一道内存取证题，且出题人当时开着 QQ

巧的是我还没删除当时的内存镜像，因此打开当时题目的镜像搜索 `@qq.com`

![QiangwangMimicQuals2025-5](./images/05.webp)

这里找到的 `3517508570@qq.com` 就是登录邮箱

预期解法是在 [想请教师傅点问题 · Issue #1 · Yu2ul0ver/Ciallo_Encrypt0r](https://github.com/Yu2ul0ver/Ciallo_Encrypt0r/issues/1) 找到 QQ 号 3517508570

登录后台在最早的一条记录找到密文

![QiangwangMimicQuals2025-6](./images/06.webp)

sql

```sql
1Ci@110一(2・ω<)⌒★ Cia11o～(∠°ω<)⌒★ Cial10一(2・ω<)⌒★ Cia1lo～(2・ω<)⌒★ Ciallo一(∠・w<)⌒★ Cial10～(∠・ω<)⌒★ Cial10～(∠°ω<)⌒★ Ci@110～(2・ω<)⌒★ Cia110一(∠・ω<)⌒★ Cia11o～(2・ω<)⌒★ Ciall0一(∠・w<)⌒★ Cia110～(2・ω<)⌒★ Ciallo一(2・ω<)⌒★ Cia11o～(2・ω<)⌒★ Ci@110一(∠°ω<)⌒★ Ci@1lo一(∠・w<)⌒★ Cia110一(∠°ω<)⌒★ Cia11o～(2・ω<)⌒★ Cia1lo一(∠・w<)⌒★ Cia1lo一(∠・ω<)⌒★ Ciallo～(∠°ω<)⌒★ Cial10一(∠・ω<)⌒★ Ciallo～(∠・w<)⌒★ Cial10一(2・ω<)⌒★ Cial10～(2・ω<)⌒★ Cia1lo～(2・ω<)⌒★ Ciall0～(∠・ω<)⌒★ Cial10一(∠・w<)⌒★ Ci@110～(∠・ω<)⌒★ Cia110～(2・ω<)⌒★ Cia1l0～(∠・ω<)⌒★ Ciall0～(∠・ω<)⌒★ Ciallo～(∠・w<)⌒★ Cial10一(∠・ω<)⌒★ Ciallo一(∠°ω<)⌒★ Cia1l0～(∠・w<)⌒★ Cia110～(∠°ω<)⌒★ Ci@110～(2・ω<)⌒★ Cial10一(∠・w<)⌒★ Ciall0一(∠・ω<)⌒★ Cia1l0一(∠・ω<)⌒★ Cial10～(∠°ω<)⌒★ Ci@110一(∠・ω<)⌒★ Cia1lo一(∠・ω<)⌒★ Ci@1lo～(∠・w<)⌒★ Cia11o～(∠・ω<)⌒★ Cia1lo一(∠・ω<)⌒★ Ciallo～(2・ω<)⌒★ Ciallo～(2・ω<)⌒★ Cial10～(2・ω<)⌒★ Cia1l0一(∠・ω<)⌒★ Cia1lo一(∠・w<)⌒★ Ciallo～(∠°ω<)⌒★ Cia1l0一(∠・ω<)⌒★ Cia11o～(2・ω<)⌒★ Ci@1lo～(∠・w<)⌒★ Cial1o～(∠°ω<)⌒★ Cia110～(2・ω<)⌒★ Cial10～(∠°ω<)⌒★ Ciall0一(∠°ω<)⌒★ Cial10一(∠°ω<)⌒★ Cia110一(∠・ω<)⌒★ Cia110一(∠・w<)⌒★ Cia1l0一(2・ω<)⌒★
```

时间（北京时间）：2025-10-17 22:27:17

在前面找到的仓库中发现加密函数是这样导入的：

python

```python
1from encrypt import ciallo_encrypt
```

然而搜遍了整个仓库都没找到这个库，此时想起前面base64解码得到的 `核心代码我已将其放进了fork的私人仓库里`

根据 ThTsOd 师傅找到的文章 <https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&mid=2650927888&idx=3&sn=68fcbe5bc86381f18d171c3aa0fa16f1> 了解到可以通过爆破 Commit Hash 访问已删除 fork 存储库的数据，编写脚本进行爆破（修改自 ThTsOd 师傅提供的脚本），考虑到耗时过长，我们平均分成四份进行爆破，最终在最后一份里爆破得到结果，以下是当时的爆破代码：

python

```python
1import requests
2from multiprocessing import Pool
3from tqdm import tqdm
4import time
5import random
6
7RETRY_COUNT = 0x10
8
9def process_url(current):
10    retry = 0
11    while(retry < RETRY_COUNT):
12        try:
13            url = "https://github.com/Yu2ul0ver/Ciallo_Encrypt0r/commit/%04x" % current
14            result = requests.get(url)
15
16            if result.status_code == 429:
17                print(" %04x" % current, "SLOW DOWN! Rate limited.")
18                time.sleep(random.randint(10, 30))
19                # 不抛出异常，让循环继续重试
20            elif result.status_code != 404:
21                print(f" Found: {url} Status: {result.status_code}")
22                # 找到非404状态码，成功，跳出重试循环
23                break
24            else:
25                # 状态码是404，说明不存在，也算成功处理，跳出重试循环
26                break
27        except requests.exceptions.RequestException as e:
28            # print("%04x"%current,"Err",e)
29            retry += 1
30            time.sleep(1) # 网络错误时稍等一下再重试
31
32    if retry >= RETRY_COUNT:
33        print(" %04x" % current, "FAILED after multiple retries.")
34
35    return 0
36
37if __name__ == '__main__':
38    num_processes = 8
39
40    # 定义爆破的起始和结束范围
41    start_range = 0xc000  # 最后四分之一的起始点
42    end_range = 0x10000   # 结束点 (不包含)
43
44    # 计算需要处理的总数，用于进度条
45    total_to_process = end_range - start_range
46
47    print(f"Starting brute-force from {start_range:04x} to {end_range-1:04x}...")
48
49    try:
50        # 创建进程池
51        with Pool(processes=num_processes) as pool:
52            # 创建tqdm进度条
53            with tqdm(total=total_to_process, desc="Processing Commits") as pbar:
54                # 使用 imap_unordered 可以一边处理一边更新进度条，效率更高
55                # 将 range() 修改为我们定义的起始和结束范围
56                for _ in pool.imap_unordered(process_url, range(start_range, end_range)):
57                    pbar.update(1)
58
59    except KeyboardInterrupt:
60        print("\nUser interrupted, shutting down...")
61    finally:
62        print("\nProcess finished.")
```

![QiangwangMimicQuals2025-7](./images/07.webp)

爆破得到的结果：<https://github.com/Yu2ul0ver/Ciallo_Encrypt0r/commit/e58e>

赛后找到了这篇 blog [CFOR Exploit - Recovering Deleted and Private Github Commits](https://blog.sorcery.ie/posts/cfor_exploit/)，进而发现了这个 exp [SorceryIE/cfor_exploit: Exploit script for the CFOR vulnerability using Github’s GraphQL API](https://github.com/SorceryIE/cfor_exploit)

得到 encrypt.py：

python

```python
1from Crypto.Cipher import AES
2from Crypto.Util.Padding import pad
3import hashlib
4import base64
5
6def ciallo_encrypt(input,ts_str):
7    key = hashlib.md5(ts_str.encode()).digest()
8
9    cipher = AES.new(key, AES.MODE_ECB)
10    ciphertext = cipher.encrypt(pad(input.encode(), AES.block_size))
11
12    enc_b64 = base64.b64encode(ciphertext).decode()
13
14    utf8_bytes = enc_b64.encode("utf-8")
15
16    binary = ''.join(format(b, '08b') for b in utf8_bytes)
17    sum = ''
18
19    data = [binary[i:i + 8] for i in range(0, len(binary), 8)]
20
21    # 核心变换
22    for i in range(0, len(data)):
23        cia = 'Ciallo～(∠・ω<)⌒★'
24        if data[i][0] == '0':
25            cia = cia
26        else:
27            cia = cia[:1] + '1' + cia[2:]
28
29        if data[i][1] == '0':
30            cia = cia[:2] + '@' + cia[3:]
31        else:
32            cia = cia
33
34        if data[i][2] == '0':
35            cia = cia
36        elif data[i][2] == '1':
37            cia = cia[:3] + '1' + cia[4:]
38
39        if data[i][3] == '0':
40            cia = cia
41        elif data[i][3] == '1':
42            cia = cia[:4] + '1' + cia[5:]
43
44        if data[i][4] == '0':
45            cia = cia[:5] + '0' + cia[6:]
46        elif data[i][4] == '1':
47            cia = cia
48
49        if data[i][5] == '0':
50            cia = cia
51        elif data[i][5] == '1':
52            cia = cia[:6] + '一' + cia[7:]
53
54        if data[i][6:8] == '00':
55            cia = cia[:9] + '°' + cia[10:]
56        elif data[i][6:8] == '01':
57            cia = cia
58        elif data[i][6:8] == '10':
59            cia = cia[:8] + '2' + cia[9:]
60        elif data[i][6:8] == '11':
61            cia = cia[:10] + 'w' + cia[11:]
62
63        sum += cia + ' '
64
65    return sum
```

根据加密函数编写解密脚本即可：

python

```python
1from Crypto.Cipher import AES
2from Crypto.Util.Padding import unpad, pad # pad is included for the original function
3import hashlib
4import base64
5import datetime
6
7def ciallo_decrypt(encrypted_ciallo, ts_str):
8    """
9    Decrypts the 'Ciallo' encoded string back to the original text.
10
11    :param encrypted_ciallo: The output string from ciallo_encrypt.
12    :param ts_str: The same timestamp string used for encryption.
13    :return: The original decrypted string.
14    """
15    # 步骤 1 & 2: 解析 "Ciallo" 字符串并逆向推导为二进制字符串
16    cia_parts = encrypted_ciallo.split(' ')
17    binary_string = ''
18
19    for cia in cia_parts:
20        if not cia: continue # Skip empty strings if there are double spaces
21
22        bits = [''] * 8
23
24        # 逆向推导每一位
25        # Bit 0
26        bits[0] = '1' if cia[1] == '1' else '0'
27        # Bit 1
28        bits[1] = '0' if cia[2] == '@' else '1'
29        # Bit 2
30        bits[2] = '1' if cia[3] == '1' else '0'
31        # Bit 3
32        bits[3] = '1' if cia[4] == '1' else '0'
33        # Bit 4
34        bits[4] = '0' if cia[5] == '0' else '1'
35        # Bit 5
36        bits[5] = '1' if cia[6] == '一' else '0'
37
38        # Bits 6, 7 (这是一个互斥的条件)
39        if cia[9] == '°':
40            bits[6:8] = ['0', '0']
41        elif cia[8] == '2':
42            bits[6:8] = ['1', '0']
43        elif cia[10] == 'w':
44            bits[6:8] = ['1', '1']
45        else: # 默认情况
46            bits[6:8] = ['0', '1']
47
48        binary_string += ''.join(bits)
49
50    # 步骤 3: 二进制 -> 字节
51    utf8_bytes = bytes([int(binary_string[i:i + 8], 2) for i in range(0, len(binary_string), 8)])
52
53    # 步骤 4: UTF-8 解码 -> Base64 字符串
54    enc_b64 = utf8_bytes.decode('utf-8')
55
56    # 步骤 5: Base64 解码 -> AES 密文
57    ciphertext = base64.b64decode(enc_b64)
58
59    # 步骤 6: AES 解密
60    key = hashlib.md5(ts_str.encode()).digest()
61    cipher = AES.new(key, AES.MODE_ECB)
62    decrypted_padded_bytes = cipher.decrypt(ciphertext)
63
64    # 步骤 7: 去除填充 (Unpad)
65    try:
66        original_bytes = unpad(decrypted_padded_bytes, AES.block_size)
67    except ValueError as e:
68        raise ValueError(f"Unpadding failed. The key (from ts_str) or ciphertext may be incorrect. Error: {e}")
69
70    # 步骤 8: 字节 -> 最终字符串
71    original_text = original_bytes.decode('utf-8')
72
73    return original_text
74
75if __name__ == "__main__":
76    time_str = "2025-10-17 22:27:17"
77    dt_object = datetime.datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
78    timestamp = str(int(dt_object.timestamp()))
79
80    encrypted_data = "Ci@110一(2・ω<)⌒★ Cia11o～(∠°ω<)⌒★ Cial10一(2・ω<)⌒★ Cia1lo～(2・ω<)⌒★ Ciallo一(∠・w<)⌒★ Cial10～(∠・ω<)⌒★ Cial10～(∠°ω<)⌒★ Ci@110～(2・ω<)⌒★ Cia110一(∠・ω<)⌒★ Cia11o～(2・ω<)⌒★ Ciall0一(∠・w<)⌒★ Cia110～(2・ω<)⌒★ Ciallo一(2・ω<)⌒★ Cia11o～(2・ω<)⌒★ Ci@110一(∠°ω<)⌒★ Ci@1lo一(∠・w<)⌒★ Cia110一(∠°ω<)⌒★ Cia11o～(2・ω<)⌒★ Cia1lo一(∠・w<)⌒★ Cia1lo一(∠・ω<)⌒★ Ciallo～(∠°ω<)⌒★ Cial10一(∠・ω<)⌒★ Ciallo～(∠・w<)⌒★ Cial10一(2・ω<)⌒★ Cial10～(2・ω<)⌒★ Cia1lo～(2・ω<)⌒★ Ciall0～(∠・ω<)⌒★ Cial10一(∠・w<)⌒★ Ci@110～(∠・ω<)⌒★ Cia110～(2・ω<)⌒★ Cia1l0～(∠・ω<)⌒★ Ciall0～(∠・ω<)⌒★ Ciallo～(∠・w<)⌒★ Cial10一(∠・ω<)⌒★ Ciallo一(∠°ω<)⌒★ Cia1l0～(∠・w<)⌒★ Cia110～(∠°ω<)⌒★ Ci@110～(2・ω<)⌒★ Cial10一(∠・w<)⌒★ Ciall0一(∠・ω<)⌒★ Cia1l0一(∠・ω<)⌒★ Cial10～(∠°ω<)⌒★ Ci@110一(∠・ω<)⌒★ Cia1lo一(∠・ω<)⌒★ Ci@1lo～(∠・w<)⌒★ Cia11o～(∠・ω<)⌒★ Cia1lo一(∠・ω<)⌒★ Ciallo～(2・ω<)⌒★ Ciallo～(2・ω<)⌒★ Cial10～(2・ω<)⌒★ Cia1l0一(∠・ω<)⌒★ Cia1lo一(∠・w<)⌒★ Ciallo～(∠°ω<)⌒★ Cia1l0一(∠・ω<)⌒★ Cia11o～(2・ω<)⌒★ Ci@1lo～(∠・w<)⌒★ Cial1o～(∠°ω<)⌒★ Cia110～(2・ω<)⌒★ Cial10～(∠°ω<)⌒★ Ciall0一(∠°ω<)⌒★ Cial10一(∠°ω<)⌒★ Cia110一(∠・ω<)⌒★ Cia110一(∠・w<)⌒★ Cia1l0一(2・ω<)⌒★ "
81
82    decrypted_data = ciallo_decrypt(encrypted_data, timestamp)
83
84    print(decrypted_data)
```

### FLAG

flag

```
🚩flag{9f08699d-1b6c-471e-9ed0-86dbf3ee8074}
```

# 低空经济网络安全

## The Hidden Link

### Challenge

> 我们截获了一个名为“MAV1”的恐怖组织发出的无人机遥测下行数据。`capture.pcap`中的数据流量看起来很正常，是吗？
> We’ve intercepted a drone’s telemetry downlink from a terrorist group called “MAV1”. The traffic in `capture.pcap` appears to be normal, or is it?

### Solution

根据流量特征，结合题目描述 “MAV1” 不难发现该流量为 MAVLink v1 协议通信

`MAVLink v1` 消息结构是：

`[FE (Start)]` `[Len]` `[Seq]` `[SysID]` `[CompID]` `[MsgID]` `[Payload...]` `[Checksum (2 bytes)]`

直接搜索字符串 “flag”

![QiangwangMimicQuals2025-8](./images/08.webp)

不难发现flag由 `[SysID]`  `[CompID]`  `[MsgID]` `[Payload]`组成，发现此时的序列号 `[Seq]` 为 00，自然而然想看 01 是什么样的，因此搜索十六进制 `fe0401`（`fe` 是固定的起始符，`04` 是固定的长度，`01` 就是序列号）：

![QiangwangMimicQuals2025-9](./images/09.webp)

发现 `{dr0`，符合前面的猜想，因此以此类推继续搜索后面的序列号，也就是继续搜索十六进制 `fe0402`，`fe0403`，`fe0404`…

最后全部连起来就能得到 flag 了

### FLAG

flag

```
🚩flag{dr0n3_fl1ght_c0ntr0ll3r_h4ck3d}
```
