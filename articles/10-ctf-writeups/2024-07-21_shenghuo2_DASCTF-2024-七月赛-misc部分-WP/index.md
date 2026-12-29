---
title: DASCTF 2024 七月赛 misc部分 WP
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/fbf2f07
published_at: '2024-07-21'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- misc
summary: DASCTF 2024暑期挑战赛｜为热爱，并肩作战
license: 版权归原作者所有
content_hash: sha256:ccfde0613522e89e57d06e5ac05a0a5e9b6afecdc97b0129bd3637d441215722
---

> **原文标题**：DASCTF 2024 七月赛 misc部分 WP
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/fbf2f07>
> **发布日期**：2024-07-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2024-08-20，文中内容可能已过时。

DASCTF 2024暑期挑战赛｜为热爱，并肩作战

## png_master

### 第一部分

文件尾解base64

```
Congratulations on finding the first paragraph of flag, but the understanding of png is just beginning.
flag1:DASCTF{2fd9e9ff-e27
```

### 第二部分

仔细看图片，可以发现

[![img](./images/01.webp)](https://file.shenghuo2.top/typecho/202407210110973.png?size=large)

每4个像素一组，有一组是A通道比较明显的

拆成四个图片再读取也行，直接上stegsolve读取也行

[![flag._0](./images/02.webp)](https://file.shenghuo2.top/typecho/202407210111927.png?size=large)

拆开是这个样子

[![img](./images/03.webp)](https://file.shenghuo2.top/typecho/202407210112501.png?size=large)

或者写用脚本读取

```
from PIL import Image
import numpy as np

def get_alpha_channel_integers(image_path):
    img = Image.open(image_path)
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
    alpha_channel = np.array(img)[:, :, 3]

    alpha_channel_integers = alpha_channel.flatten()

    return alpha_channel_integers

image_path = 'flag.png'
red_channel_binary = get_alpha_channel_integers(image_path)

print("".join([ chr(i) for i in red_channel_binary[:100] if i < 128]))

#d-5405-c5f5-
```

### 第三部分

zsteg会提示png最后有额外块

789c也是zlib的标志头

```python
from PIL import Image
image = Image.open('flag.png')
image.save('copy.png')
```

读取再保存，可以发现最后的块没有了，说明这个块确实不正常

[![img](./images/04.webp)](https://file.shenghuo2.top/typecho/202407210110151.png?size=large)

把这个块拿来当成另一个图片处理

补文件头，文件尾，

```
89 50 4E 47 0D 0A 1A 0A 00 00 00 0D 49 48 44 52
00 00 08 7A 00 00 04 38 08 06 00 00 00 7C 45 29
D5 00 00 0D 42 49 44 41 54
```

这一整个IDAT块，包括crc都弄过来

因为图片的crc未知

进行宽高的爆破，结果是500x500

[![500X500_2_3_8](./images/05.png)](https://file.shenghuo2.top/typecho/202407210118944.png?size=large)

```python
DASCTF{2fd9e9ff-e27d-5405-c5f5-a19131f86216}
```

## EZ_zip

手工修复flag_xxxxxxxxx.zip，010可以发现comment段被截断了

参照着DirEntry改动record段

改deFileNameLength为7，再把COMPTYPE deCompression改成COMP_DEFLATE (8)

> （实测改成0会crc错误）（从压缩率来推断也不是0）

[![img](./images/06.webp)](https://file.shenghuo2.top/typecho/202407210120177.png?size=large)

> Comment：just a byte

然后根据comment提示，用字节形式的密码来爆破

python测了半天没成功，用hashcat验证一下猜想

```shell
hashcat -m 13600 -a 3 -i --increment-min=1 --increment-max=4 hash1.txt ?b?b?b?b
```

[![img](./images/07.webp)](https://file.shenghuo2.top/typecho/202407210120126.png?size=large)

确实是byte形式的密码

再去尝试写脚本

```
import io
import pyzipper

def ex(z, p):
    try:
        with pyzipper.AESZipFile(z) as f:
            f.pwd = bytes.fromhex(p)
            mf = {i.filename: io.BytesIO(f.read(i.filename)) for i in f.infolist()}
            print(f"Pwd: {p}")
            return mf
    except:
        return None

bf = lambda mf: next((ef for n, d in list(mf.items()) if n.endswith('.zip') for p in (f'{j:02x}' for j in range(256)) if (ef := ex(d, p))), {})

zip_file = '320.zip'
with open(zip_file, 'rb') as f:
    d = io.BytesIO(f.read())
    mf = next((mf for p in (f'{j:02x}' for j in range(256)) if (mf := ex(d, p))), None)
    while mf:
        if 'AES-ECB.txt' in mf:
            [print(f"Saved: {n}") or open(n, 'wb').write(d.getbuffer()) for n, d in mf.items()]
            break
        mf = bf(mf)
```

用bytesIO把zip存到memory，减少硬盘IO导致的解压时长

```shell
python3 exp2.py  114.60s user 8.28s system 51% cpu 3:59.28 total
```

```shell
python3 exp4.py  34.97s user 0.03s system 99% cpu 35.010 total
```

快了7倍

（去掉print还能快一点）

运行320轮

```
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Pwd: 11
Pwd: bb
Pwd: 99
Pwd: 58
Pwd: 0c
Pwd: 61
Pwd: 3a
Pwd: 87
Pwd: c5
Pwd: 4e
Pwd: 12
Pwd: 48
Pwd: 0a
Pwd: a7
Pwd: ff
Pwd: 8c
Pwd: 79
Pwd: 8f
Pwd: 71
Pwd: ad
Pwd: 28
Pwd: 0f
Pwd: 6b
Pwd: a6
Pwd: 9d
Pwd: 4a
Pwd: 44
Pwd: 25
Pwd: 22
Pwd: 5e
Pwd: 4e
Pwd: c6
Saved: AES-ECB.txt
```

得到AES-ECB.txt

```
64ZpNmbv2Hg4Jj9bH8Kv6D3OBliD9hgyI3vZWfMDJs2TcEwVnBmH/zkBtPBE3g8e

the key may be on your journey？
```

再返回去处理输出的key

```
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
```

一共640个字符的hex，可以发现每64一组就刚好，而且每组一样

```
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
```

经测试，从0到320为正确方向

所以AES key为

```
c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11
```

[![img](./images/08.webp)](https://file.shenghuo2.top/typecho/202407210120135.png?size=large)

or

```
from Crypto.Cipher import AES
from base64 import b64decode
key = bytes.fromhex('c64e5e2225444a9da66b0f28ad718f798cffa70a48124ec5873a610c5899bb11')
c = b64decode(b"64ZpNmbv2Hg4Jj9bH8Kv6D3OBliD9hgyI3vZWfMDJs2TcEwVnBmH/zkBtPBE3g8e")
cipher = AES.new(key,mode=AES.MODE_ECB)

print(cipher.decrypt(c).decode())
```

```
DASCTF{514755c6-8280-463c-8378-a29702fc88df}
```
