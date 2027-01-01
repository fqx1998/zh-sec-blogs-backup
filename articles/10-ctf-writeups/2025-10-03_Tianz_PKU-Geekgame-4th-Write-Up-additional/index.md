---
title: PKU Geekgame 4th Write Up(additional)
author: Tianz
blog_name: Tianz's Blog
blog_url: https://gendo.dpdns.org/
source_url: https://gendo.dpdns.org/PKU-Geekgame-4th-Write-Up-additional
published_at: '2025-10-03'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
summary: 此处存放未解出题以及对应wp和具体知识点 Algorithm打破复杂度卡SPFA构造便宜的纵边（1），变换横边的长度（100 ± 3*i），导致SPFA会不断松弛这两个边，通过这个棋盘图卡SPFA卡Dinic构造完全二部图同时构造无穷大路径连接二部图（插
  gadget） 鉴定网络热门烂梗异或和打乱顺序都是可逆的，考察D...
license: 版权归原作者所有
content_hash: sha256:13440adc771c5a2016a55b28cc2e03603d71ee72a1a00c0a29300305314c8859
---

> **原文标题**：PKU Geekgame 4th Write Up(additional)
> **作者 / 博客**：Tianz（[Tianz's Blog](https://gendo.dpdns.org/)）
> **原文链接**：<https://gendo.dpdns.org/PKU-Geekgame-4th-Write-Up-additional>
> **发布日期**：2025-10-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

此处存放未解出题以及对应wp和具体知识点

# Algorithm

## 打破复杂度

卡SPFA
构造便宜的纵边（1），变换横边的长度（100 ± 3*i），导致SPFA会不断松弛这两个边，通过这个棋盘图卡SPFA
卡Dinic
构造完全二部图
同时构造无穷大路径连接二部图（插 gadget）

![alt text](https://gendo.dpdns.org/v2-94c22382bcb47040873e3f9928b5d7b9_1440w.webp)

## 鉴定网络热门烂梗

异或和打乱顺序都是可逆的，考察Datalab
要求`average_bit_count(prefix) < 2.5`和特定字符
gzip 的编码方式LZ77 压缩把重复出现的字节+Huffman 编码产生最终结果
而LZ77 仅在输入包含三个字节以上的重复子串时才起作用
所以可以通过构造避免LZ77 的出现
剩下 Huffman 树，它可以是预先定义的 Fixed huffman code（blocktype == 1），也可以是随数据变化的 Dynamic huffman code（blocktype == 2）
但ASCII码也就6-7bits，Fixed Huffman Code 需要8bits，可以假定是Dynamic的
同时gzip的Huffman具体表示方法仅记录了树上每个字符的长度,如Fixed Huffman code如下

```
static_huffman_bootstrap = [(0, 8), (144, 9), (256, 7), (280, 8), (288, -1)]
```

256为EOF
可以直接构造000000-111110这 63 个字符，避免三个字节以上的重复子串，EOF，较短的输入以避免其他的Huffman树编码
Flag1 就是在前256构造popcount为0，1，2的字符（使得$popcount_{average}*6/8<2.5$）,为0有1个，为1有6个，为2有15个共22个，重复15遍，$15*22*6/8$ 差不多256，平均 popcount 为 $(0*1 + 1*6 + 2*15)/22/6*8 == 2.18$,剩下41个重复15次配平。
Flag2 类似，但开头要对齐比特边界，后面就是正常的目标字节串 → 二进制 → 6bit 切片 → 符号序列补齐频率 保证 Huffman 树稳定→加上 shuffle+XOR 逆操作 生成payload
png 也是用的 deflate 算法，那么就可以构造[一个图片](https://www.idontplaydarts.com/2012/06/encoding-web-shells-in-png-idat-chunks/)，使得它编码成 png 之后会变成一段 webshell（可以用来出毒瘤套娃 web 题） mark一下

## 随机数生成器

Flag1：srand的参数是32位整数，暴力枚举
Flag2：Python随机数是用MT19937生成其更新算法

```
内部状态数组 state[624]
     ↓  (twist)
新的状态
     ↓  (extract)
取一个 state[i]
     ↓  (tempering)
输出随机数
```

其中twist实现如下

```c
y = (state[i] & 0x80000000) + (state[(i+1) % 624] & 0x7fffffff);
state[i] = state[(i + 397) % 624] ^ (y >> 1);
if (y % 2 != 0)  // y的最低位为1
    state[i] ^= 0x9908B0DF;
```

新的 state[i] 取决于旧状态的 state[i]、state[i+1]、state[i+397]
通过取模运算知道一个块（32 bit）的值只与它之前第 624、623、227 个块有关
而tempering操作为

```c
y = state[i];
y ^= (y >> 11);
y ^= (y << 7)  & 0x9D2C5680;
y ^= (y << 15) & 0xEFC60000;
y ^= (y >> 18);
return y;
```

其对应的untempering操作为

```python
def untempering(y):
    y ^= (y >> 18)
    y ^= (y << 15) & 0xefc60000
    y ^= ((y <<  7) & 0x9d2c5680) ^ ((y << 14) & 0x94284000) ^ ((y << 21) & 0x14200000) ^ ((y << 28) & 0x10000000)
    y ^= (y >> 11) ^ (y >> 22)
    return y
```

枚举这3个块就行了
Flag3：Go 随机数生成算法[源码](https://github.com/golang/go/blob/master/src/math/rand/rng.go)
其第一步为

```go
var (
    tap  = 273
    feed = 607
    vec  [607]uint64
)

func next() uint64 {
    // 加法取模 2^64（即舍弃进位）
    x := vec[(feed+607-tap)%607] + vec[feed]
    x &= (1<<64 - 1)
    vec[feed] = x

    feed = (feed + 1) % 607
    tap = (tap + 1) % 607

    return x
}
```

然后生成int63

```go
func (r *rngSource) Int63() int64 {
    x := r.next()
    // 把最高位异或到最低位，得到 63 位结果
    return int64(x>>1 ^ x&1)
}
```

Uint32() 就直接取上面的 Int63() 的高 32 位

```go
func (r *rngSource) Uint32() uint32 {
    return uint32(r.Int63() >> 31)
}
```

有random[i-273]+random[i-607]-random[i]为0、-1、2^32、2^32-1之一即random[i] = (random[i-273] + random[i-607] + c) mod 2^32
可列出flag[(i-273)%n]+flag[(i-607)%n]-flag[i%n]的方程组解出flag
n为flag_len,可枚举得出。

## 神秘计算器

Flag1：费马素数`0**((2**n-2)%n+0**((n-341)**2)))`,排除伪素数341
Flag2：Pell通项$P_n=\frac{\left(1+\sqrt2\right)^n-\left(1-\sqrt2\right)^n}{2\sqrt2}$,$(1-\sqrt2)^n$趋向于0，可省略为`((((1+2**(1/2))**(n-1))/2**(3/2)+1/2)//1`
Flag3:生成函数，pell数生成函数为$\frac{x}{1-2x-x^2}$,即可构造(2**(1000*n))//(2**2000-2**1001-1)%(2**1000)

## 不经意的逆转

RSA题,由中国剩余定理$(p+q)^d\equiv p^d+q^d\pmod n$
取$v=x_1$
$$v_0\equiv (x_1-x_0)^d+(p+q)^d+f \pmod n$$
$$v_1\equiv 0^d+(p-q)^d+f \equiv (p-q)^d+f \pmod n$$
消去f，$v_0-v_1 \equiv (x_1-x_0)^d+2q^d \pmod n$,$(v_0-v_1)^e \equiv (x_1-x_0)^{de} \equiv x_1-x_0 \pmod q$,即$q=gcd(n,(v_0-v_1)^e-(x_1-x_0))
