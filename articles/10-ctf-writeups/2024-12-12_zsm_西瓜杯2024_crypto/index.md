---
title: 西瓜杯2024_crypto
author: zsm
blog_name: Zsm's blog
blog_url: https://www.zhuangsanmeng.xyz/
source_url: https://www.zhuangsanmeng.xyz/posts/%E8%A5%BF%E7%93%9C%E6%9D%AF2024_crypto
published_at: '2024-12-12'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- zsm
- CTF
- Crypto
- 密码学
- Web安全
- 渗透测试
- writeup
- 开发笔记
summary: 西瓜杯2024，crypto，wp
license: 版权归原作者所有
content_hash: sha256:f3e427ffe73be83b8cd55a2eef3646c16b64f5a1d0cade11a92b5a6c2d0e6642
---

> **原文标题**：西瓜杯2024_crypto
> **作者 / 博客**：zsm（[Zsm's blog](https://www.zhuangsanmeng.xyz/)）
> **原文链接**：<https://www.zhuangsanmeng.xyz/posts/%E8%A5%BF%E7%93%9C%E6%9D%AF2024_crypto>
> **发布日期**：2024-12-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

西瓜杯2024_crypto

2024-12-12

[CTF-crypto](/archive/?category=CTF-crypto)

/

 [crypto](/archive/?tag=crypto)

751 字

4 分钟

## 前言

额，好像是聚餐的时候才知道有这个比赛，打的时候已经要结束了，复现一下

## 题目

### 奇奇怪怪的条形码

能隐隐约约看出来里面是字母和数字，一个一个写出来扔到随波逐流里面梭哈就行了。

### factor

task

```
from Crypto.Util.number import *
import gmpy2
import os
from enc import flag
hint = os.urandom(36)
tmp = bytes_to_long(hint)
m = bytes_to_long(flag)
p = getPrime(512)
q = getPrime(512)
d = getPrime(400)
phi = (p-1)(q-1)
e = gmpy2.invert(d,phi)
n = pq
c = pow(m,e,n)
leak1 = p^tmp
leak2 = q^tmp
print(f”n = {n}”)
print(f”e = {e}”)
print(f”c = {c}”)
print(f”leak1 = {leak1}”)
print(f”leak2 = {leak2}”)
```

思路

我们已知leak1=p^temp,leak2=q^temp,那么p^q=leak1^leak2，那么就变成了最经典的剪枝爆破，套用脚本就可以写出来了。貌似这个n可以直接分解，也可以写出来（）

exp

```
n=
e=
c=
leak1=
leak2=

from Crypto.Util.number import*

leak=leak1^leak2
leak_bits = 512
xor = bin(leak)[2:].zfill(512)
pq = []
def pq_high_xor(p="", q=""):
   lp, lq = len(p), len(q)
   tp0 = int(p + (512-lp) * "0", 2)
   tq0 = int(q + (512-lq) * "0", 2)
   tp1 = int(p + (512-lp) * "1", 2)
   tq1 = int(q + (512-lq) * "1", 2)
   if tp0 * tq0 > n or tp1 * tq1 < n:
      return
   if lp == leak_bits:
      pq.append(tp0)
      return
   if xor[lp] == "1":
      pq_high_xor(p + "0", q + "1")
      pq_high_xor(p + "1", q + "0")
   else:
      pq_high_xor(p + "0", q + "0")
      pq_high_xor(p + "1", q + "1")
pq_high_xor()
print(pq)

p=
q=

phi=(p-1)*(q-1)
d=inverse(e,phi)
m=pow(c,d,n)
print(long_to_bytes(m))
```

### 给你d又怎样

task

```
from Crypto.Util.number import *
from gmpy2 import *
flag=“ctfshow{**}”
m=bytes_to_long(flag.encode())
e=65537
p=getPrime(128)
q=getPrime(128)
n=pq
phin=(p-1)*(q-1)
d=invert(e,phin)
c=pow(m,e,n)
print(“c=“,c)
print(“hint=“,pow(n,e,c))
print(“e=“,e)
print(“d=“,d)
```

思路

把n看作a+c,那么n**e mod c=a**e mod c，这一步就是二项式定理，展开之后后的项一定会有c，那么mod c时就会直接约去，这个时候直接去算a的大小，n就出来了

exp

```
c=
hint=
e=
d=

from Crypto.Util.number import *
phic=euler_phi(c)

dc=inverse_mod(e,phic)
a=pow(hint,dc,c)
n=int(a)+int(c)
m=power_mod(c,d,n)
print(long_to_bytes(m))
```

### 简单密码

task

```
647669776d757e83817372816e707479707c888789757c92788d84838b878d9d
```

思路

第一眼看上去像是16进制的东西，想着直接转换，没有出来，然后看了看ctfshow这个前缀，发现

```
ctfshow（hex一下）
63 74 66 73 68 6f 77
64 76 69 77 6d 75 7e 83817372816e707479707c888789757c92788d84838b878d9d
```

这个规律就出来了

exp

```
a=0x647669776d757e83817372816e707479707c888789757c92788d84838b878d9d

from Crypto.Util.number import*

cnt=1
for i in long_to_bytes(a):
   print(chr(i-cnt),end='')
   cnt=cnt+1
```

### 混合密码体系

task

```
from Crypto.Util.number import bytes_to_long,getPrime
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

# 对称加密
flag = b'ctfshow{***}' # 密文，隐藏
key = b'flag{***}' # 会话密钥，隐藏
iv = b'flag{1fake_flag}' # AES偏移向量，已知
# 对明文进行填充，使其长度符合AES加密的要求
padded_plaintext = pad(flag, AES.block_size)

# 创建AES加密对象
cipher = AES.new(key, AES.MODE_CBC, iv)

# 加密
ciphertext = cipher.encrypt(padded_plaintext)

# 加密后的文本通常是字节串，转成整数便于进行会话密钥的RSA加密
c1 = bytes_to_long(ciphertext)

print(f'c1 = {c1}')

# 非对称加密
m = bytes_to_long(key)
e = 0x10001
p = getPrime(1024)
q = getPrime(1024)
n = p * q
c = pow(m,e,n)
print(f'p = {p}')
print(f'q = {q}')
print(f'n = {n}')
print(f'c2 = {c}')
# print("hint:key需要转成字节流也就是b''")
```

思路

字多，但是不难，先把key算出来，iv偏移量已知，那么全都出来了

exp

```
c1=
c2=
p=
q=
n=
e=

from Crypto.Util.number import*

phi=(p-1)*(q-1)
d=inverse(e,phi)
key=pow(c2,d,n)

iv = b'flag{1fake_flag}'

from Crypto.Cipher import AES

cipher = AES.new(long_to_bytes(key), AES.MODE_CBC, iv)
plaintext = cipher.decrypt(long_to_bytes(c1))
print(plaintext)
```

西瓜杯2024_crypto

<https://www.zhuangsanmeng.xyz/posts/西瓜杯2024_crypto/>

作者

zsm

发布于

2024-12-12

许可协议

MIT

部分信息可能已经过时

[强网杯2024_crypto](/posts/强网杯2024_crypto/) [Basectf2024_crypto](/posts/basectf2024-crypto-wp/)

[豫ICP备2024048128号-1](https://beian.miit.gov.cn/)

NORMAL | © 2026 zsm |     main

utf-8 | astro  | [RSS](/rss/) [Atom](/atom/) [Sitemap](/sitemap-index.xml)
