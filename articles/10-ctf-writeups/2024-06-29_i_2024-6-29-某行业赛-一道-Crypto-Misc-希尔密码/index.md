---
title: 2024.6.29 某行业赛 一道 Crypto+Misc 希尔密码
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/06/2024629-hys2
published_at: '2024-06-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- math
- crypto
summary: Hill Cipher(不知道题目叫什么名字) 下载题目附件后打开看到 拖到 010 Editor 提示报错，注意到文件末尾存在字符串，且为三的倍数 同时结合图片名为 hill.png 以及图片中数字的排列，推导可能是 Hill
  Cipher
license: 版权归原作者所有
content_hash: sha256:d9ee544eaa7f81d59b1a1152ab3e9f7c0601375239b5df7ea10d484443fbc9fc
---

> **原文标题**：2024.6.29 某行业赛 一道 Crypto+Misc 希尔密码
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/06/2024629-hys2>
> **发布日期**：2024-06-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

June 29, 2024

[#math](/tags/math/)
[#crypto](/tags/crypto/)

3 min read

目录

## Hill Cipher(不知道题目叫什么名字)

下载题目附件后打开看到

![](./images/01.webp)

拖到 010 Editor 提示报错，注意到文件末尾存在字符串，且为三的倍数

同时结合图片名为 hill.png 以及图片中数字的排列，推导可能是 Hill Cipher

### Exploit

> SageMath’s Code

```
# https://doc.sagemath.org/html/en/reference/cryptography/sage/crypto/classical.html#sage.crypto.classical.HillCryptosystem
from sage.all import *

cryptoflag = 'CLYCOEXMAYHD'

# row major
enc_key = Matrix([
    [
        2,4,5
    ],
    [
        9,2,1
    ],
    [
        3,17,7
    ]
])

# transpose
enc_key = enc_key.transpose()

S = AlphabeticStrings()
H = HillCryptosystem(S, 3)
R = IntegerModRing(26)
M = MatrixSpace(R, 3, 3)
A = M(enc_key)
e = H(A)
# enc = e(S("LAMAISONBLANCHE"))
# print(enc)
# print(type(enc))

print(H.deciphering(A, S(cryptoflag)))
```

### Output:

```shell
THISISHILLOK
```

[#math](/tags/math/)
[#crypto](/tags/crypto/)

### Similar articles:

- [2024.6.28 某(农信?)行业赛 Crypto 与 Misc](/2024/06/nx-2024-begin/)
- [熊猫杯初赛与决赛 Crypto WriteUp](/2024/06/pandacup-2024/)
- [一些入门的常见的 CTF Crypto 题型[2]](/2024/06/ctf-beginner-crypto2/)
- [一些入门的常见的 CTF Crypto 题型[1]](/2024/06/ctf-beginner-crypto1/)
- [CryptoCTF 2024 部分WriteUp](/2024/06/crypto-ctf2024-wp/)
