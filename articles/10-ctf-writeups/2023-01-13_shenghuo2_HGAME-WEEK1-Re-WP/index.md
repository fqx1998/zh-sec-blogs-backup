---
title: HGAME WEEK1 Re WP
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/182
published_at: '2023-01-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Hugo
- FixIt
- Writeup
summary: 为什么只有re，因为别的方向懒得写了（ 也没做几题
license: 版权归原作者所有
content_hash: sha256:684bf4e16fad17de9acd90873828dfd86971d7667a55c1d2b641a8a38955a0af
---

> **原文标题**：HGAME WEEK1 Re WP
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/182>
> **发布日期**：2023-01-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-02-01，文中内容可能已过时。

为什么只有re，因为别的方向懒得写了（
也没做几题

## Reverse

### test your IDA

[![image-20230110220618973](./images/01.webp)](https://file.shenghuo2.top/typecho/202301102206153.png?size=large)

```
hgame{te5t_y0ur_IDA}
```

### easyasm

给了段汇编代码，以及加密后的密文

重点是这句

```
xor     eax, 33h
```

异或0x33

```python
print("".join([chr (i^0x33)for i in [0x5b,0x54,0x52,0x5e,0x56,0x48,0x44,0x56,0x5f,0x50,0x3,0x5e,0x56,0x6c,0x47,0x3,0x6c,0x41,0x56,0x6c,0x44,0x5c,0x41,0x2,0x57,0x12,0x4e]]))
```

不知道为什么忽然喜欢写一行了（

```
hgame{welc0me_t0_re_wor1d!}
```

### easyenc

搞了半天发现是漏了个0x00

但是我确实动调不起来

[![image-20230111164053153](./images/02.webp)](https://file.shenghuo2.top/typecho/202301111640221.png?size=large)

```
v8 = "F9060705F0FDEA01ECAC170108FA05B1EA01EE01EA17FD17EB05170607ADF0050000B0F30109FDFF04"
for i in range(len(v8),-1,-1):
    # value = v8[i:i+2]
    if i % 2 ==0:
        continue
    value = int(v8[i-1:i+1],16)
    # if
    try:
        print(chr(((~(value^0xff))+86)^0x32),end='')
    except:
        print(chr((((value))+86)^0x32),end='')
```

```
hgame{4ddit1on_is_a_rever5ible_0peration}
```

### encode

[![image-20230111105501791](./images/03.webp)](https://file.shenghuo2.top/typecho/202301111055951.png?size=large)

就是把flag每位拆成高4b和低4b

分别存储为`[i*2+1]`和`[i*2]`

还原回来就行

```
u4 = [  0x08, 0x06, 0x07, 0x06, 0x01, 0x06, 0x0D, 0x06, 0x05, 0x06, 0x0B, 0x07, 0x05, 0x06, 0x0E, 0x06, 0x03, 0x06, 0x0F, 0x06, 0x04, 0x06, 0x05, 0x06, 0x0F, 0x05, 0x09, 0x06, 0x03, 0x07, 0x0F, 0x05, 0x05, 0x06, 0x01, 0x06, 0x03, 0x07, 0x09, 0x07, 0x0F,
0x05, 0x06, 0x06, 0x0F, 0x06, 0x02, 0x07, 0x0F, 0x05, 0x01, 0x06, 0x0F, 0x05, 0x02, 0x07, 0x05, 0x06, 0x06, 0x07, 0x05, 0x06, 0x02, 0x07, 0x03, 0x07, 0x05, 0x06, 0x0F, 0x05, 0x05, 0x06, 0x0E, 0x06, 0x07, 0x06, 0x09, 0x06, 0x0E, 0x06, 0x05, 0x06, 0x05,
0x06, 0x02, 0x07, 0x0D, 0x07, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]

for i in range(50):
    print(chr(int(("{:0b}".format(~(u4[i*2+1]^0xf)&0xf))+("{:04b}".format(~(u4[i*2]^0xf)&0xf)),2)),end='')
```

```
hgame{encode_is_easy_for_a_reverse_engineer}
```

### a_cup_of_tea

tea

key

[![image-20230111160718723](./images/04.webp)](https://file.shenghuo2.top/typecho/202301111607798.png?size=large)

flag最后一段

[![image-20230111160755033](./images/05.webp)](https://file.shenghuo2.top/typecho/202301111607091.png?size=large)

[![image-20230111160821945](./images/06.webp)](https://file.shenghuo2.top/typecho/202301111608005.png?size=large)

delta=0x543210dd

++-，没给sum，是加密函数

反过来写解密函数

[![image-20230111163204876](./images/07.webp)](https://file.shenghuo2.top/typecho/202301111632934.png?size=large)

动调到最后一轮得到sum

```
import binascii
from ctypes import *
#这里没用到encrypt
def encrypt(v,k):
    v0=c_uint32(v[0])
    v1=c_uint32(v[1])
    sum1=c_uint32(0)
    delta=c_uint32(0x543210DD)
    for i in range(32):
        sum1.value+=delta
        v0.value+=((v1.value<<4)+k[0])^(v1.value+sum1.value)^((v1.value>>5)+k[1])
        v1.value+=((v0.value<<4)+k[2])^(v0.value+sum1.value)^((v0.value>>5)+k[3])
    return v0.value,v1.value

def decrypt(v,k):
    v0=c_uint32(v[0])
    v1=c_uint32(v[1])
    delta=c_uint32(0x543210DD)
    sum1=c_uint32(0x79BDE460)
    for i in range(32):
        v1.value-=((v0.value<<4)+k[2])^(v0.value+sum1.value)^((v0.value>>5)+k[3])
        v0.value-=((v1.value<<4)+k[0])^(v1.value+sum1.value)^((v1.value>>5)+k[1])
        sum1.value+=delta.value

    return hex(v0.value),hex(v1.value)
# 大小端序转换
def big_small_end_convert(data):
    result = binascii.hexlify(binascii.unhexlify(data)[::-1])
    return str(result)[2:-1:]

# 16进制转字符串
def hex_string(hexstr):

    flag = ""
    while len(hexstr):
        flag = flag + chr(int(hexstr[:2],16)%128)
        hexstr = hexstr[2:]
    return flag

# 主函数
if __name__=='__main__':
    flag = ""
    all=[0x2E63829D, 0xC14E400F, 0x9B39BFB9, 0x5A1F8B14, 0x61886DDE, 0x6565C6CF, 0x9F064F64, 0x236A43F6, 0x00007D6B]
    for i in range(4):
        a=[all[i*2],all[i*2+1]]
        k=[0x12345678, 0x23456789, 0x34567890, 0x45678901]
        res=decrypt(a,k)
        flag += big_small_end_convert(res[0][2::]) + big_small_end_convert(res[1][2::])
    print(hex_string(flag))
```

```
hgame{Tea_15_4_v3ry_h3a1thy_drlnk}
```
