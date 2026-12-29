---
title: Pairing与2024 XCTF Final的Cu2ve
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/Cu2ve-Pairing
published_at: '2024-06-28'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
- writeup
summary: 做了今年的XCTF Final的Cu2ve，现学了ECC的Pairing方法.
license: 版权归原作者所有
content_hash: sha256:c8fe60f06d79f68c9e1edd071830c29bca80a5c1e9296a75aea8f245877f9c61
---

> **原文标题**：Pairing与2024 XCTF Final的Cu2ve
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/Cu2ve-Pairing>
> **发布日期**：2024-06-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

和S1uM4i打了今年的XCTF Final，首先恭喜S1uM4i获得了季军，师傅们太强了，被狠狠地带飞了

我做了其中的Cu2ve，理论上这题需要用Pairing的方法去解，但这题有一种非预期的解法，所以比赛的时候就偷鸡了

赛后复现了一下预期的解法，学到了挺多的东西，于是在这里记录一下

以下内容在S1uM4i的WP中有简版，虽然WP好像没发。。。发了再补链接

# Cu2ve

首先看题目：<Cu2ve.zip>

题目分为两部分，在`task.sage`中需要解决一个椭圆曲线上的DDH问题，然后获得`utils.py`中`prp`的每次的`next`输出，根据这些输出解出初始的`state`，最后使用`state`获得密钥，做一次OTP的解密得`flag`

## prp与解密

`prp`的部分会相对简单一点，所以先看`prp`的部分，其中的`next`函数其实就是输出`state`表中的每一位状态

每当`state`表中的每位（一共`100`位）状态都输出过后，就使用`twsit_state`表对`state`表进行置换，即题目的`twist`函数的操作

由于`twsit_state`表是已知的，所以可以根据`twsit_state`表写一种`twist`的逆操作，比如下面的`unTwisit`（当然这样的写法好像有点粗暴，应该有更好看的写法）

```python
tmp = list(range(100))
uts = [0 for _ in range(100)]
for i in range(100):
    uts[twsit_state[i]] = tmp[i]

def unTwisit(s):
    return [s[uts[i]] for i in range(100)]
```

而加密所用的`key`做一次`twist`后（注意`__init__`中有一次`twist`）就是前`100`位`state`，那么其实如果知道前`100`位`state`的话，也就可以知道`key`，就可以对密文解密得到`flag`

但事情肯定没有这么简单的，因为看`task.sage`的话发现给了`615`位的`state`，这些`state`大概可以分为6（或7）组，其中

Si+1=twist(Si)S_{i+1} = twist(S_i)
Si+1​=twist(Si​)

我们需要的是S0S_0S0​，所以如果知道后面的SiS_iSi​的话，也可以通过求S0=unTwisti(Si)S_0 = unTwist^i(S_i)S0​=unTwisti(Si​)得到S0S_0S0​，或者S0S_0S0​的某些比特，这个后面用到的时候再细说

# Pohlig-Hellman与非预期解法

那么现在题目的难点就是如何通过`task.sage`的输出得到那`615`位的`state`

审题可以发现`task.sage`里其实是个ECC的DDH（Decisional Diffie–Hellman）问题，即给定随机的xxx和yyy，给点PPP、xPxPxP、yPyPyP和zPzPzP，判断究竟z=xyz = xyz=xy还是zzz也是随机选取的数

在题目中，如果z=xyz = xyz=xy，则当前的`state`为`1`，否则为`0`

首先一个事实是，如果能够解决DLP问题，那么DDH问题是简单的，因为DLP问题可以解出xxx、yyy和zzz，那么通过对比zzz是否等于xyxyxy就好了

另一个事实是ECC的DLP问题也是难解的，但对题目的群阶`n`分解后发现它有个小因子`500`（注：无论用factorDB还是yafu都可以找到这个小因子），所以这条曲线上就会存在一个阶为`500`或者`500`的因子的小阶子群

熟悉Pohlig-Hellman算法的都会知道，在小阶子群上的DLP问题是容易的，因为直接枚举子群上所有的点就好了，那么题目的问题就可以转化为：先在小阶子群中解DLP问题，然后在Zn′\mathbb{Z}_{n'}Zn′​中对比是否z=xyz=xyz=xy来解决Zn′\mathbb{Z}_{n'}Zn′​中的DDH问题（其中n′n'n′为`500`的因子），那么这个Zn′\mathbb{Z}_{n'}Zn′​中DDH的解就大概率是原DDH问题的解

理论如此，然后就开干，第一步是先对点PPP、xPxPxP、yPyPyP和zPzPzP都乘上n500\frac{n}{500}500n​，把这几个点都转到小阶子群中

```python
s = n // ns[0]
P, xP, yP, zP = [E1(_) for _ in output[i][:4]]
sp, sxp, syp, szp = [s * _ for _ in (P, xP, yP, zP)]
```

第二步就是枚举Z500\mathbb{Z}_{500}Z500​，解子群的DLP

```python
for j in range(ns[0]):  # ns[0] == 500
  if j * sp == sxp:
    x += [j]
  if j * sp == syp:
    y += [j]
  if j * sp == szp:
    z += [j]
```

在这一步中，可能会出现DLP有多解的情况，其实这是正常的情况，因为这四个点乘上n500\frac{n}{500}500n​后的阶可能并不是`500`，假设点的阶是`100`的话，那么xxx、x+100x+100x+100、x+200x+200x+200、x+300x+300x+300和x+400x+400x+400都是xPxPxP的解

于是，为了解决多解的问题，一种方法是先找到这几个点的准确阶n′n'n′，然后再在Zn′\mathbb{Z}_{n'}Zn′​中去解

我用的另一种方法是，把Z500\mathbb{Z}_{500}Z500​中得到的所有解的`z`和`xy`分别存在两个集合中，然后对比两个集合的交集是否为空，如果为空则说明`z`大概率是随机选择的

具体的参考代码如下：

```python
#!/usr/bin/env sage
p = 176857581480948244867604802349863732783663856225560523858099969581030268141874483416875345636657439749959951621
n = 176857581480948244867604802349863732783663856225560523834310386551077128936406127697123918346523659026470270500
A = 1

m = 100
F1 = GF(p)
F2.<u> = GF(p^2)
E1 = EllipticCurve(F1,[A,0])

'''
for k in range(100):
  print(gcd(n, p^k-1))
'''
ns = [500, 158465746173819028262477785344468517, 2232123796482243553563388394642252242447624758532104909445052499370196473]

with open('./output.txt', 'r') as f:
  data = f.read().split('\n')
exec(data[0])
exec('output = %s' % data[1])

st = []
for i in range(len(output)):
  s = n // ns[0]
  P, xP, yP, zP = [E1(_) for _ in output[i][:4]]
  sp, sxp, syp, szp = [s * _ for _ in (P, xP, yP, zP)]
  x = []
  y = []
  z = []
  for j in range(ns[0]):
    if j * sp == sxp:
      x += [j]
    if j * sp == syp:
      y += [j]
    if j * sp == szp:
      z += [j]

  xy = []
  for xi in x:
    for yi in y:
      xy += [Integer(xi * yi % ns[0])]
  xy = list(set(xy))
  s = 1 - Integer(set(xy) & set(z) == set())
  print(s)
  st += [s]
print(st)

'''
[0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0]
'''
```

如果把以上输出的前`100`比特拿去解密的话，会发现解出来的是乱码，原因是在以上操作中会出现因群阶太小导致的误差

举个栗子，假设n500P\frac{n}{500} P500n​P的阶为1，即n500P=1\frac{n}{500} P = 1500n​P=1，那么自然地会有n500xP=1\frac{n}{500} xP = 1500n​xP=1、n500yP=1\frac{n}{500} yP = 1500n​yP=1和n500zP=1\frac{n}{500} zP = 1500n​zP=1，在这种情况下DDH的结果永远是z=xyz = xyz=xy，就造成误差

所以最后还需要对这样的结果进行除杂，除杂的方式是利用前面提到的S0=unTwisti(Si)S_0 = unTwist^i(S_i)S0​=unTwisti(Si​)，即把冗余几组的`state`先`unTwist`到S0S_0S0​，然后对比所得到的S0S_0S0​是否相同

注意上面说的误差只会把`0`误判为`1`，所以如果在S0S_0S0​某个位置中出现分歧的话，只需要把这个位置置为`0`即可

参考的除杂与解密代码：

```python
from hashlib import shake_128

c = 'dbc2eddcafdbd5d2dbc1b92cb32b4d6a604950c127a9d77007ee81bf'
c = bytes.fromhex(c)
st = [0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0]

twsit_state = [ 76, 5, 29, 61, 62, 54, 66, 69, 81, 48,
                20, 64, 14, 77, 50, 79, 71, 40, 93, 58,
                59, 19, 31, 63,  2, 96, 35, 18, 85, 56,
                21, 33,  7, 99, 17, 38, 97, 89, 74, 32,
                27, 42,  3, 82, 91, 41, 86,  9, 13, 30,
                11, 87,  1, 88, 26, 67, 25, 75, 94, 45,
                68, 39, 55, 16, 28, 57, 49, 37, 52, 22,
                70, 36,  0,  8, 65, 72, 43, 12, 23, 53,
                51, 60,  4, 46, 83, 90, 84, 92, 24, 15,
                80, 98, 34, 78, 95, 44, 73, 10,  6, 47]
tmp = list(range(100))
uts = [0 for _ in range(100)]
for i in range(100):
    uts[twsit_state[i]] = tmp[i]
st = [st[100*i: 100*(i+1)] for i in range(7)]

def twist(s):
    return [s[twsit_state[i]] for i in range(100)]

def unTwisit(s):
    return [s[uts[i]] for i in range(100)]

#print(twist(unTwisit(st[1])) == st[1])
for i in range(len(st)-1):
    for _ in range(i):
        st[i] = unTwisit(st[i])
    #print(st[i])

s0 = st[0]
for i in range(1, len(st)-1):
    for j in range(100):
        if st[i][j] == 0:
            if s0[j] != 0:
                print(j)
                s0[j] = 0
print(s0)

def encrypt(msg, key):
    y = shake_128("".join(map(str, key)).encode()).digest(len(msg))
    return bytes([msg[i] ^ y[i] for i in range(len(msg))])

flag = encrypt(c, unTwisit(s0))
print(flag)

# b'flag{u_kn0w_curv3.h@v3_fun!}'
```

# Pairing与预期解

上面的解法肯定是一种非预期的解法，因为题目中还给了点QQQ和yQyQyQ，而上面的解法根本就没用到这两个点

预期的解法会比非预期的复杂很多，其中用到一种Pairing的方法

## Bilinear Pairing

双线性配对（Bilinear Pairing），一般简称为Pairing，所谓双线性就是它是一种二到一的映射，可以把两个群元映射到一个群中

令eee是一种Pairing的话，它会满足

e(P1+P2,Q)=e(P1,Q)e(P2,Q)e(P,Q1+Q2)=e(P,Q1)e(P,Q2)e(P_1 + P_2, Q) = e(P_1, Q) e(P_2, Q) \\
e(P, Q_1 + Q_2) = e(P, Q_1) e(P, Q_2)
e(P1​+P2​,Q)=e(P1​,Q)e(P2​,Q)e(P,Q1​+Q2​)=e(P,Q1​)e(P,Q2​)

把这个性质扩展一下的话，可以得到

e(P,xP)=e(P,∑i=1xP)=∏i=1xe(P,P)=e(P,P)xe(P, xP) = e(P, \sum_{i=1}^x P) = \prod_{i=1}^x e(P, P) = e(P, P)^x
e(P,xP)=e(P,i=1∑x​P)=i=1∏x​e(P,P)=e(P,P)x

那么在题目中，我们就可以通过计算

e(P,zP)=e(P,P)ze(xP,yP)=e(P,P)xye(P, zP) = e(P, P)^z \\
e(xP, yP) = e(P, P)^{xy}
e(P,zP)=e(P,P)ze(xP,yP)=e(P,P)xy

然后对比e(P,zP)e(P, zP)e(P,zP)和e(xP,yP)e(xP, yP)e(xP,yP)来解DDH问题

但这种解法也没用到QQQ和yQyQyQ这两个点，所以实际测试中也并没搞出来

另一种更好的方法是，计算

e(zP,Q)=e(P,Q)ze(xP,yQ)=e(P,Q)xye(zP, Q) = e(P, Q)^z \\
e(xP, yQ) = e(P, Q)^{xy}
e(zP,Q)=e(P,Q)ze(xP,yQ)=e(P,Q)xy

然后对比e(zP,Q)e(zP, Q)e(zP,Q)和e(xP,yQ)e(xP, yQ)e(xP,yQ)

## Tate Pairing

Tate Pairing是一种经典的Pairing，先看定义

![](./images/01.webp)

在题目中其实有很明显的提示说明要使用Tate Pairing

首先从定义中看，如果要使用Tate Pairing，则需要一个因子rrr和一个嵌入度kkk，其中因子rrr是曲线阶（或者说Cardinality，题目中的`n`）的大于p\sqrt{p}p​的素因子，而且rrr同时也是pk−1p^k-1pk−1的因子，其中kkk是满足该性质的最小kkk

然后由于Tate Pairing映射后的结果落在域Fpk\mathbb{F}_{p^k}Fpk​中，所以这个kkk肯定不能太大，不然域Fpk\mathbb{F}_{p^k}Fpk​中的运算需要很大的开销

所以一种找到kkk和rrr的方法是，遍历小的kkk，然后找#E1(Fp)\#E_1(\mathbb{F}_p)#E1​(Fp​)和pk−1p^k-1pk−1的公因子，如果遍历到某个kkk时出现大的公因子，即说明这个kkk就是满足要求的kkk，而这个公因子中就包含满足要求的rrr

```python
for i in range(1, 100):
    g = gcd(n, p^i-1)
    if g > sqrt(p):
        print(i, g)
'''
8 44642475929644871071267767892845044848952495170642098188901049987403929460
16 44642475929644871071267767892845044848952495170642098188901049987403929460
... ...
'''
```

对应题目中的数据，得到k=8k = 8k=8时有大的公因子，顺势分解群阶nnn得到（注意rrr是nnn中大于p\sqrt{p}p​的素因子）

```python
ns = [500, 158465746173819028262477785344468517, 2232123796482243553563388394642252242447624758532104909445052499370196473]
assert product(ns) == n
r = ns[-1]
```

到这里已经基本可以确定题目的曲线满足Tate Pairing的要求，如果曲线是随机生成的话其实只有极小的概率会满足这样的要求，所以可以确定这个曲线一定是出题人故意选择的，见下面引文

![](./images/02.webp)

虽然已经确定了要用Tate Pairing，但如果用对比e(P,zP)e(P, zP)e(P,zP)和e(xP,yP)e(xP, yP)e(xP,yP)的方法求解的话，会发现结果都是`1`，就无法求解

而如果用对比e(zP,Q)e(zP, Q)e(zP,Q)和e(xP,yQ)e(xP, yQ)e(xP,yQ)的方法求解的话，也会有问题，因为PPP和QQQ分别是E1E_1E1​和E2E_2E2​这两条不同曲线上的点，而看回Tate Pairing的定义，则需要PPP和QQQ是同一条曲线上的点

## Twist与映射

为了可以用PPP和QQQ做Pairing，一种方法是可以构造一种同态映射，把点QQQ映射到曲线E1E_1E1​上，或者把点PPP映射到曲线E2E_2E2​上

在寻找曲线E1E_1E1​和曲线E2E_2E2​的关系的时候，我发现曲线E2(Fp2)E_2(\mathbb{F}_{p^2})E2​(Fp2​)其实是曲线E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)的Twist

![](./images/03.webp)

如果把

E1(Fpk):y2=x3+xE2(Fp2):y2=x3+axE_1(\mathbb{F}_{p^k}): y^2 = x^3 + x \\
E_2(\mathbb{F}_{p^2}): y^2 = x^3 + ax
E1​(Fpk​):y2=x3+xE2​(Fp2​):y2=x3+ax

代入上面的公式中，就可以得到以下的同态映射，注意：图中EEE是y2=x3+axy^2=x^3+axy2=x3+ax，而题目中的E1E_1E1​是y2=x3+xy^2=x^3+xy2=x3+x，需要进行转换，且代入题目中是k=8k=8k=8、d=4d=4d=4

ψ:E2(Fpk/d)→E1(Fpk)(x,y)→(a−1/2x,a−3/4y)\begin{aligned}
\psi: E_2(\mathbb{F}_{p^{k/d}}) &\to E_1(\mathbb{F}_{p^k}) \\
(x, y) &\to (a^{-1/2} x, a^{-3/4} y)
\end{aligned}
ψ:E2​(Fpk/d​)(x,y)​→E1​(Fpk​)→(a−1/2x,a−3/4y)​

可以大概验证一下，首先(x,y)(x, y)(x,y)满足y2=x3+axy^2 = x^3 + axy2=x3+ax，于是等式两边乘上一个a−3/2a^{-3/2}a−3/2有

a−3/2y2=a−3/2x3+a−3/2axa^{-3/2} y^2 = a^{-3/2} x^3 + a^{-3/2} a x
a−3/2y2=a−3/2x3+a−3/2ax

稍微整理一下得到

(a−3/4y)2=(a−1/2x)3+(a−1/2x)(a^{-3/4} y)^2 = (a^{-1/2} x)^3 + (a^{-1/2} x) \\
(a−3/4y)2=(a−1/2x)3+(a−1/2x)

令(x′,y′)=(a−1/2x,a−3/4y)(x', y') = (a^{-1/2} x, a^{-3/4} y)(x′,y′)=(a−1/2x,a−3/4y)就是

y′2=x′3+x′y'^2 = x'^3 + x'
y′2=x′3+x′

满足曲线E1E_1E1​

除此之外，映射ψ\psiψ还需要满足同态性，即

ψ(xP)=x⋅ψ(P)\psi(x P) = x \cdot \psi(P)
ψ(xP)=x⋅ψ(P)

这个我还是用代码验证…

```python
p = 176857581480948244867604802349863732783663856225560523858099969581030268141874483416875345636657439749959951621
n = 176857581480948244867604802349863732783663856225560523834310386551077128936406127697123918346523659026470270500
A = 1

F1 = GF(p)
F2.<u> = GF(p^2)
E1 = EllipticCurve(F1,[A,0])

ns = [500, 158465746173819028262477785344468517, 2232123796482243553563388394642252242447624758532104909445052499370196473]
r = ns[-1]
k = 8

Fk.<v> = GF(p^k)
Ek1 = EllipticCurve(Fk,[A,0])
phiF_2_k = Hom(F2, Fk)(F2.gen().minpoly().roots(Fk)[0][0])

def sqrt4(a):
  a = sorted(a.sqrt(all=True))[0]
  return sorted(a.sqrt(all=True))[0]

def phiE_2_k1(Q, a):
  try:
    a4 = sqrt4(1/phiF_2_k(a))
  except:
    return None

  x, y = [phiF_2_k(_) for _ in Q.xy()]
  return Ek1([a4^2*x, a4^3*y])

for i in range(10):
  a = F2.random_element()
  E2 = EllipticCurve(F2, [a, 0])
  Q = E2.random_point()

  assert 1997 * phiE_2_k1(Q, a) == phiE_2_k1(1997*Q, a)
  print('Pass: %d' % i)
```

注意这里ψ\psiψ映射的结果是落在Fpk\mathbb{F}_{p^k}Fpk​上，所以这里的a−1/2a^{-1/2}a−1/2与a−3/4a^{-3/4}a−3/4都应该是Fpk\mathbb{F}_{p^k}Fpk​上的运算，而aaa本来是Fpk/d\mathbb{F}_{p^{k/d}}Fpk/d​上的元素，所以需要先把aaa映射到Fpk\mathbb{F}_{p^k}Fpk​上

注意这里并不能直接强行把aaa转到Fpk\mathbb{F}_{p^k}Fpk​上，因为Fpk/d\mathbb{F}_{p^{k/d}}Fpk/d​和Fpk\mathbb{F}_{p^k}Fpk​模的不可约多项式并不一样，我从[春乎](https://zhuanlan.zhihu.com/p/421541257)上直接抄了个映射的构造代码，反正 @春哥 也是直接抄SageMath文档的（

```python
phiF_2_k = Hom(F2, Fk)(F2.gen().minpoly().roots(Fk)[0][0])
```

另外还有一个很坑的地方是，本来1/a1/a1/a开四次方只需要`(1/a).sqrt().sqrt()`就好了，但是正常来说这里的开平方应该有两个解，而SageMath的`sqrt()`函数居然随机地返回这两个解中的一个，于是如果写`(1/a).sqrt().sqrt()`的话就会导致映射的同态性质不能被保证

所以我的一个修正方法是，使用排序强制开方返回最小的解

```python
def sqrt4(a):
  a = sorted(a.sqrt(all=True))[0]
  return sorted(a.sqrt(all=True))[0]
```

## 调库与相同群阶

赛后 @沛公 问 @dbt 拿了份WP，我去偷瞄了一眼，发现其实这个映射还可以直接用SageMath内置的`isomorphism_to`函数构造，所以代码也可以写成：

```python
Fk.<v> = GF(p^k)
Ek1 = EllipticCurve(Fk,[A,0])
phiF_2_k = Hom(F2, Fk)(F2.gen().minpoly().roots(Fk)[0][0])

def phiE_2_k2(Q, Ek2):
  x, y = [phiF_2_k(_) for _ in Q.xy()]
  return Ek2([x, y])

def phiE_2_k1(Q, a):
  Ek2 = EllipticCurve(Fk, [phiF_2_k(a),0])
  phiE_k2_k1 = Ek2.isomorphism_to(Ek1)
  return phiE_k2_k1(phiE_2_k2(Q, Ek2))

for i in range(10):
  a = F2.random_element()
  E2 = EllipticCurve(F2, [a, 0])
  Q = E2.random_point()

  assert 1997 * phiE_2_k1(Q, a) == phiE_2_k1(1997*Q, a)
  print('Pass: %d' % i)
```

注意，`isomorphism_to`函数需要映射的原像和像的阶相同，显然E2(Fp2)E_2(\mathbb{F}_{p^2})E2​(Fp2​)和E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)的群阶不相同，所以不能直接把E2(Fp2)E_2(\mathbb{F}_{p^2})E2​(Fp2​)映射到E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)中，而需要先把E2(Fp2)E_2(\mathbb{F}_{p^2})E2​(Fp2​)映射到E2(Fpk)E_2(\mathbb{F}_{p^k})E2​(Fpk​)中，再用`isomorphism_to`函数把E2(Fpk)E_2(\mathbb{F}_{p^k})E2​(Fpk​)映射到E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)

E2(Fp2)→E2(Fpk)E_2(\mathbb{F}_{p^2}) \to E_2(\mathbb{F}_{p^k})E2​(Fp2​)→E2​(Fpk​)的方法也不难，直接借助`phiF_2_k`映射即可

```python
def phiE_2_k2(Q, Ek2):
  x, y = [phiF_2_k(_) for _ in Q.xy()]
  return Ek2([x, y])
```

到这里好像一切都理所当然，但有个问题是，为什么E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)与E2(Fpk)E_2(\mathbb{F}_{p^k})E2​(Fpk​)的群阶相同？

PS：下面是理论部分，可跳过：）

首先肯定和Twist有关，翻了一下曲线和其Twist的阶的关系，发现有

![](./images/04.webp)

代入`d = 4`的情况，代码验证一下，注意：

1. 上图是q=pk/dq = p^{k/d}q=pk/d，对应到题目中就是q=p2q = p^2q=p2
2. 只有X4−1/a∈FqX^4 - 1/a \in \mathbb{F}_{q}X4−1/a∈Fq​不可约的情况才是Twist（图中的vvv是题目中的1/a1/a1/a）
3. f2f^2f2的两个根分别是fff和−f-f−f

```python
p = 176857581480948244867604802349863732783663856225560523858099969581030268141874483416875345636657439749959951621
n = 176857581480948244867604802349863732783663856225560523834310386551077128936406127697123918346523659026470270500
A = 1

q = p^2
F1 = GF(p)
F2.<u> = GF(p^2)
PR2 = PolynomialRing(F2, 'x')
x2 = PR2.gen()

E1 = EllipticCurve(F2, [A, 0])
n1 = E1.order()
t = q + 1 - n1

while True:
  a = F2.random_element()
  if not PR2(x2^4-1/a).is_irreducible():
    continue
  break
E2 = EllipticCurve(F2, [a, 0])
n2 = E2.order()
f = q + 1 - n2

print(t^2 + f^2 == 4 * q)
```

但这两个阶明显不等，所以看一下Fpk\mathbb{F}_{p^k}Fpk​（也即Fqd\mathbb{F}_{q^d}Fqd​）的情况

![](./images/05.webp)

代入求根公式的话，即在E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)中，有

αk+βk=(t+t2−4p2)k+(t−t2−4p2)k\alpha^k + \beta^k =
(\frac{t + \sqrt{t^2 - 4p}}{2})^k +
(\frac{t - \sqrt{t^2 - 4p}}{2})^k
αk+βk=(2t+t2−4p​​)k+(2t−t2−4p​​)k

根据ttt和fff的关系，有

t2+f2=4pt^2 + f^2 = 4 p
t2+f2=4p

即

t2−4p=−f2=(−1)1/2f\sqrt{t^2 - 4p} = \sqrt{-f^2} = (-1)^{1/2} f
t2−4p​=−f2​=(−1)1/2f

代回，即

αk+βk=(t+(−1)1/2f2)k+(t−(−1)1/2f2)k=(t+(−1)1/2f)k+(t−(−1)1/2f)k2k\begin{aligned}
\alpha^k + \beta^k
&=
(\frac{t + (-1)^{1/2} f}{2})^k +
(\frac{t - (-1)^{1/2} f}{2})^k \\
&=
\frac{(t + (-1)^{1/2} f)^k + (t - (-1)^{1/2} f)^k}{2^k}
\end{aligned}
αk+βk​=(2t+(−1)1/2f​)k+(2t−(−1)1/2f​)k=2k(t+(−1)1/2f)k+(t−(−1)1/2f)k​​

二项式定理展开一下，可得

(t+(−1)1/2f)k+(t−(−1)1/2f)k=∑i=0kCki⋅tk−i⋅((−1)1/2f)i+∑i=0kCki⋅tk−i⋅(−(−1)1/2f)i=∑i=0kCki⋅tk−i⋅[((−1)1/2f)i+(−(−1)1/2f)i]=∑i=0kCki⋅tk−i⋅fi⋅(−1)i/2⋅[(1)i+(−1)i]=∑i=0k(−1)i/2⋅Cki⋅tk−i⋅fi⋅[1+(−1)i]\begin{aligned}
&(t + (-1)^{1/2} f)^k + (t - (-1)^{1/2} f)^k \\
=& \sum_{i=0}^{k} C_k^i \cdot t^{k-i} \cdot ((-1)^{1/2} f)^i
+ \sum_{i=0}^{k} C_k^i \cdot t^{k-i} \cdot (-(-1)^{1/2} f)^i \\
=& \sum_{i=0}^{k} C_k^i \cdot t^{k-i}
\cdot [((-1)^{1/2} f)^i + (-(-1)^{1/2} f)^i] \\
=& \sum_{i=0}^{k} C_k^i \cdot t^{k-i} \cdot f^i
\cdot (-1)^{i/2} \cdot [(1)^i + (-1)^i] \\
=& \sum_{i=0}^{k} (-1)^{i/2} \cdot C_k^i \cdot t^{k-i} \cdot f^i
\cdot [1 + (-1)^i] \\
\end{aligned}
====​(t+(−1)1/2f)k+(t−(−1)1/2f)ki=0∑k​Cki​⋅tk−i⋅((−1)1/2f)i+i=0∑k​Cki​⋅tk−i⋅(−(−1)1/2f)ii=0∑k​Cki​⋅tk−i⋅[((−1)1/2f)i+(−(−1)1/2f)i]i=0∑k​Cki​⋅tk−i⋅fi⋅(−1)i/2⋅[(1)i+(−1)i]i=0∑k​(−1)i/2⋅Cki​⋅tk−i⋅fi⋅[1+(−1)i]​

到这里可以分奇偶两种情况

{1+(−1)i=0 , i is odd1+(−1)i=2 , i is even\begin{cases}
1 + (-1)^i = 0 \ ,\ i \text{ is odd} \\
1 + (-1)^i = 2 \ ,\ i \text{ is even}
\end{cases}
{1+(−1)i=0 , i is odd1+(−1)i=2 , i is even​

于是去掉奇数的情况就是

∑i=0k(−1)i/2⋅Cki⋅tk−i⋅fi⋅[1+(−1)i]=2∑i=0⌊k/2⌋(−1)i⋅Ck2i⋅tk−2i⋅f2i=2tk∑i=0⌊k/2⌋(−1)i⋅Ck2i⋅(f2/t2)i\begin{aligned}
&\sum_{i=0}^{k} (-1)^{i/2} \cdot C_k^i \cdot t^{k-i} \cdot f^i
\cdot [1 + (-1)^i] \\
=& 2 \sum_{i=0}^{\lfloor k/2 \rfloor} (-1)^{i} \cdot C_k^{2i} \cdot t^{k-2i} \cdot f^{2i} \\
=& 2 t^k \sum_{i=0}^{\lfloor k/2 \rfloor} (-1)^{i} \cdot C_k^{2i} \cdot (f^2/t^2)^i \\
\end{aligned}
==​i=0∑k​(−1)i/2⋅Cki​⋅tk−i⋅fi⋅[1+(−1)i]2i=0∑⌊k/2⌋​(−1)i⋅Ck2i​⋅tk−2i⋅f2i2tki=0∑⌊k/2⌋​(−1)i⋅Ck2i​⋅(f2/t2)i​

怼个代码验证一下

```python
def getOrder(t, p, k=1):
  f2 = 4*p - t^2
  ab =  2 * t^k * sum([
            (-1)^(i) * binomial(k, 2*i) * (f2/t^2)^i
          for i in range(k//2+1)])
  return p^k + 1 - Integer(ab/(2^k))

for d in range(1, 10):
  k = 2 * d
  Fk.<v> = GF(p^k)
  phiF_2_k = Hom(F2, Fk)(F2.gen().minpoly().roots(Fk)[0][0])

  E1 = EllipticCurve(Fk, [A, 0])
  n1 = E1.order()
  E2 = EllipticCurve(Fk, [phiF_2_k(a), 0])
  n2 = E2.order()

  assert n1 == getOrder(t, q, d)
  assert n2 == getOrder(f, q, d)

print('Passed!')
```

再来看E2(Fpk)E_2(\mathbb{F}_{p^k})E2​(Fpk​)，因为是Twist，所以有

#E2(Fp)=p+1−(±f)\#E_2(\mathbb{F}_{p}) = p + 1 - (\pm f)
#E2​(Fp​)=p+1−(±f)

结合

t2+f2=4pt^2 + f^2 = 4 p
t2+f2=4p

也就是上面推出来的结果中，把ttt换成(±f)(\pm f)(±f)，把f2f^2f2换成t2t^2t2就好了，即

αk+βk=2(±f)k∑i=0⌊k/2⌋(−1)i⋅Ck2i⋅(t2/f2)i\alpha^k + \beta^k = 2 (\pm f)^k \sum_{i=0}^{\lfloor k/2 \rfloor} (-1)^{i} \cdot C_k^{2i} \cdot (t^2/f^2)^i
αk+βk=2(±f)ki=0∑⌊k/2⌋​(−1)i⋅Ck2i​⋅(t2/f2)i

回到题目中，由于a∈Fq=Fp2a \in \mathbb{F}_{q} = \mathbb{F}_{p^2}a∈Fq​=Fp2​，所以应该把上式的ppp换成q=p2q = p^2q=p2，且kkk换成d=k/2d = k/2d=k/2

把这些替换完成后，即要证明的是（由于式子已经和ppp无关，所以换kkk就好了）

2td∑i=0⌊d/2⌋(−1)i⋅Cd2i⋅(f2/t2)i=2(±f)d∑i=0⌊d/2⌋(−1)i⋅Cd2i⋅(t2/f2)i2 t^d \sum_{i=0}^{\lfloor d/2 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot (f^2/t^2)^i =
2 (\pm f)^d \sum_{i=0}^{\lfloor d/2 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot (t^2/f^2)^i
2tdi=0∑⌊d/2⌋​(−1)i⋅Cd2i​⋅(f2/t2)i=2(±f)di=0∑⌊d/2⌋​(−1)i⋅Cd2i​⋅(t2/f2)i

消去222后，等号左右相减得

td∑i=0⌊d/2⌋(−1)i⋅Cd2i⋅(f2/t2)i−(±f)d∑i=0⌊d/2⌋(−1)i⋅Cd2i⋅(t2/f2)i=∑i=0⌊d/2⌋(−1)i⋅Cd2i⋅[td(f2/t2)i−(±f)d(t2/f2)i]=∑i=0⌊d/2⌋(−1)i⋅Cd2i⋅(td−2if2i−t2i(±f)d−2i)\begin{aligned}
&t^d \sum_{i=0}^{\lfloor d/2 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot (f^2/t^2)^i -
(\pm f)^d \sum_{i=0}^{\lfloor d/2 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot (t^2/f^2)^i \\
=& \sum_{i=0}^{\lfloor d/2 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot
[t^d (f^2/t^2)^i - (\pm f)^d (t^2/f^2)^i] \\
=& \sum_{i=0}^{\lfloor d/2 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot
(t^{d-2i} f^{2i} - t^{2i} (\pm f)^{d-2i})
\end{aligned}
==​tdi=0∑⌊d/2⌋​(−1)i⋅Cd2i​⋅(f2/t2)i−(±f)di=0∑⌊d/2⌋​(−1)i⋅Cd2i​⋅(t2/f2)ii=0∑⌊d/2⌋​(−1)i⋅Cd2i​⋅[td(f2/t2)i−(±f)d(t2/f2)i]i=0∑⌊d/2⌋​(−1)i⋅Cd2i​⋅(td−2if2i−t2i(±f)d−2i)​

如果ddd是奇数的话，这个式子没什么特别的，也很难证是否相等

但如果ddd是偶数的话就有点意思了，因为这个时候根据组合的性质会有

Cd2i=Cdd−2iC_{d}^{2i} = C_{d}^{d-2i} \\
Cd2i​=Cdd−2i​

而且在2i=d/22i = d/22i=d/2时（假设有这一项，因为需要ddd能够整除444）

td−2if2i−t2i(±f)d−2i=td/2fd/2−td/2fd/2=0t^{d-2i} f^{2i} - t^{2i} (\pm f)^{d-2i} =
t^{d/2} f^{d/2} - t^{d/2} f^{d/2} = 0
td−2if2i−t2i(±f)d−2i=td/2fd/2−td/2fd/2=0

于是处于中间的Cdd/2C_{d}^{d/2}Cdd/2​的项可以被消去

综合可得，如果ddd是偶数的话，式子可以继续化简为

∑i=0⌊d/2⌋(−1)i⋅Cd2i⋅(td−2if2i−t2i(±f)d−2i)=∑i=0⌊d/4⌋(−1)i⋅Cd2i⋅(td−2if2i−t2ifd−2i)+∑i=0⌊d/4⌋(−1)d/2−i⋅Cdd−2i⋅(t2ifd−2i−td−2if2i)\begin{aligned}
& \sum_{i=0}^{\lfloor d/2 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot
(t^{d-2i} f^{2i} - t^{2i} (\pm f)^{d-2i}) \\
=& \sum_{i=0}^{\lfloor d/4 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot
(t^{d-2i} f^{2i} - t^{2i} f^{d-2i}) \\
&+ \sum_{i=0}^{\lfloor d/4 \rfloor} (-1)^{d/2-i} \cdot C_d^{d-2i} \cdot
(t^{2i} f^{d-2i} - t^{d-2i} f^{2i})
\end{aligned}
=​i=0∑⌊d/2⌋​(−1)i⋅Cd2i​⋅(td−2if2i−t2i(±f)d−2i)i=0∑⌊d/4⌋​(−1)i⋅Cd2i​⋅(td−2if2i−t2ifd−2i)+i=0∑⌊d/4⌋​(−1)d/2−i⋅Cdd−2i​⋅(t2ifd−2i−td−2if2i)​

到这里可以发现有个两两抵消的关系

(td−2if2i−t2ifd−2i)+(t2ifd−2i−td−2if2i)=0(t^{d-2i} f^{2i} - t^{2i} f^{d-2i}) + (t^{2i} f^{d-2i} - t^{d-2i} f^{2i}) = 0
(td−2if2i−t2ifd−2i)+(t2ifd−2i−td−2if2i)=0

所以如果(−1)i(-1)^{i}(−1)i和(−1)d/2−i(-1)^{d/2-i}(−1)d/2−i相等的话，利用这个抵消关系即可得到结果为000

而要这两个东西相等，即要iii与d/2−id/2 - id/2−i的奇偶性相同，也即

i≡d/2−i(mod2)i \equiv d/2 - i \pmod 2
i≡d/2−i(mod2)

进而推出

d/2≡2i≡0(mod2)d/2 \equiv 2i \equiv 0 \pmod 2
d/2≡2i≡0(mod2)

也即d/2d/2d/2要是个偶数才满足情况，或者说ddd要能被444整除，即

d≡0(mod4)d \equiv 0 \pmod 4
d≡0(mod4)

所以综合上面的结果可得，如果d≡0(mod4)d \equiv 0 \pmod 4d≡0(mod4)的话，有

(α1d+β1d)−(α2d+β2d)=∑i=0⌊d/4⌋(−1)i⋅Cd2i⋅[(td−2if2i−t2ifd−2i)+(t2ifd−2i−td−2if2i)]=∑i=0⌊d/4⌋(−1)i⋅Cd2i⋅(td−2if2i−td−2if2i+t2ifd−2i−t2ifd−2i)=∑i=0⌊d/4⌋(−1)i⋅Cd2i⋅0=0\begin{aligned}
&(\alpha_1^d + \beta_1^d) - (\alpha_2^d + \beta_2^d) \\
=& \sum_{i=0}^{\lfloor d/4 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot
[(t^{d-2i} f^{2i} - t^{2i} f^{d-2i}) + (t^{2i} f^{d-2i} - t^{d-2i} f^{2i})] \\
=& \sum_{i=0}^{\lfloor d/4 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot
(t^{d-2i} f^{2i} - t^{d-2i} f^{2i} + t^{2i} f^{d-2i} - t^{2i} f^{d-2i}) \\
=& \sum_{i=0}^{\lfloor d/4 \rfloor} (-1)^{i} \cdot C_d^{2i} \cdot 0 \\
=& 0
\end{aligned}
====​(α1d​+β1d​)−(α2d​+β2d​)i=0∑⌊d/4⌋​(−1)i⋅Cd2i​⋅[(td−2if2i−t2ifd−2i)+(t2ifd−2i−td−2if2i)]i=0∑⌊d/4⌋​(−1)i⋅Cd2i​⋅(td−2if2i−td−2if2i+t2ifd−2i−t2ifd−2i)i=0∑⌊d/4⌋​(−1)i⋅Cd2i​⋅00​

回到题目中可以发现，题目中恰好就是d=4d = 4d=4的情况，所以有

α1d+β1d=α2d+β2d\alpha_1^d + \beta_1^d = \alpha_2^d + \beta_2^d
α1d​+β1d​=α2d​+β2d​

而

#E1(Fpk)=qd+1−(α1d+β1d)#E2(Fpk)=qd+1−(α2d+β2d)\#E_1(\mathbb{F}_{p^k}) = q^d + 1 - (\alpha_1^d + \beta_1^d) \\
\#E_2(\mathbb{F}_{p^k}) = q^d + 1 - (\alpha_2^d + \beta_2^d)
#E1​(Fpk​)=qd+1−(α1d​+β1d​)#E2​(Fpk​)=qd+1−(α2d​+β2d​)

所以可得E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)和E2(Fpk)E_2(\mathbb{F}_{p^k})E2​(Fpk​)的阶相等

## 最终EXP1

现在映射已经构造完成了，所以题目中最难的一步已经解决了

剩下的思路是，

1. 利用同态映射把点QQQ和yQyQyQ都映射到E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)上
2. 把点xPxPxP和zPzPzP都映射到E1(Fpk)E_1(\mathbb{F}_{p^k})E1​(Fpk​)上，这一步是简单的，直接映射就好了
3. 计算Tate Pairing e(zP,Q)e(zP, Q)e(zP,Q)和e(xP,yQ)e(xP, yQ)e(xP,yQ)，并对比是否相同，如果相同的话则这个`state`记为`1`，否则记为`0`
4. 对`615`组数据做以上操作

参考代码（PS：测试了一下，如果在Sage10以上版本运行的话会快很多）

```python
#!/uer/bin/env sage
p = 176857581480948244867604802349863732783663856225560523858099969581030268141874483416875345636657439749959951621
n = 176857581480948244867604802349863732783663856225560523834310386551077128936406127697123918346523659026470270500
A = 1

m = 100
F1 = GF(p)
E1 = EllipticCurve(F1,[A,0])
F2.<u> = GF(p^2)
PR2 = PolynomialRing(F2, 'x')
x2 = PR2.gen()

'''
for k in range(100):
  print(gcd(n, p^k-1))
'''
ns = [500, 158465746173819028262477785344468517, 2232123796482243553563388394642252242447624758532104909445052499370196473]
r = ns[-1]
ndr = n // r

for k in range(1, 100):
  if (p^k-1) % r == 0:
    break
print('r = %d' % r)
print('k = %d' % k)

with open('./output.txt', 'r') as f:
  data = f.read().split('\n')
exec(data[0])
exec('output = %s' % data[1])

Fk.<v> = GF(p^k)
Ek1 = EllipticCurve(Fk,[A,0])
phiF_2_k = Hom(F2, Fk)(F2.gen().minpoly().roots(Fk)[0][0])

def phiE_2_k2(Q, Ek2):
  x, y = [phiF_2_k(_) for _ in Q.xy()]
  return Ek2([x, y])

def sqrt4(a):
  a = sorted(a.sqrt(all=True))[0]
  return sorted(a.sqrt(all=True))[0]

def phiE_k2_k1(Q, a):
  try:
    a4 = sqrt4(1/phiF_2_k(a))
  except:
    return None

  x, y = Q.xy()
  return Ek1([a4^2*x, a4^3*y])

st = []
for i in range(len(output)):
  x, y = output[i][4]
  a = (y^2 - x^3) * x^(-1)

  E2 = EllipticCurve(F2, [a, 0])
  Ek2 = EllipticCurve(Fk, [phiF_2_k(a),0])
  Q, yQ = [E2(_) for _ in output[i][4:]]
  P, xP, yP, zP = [E1(_) for _ in output[i][:4]]

  Q, yQ = [phiE_2_k2(_, Ek2) for _ in (Q, yQ)]
  Q, yQ = [phiE_k2_k1(_, a) for _ in (Q, yQ)]
  P, xP, yP, zP = [Ek1(_) for _ in (P, xP, yP, zP)]
  P, xP, yP, zP = [ndr * _ for _ in (P, xP, yP, zP)]

  ez = zP.tate_pairing(Q, r, k)
  exy = xP.tate_pairing(yQ, r, k)
  if ez == 1 and exy == 1:
    st += [None]
  elif ez == exy:
    st += [1]
  else:
    st += [0]

  # Twist and Tate
  checker = PR2(x2^4-1/a).is_irreducible() and E2.order() % r == 0
  print('%d\t%s\t%s' % (i, st[-1], checker))

print(st)

'''
Sage10 -> faster
[None, None, None, None, None, None, None, 1, 1, 0, None, None, 1, None, None, None, None, None, None, None, 0, 0, 1, None, 1, None, 0, 0, 1, 1, None, None, None, 1, None, 0, None, None, 1, None, 0, None, 1, None, None, None, None, None, None, 0, None, None, None, None, None, 1, None, 1, None, None, None, None, None, None, None, None, None, None, 0, 0, None, None, None, None, None, 0, 0, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, 0, None, 1, None, 0, None, None, None, 0, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, 1, 1, None, 0, None, None, 1, 0, None, None, 1, None, None, None, 0, 0, 0, 0, 0, None, None, 1, 0, None, 1, 1, None, 1, None, None, None, None, None, 1, 1, None, 0, None, 1, None, None, None, 1, None, 0, None, None, None, None, None, None, None, None, 0, 0, None, None, None, 1, 1, 0, None, None, None, 1, None, None, None, None, 1, None, None, None, None, None, None, None, None, 0, 1, None, None, None, 1, None, None, 0, 0, None, None, 1, 1, None, 1, None, 1, None, None, None, None, None, None, 1, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, 0, 0, None, None, 1, None, None, None, 0, 1, None, None, None, None, None, None, 1, 0, None, None, 0, None, 1, None, 0, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, 0, None, None, 1, None, None, None, None, None, None, 1, None, None, None, None, None, 0, None, 0, 1, None, 0, None, 1, None, None, 1, 0, None, None, None, None, None, None, None, None, None, 0, None, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, 0, None, None, None, None, None, 0, None, None, None, None, None, 1, 0, None, None, None, None, None, 1, None, None, None, 1, None, None, None, None, 1, None, 0, None, 1, 1, 0, None, None, None, 0, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, 0, None, None, None, 1, None, None, 0, None, None, None, None, None, 0, None, None, None, None, 1, None, 1, None, None, 1, None, None, 1, None, None, None, 0, 0, 1, None, None, 1, None, None, 1, 1, 0, None, None, None, None, None, None, 0, None, None, None, 0, None, None, None, None, None, None, 0, None, None, None, 1, None, None, None, None, None, None, None, None, 1, None, None, None, None, 0, None, 0, None, 1, 0, None, None, None, 1, None, 1, None, None, None, 1, None, 0, None, None, None, None, None, None, 1, None, None, 1, None, None, 0, None, None, None, None, 1, 0, None, None, None, None, 0, None, None, None, None, 1, None, 0, 0, None, None, None, None, None, 1, None, None, None, None, 0, 1, 1, None, None, None, 0, None, None, 0, None, None, 0, None, None, None, None, None, None, 0, 1, 1, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, None, 0, None, None, None, None, 0, None, 0, 1, 1, None, None, None, None, None, 1, 1, None, None, None, None, None, 0, None]
'''
```

运行完后发现有很多的`state`都无法做non-trivial 的Tate Pairing，但没关系，把能做的`state`拿去做`unTwist`，发现前`100`个`state`中只有`16`个比特是未知的，所以爆破未知比特即可

参考代码2：

```python
from hashlib import shake_128

c = 'dbc2eddcafdbd5d2dbc1b92cb32b4d6a604950c127a9d77007ee81bf'
c = bytes.fromhex(c)
st = [None, None, None, None, None, None, None, 1, 1, 0, None, None, 1, None, None, None, None, None, None, None, 0, 0, 1, None, 1, None, 0, 0, 1, 1, None, None, None, 1, None, 0, None, None, 1, None, 0, None, 1, None, None, None, None, None, None, 0, None, None, None, None, None, 1, None, 1, None, None, None, None, None, None, None, None, None, None, 0, 0, None, None, None, None, None, 0, 0, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, 0, None, 1, None, 0, None, None, None, 0, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, 1, 1, None, 0, None, None, 1, 0, None, None, 1, None, None, None, 0, 0, 0, 0, 0, None, None, 1, 0, None, 1, 1, None, 1, None, None, None, None, None, 1, 1, None, 0, None, 1, None, None, None, 1, None, 0, None, None, None, None, None, None, None, None, 0, 0, None, None, None, 1, 1, 0, None, None, None, 1, None, None, None, None, 1, None, None, None, None, None, None, None, None, 0, 1, None, None, None, 1, None, None, 0, 0, None, None, 1, 1, None, 1, None, 1, None, None, None, None, None, None, 1, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, 0, 0, None, None, 1, None, None, None, 0, 1, None, None, None, None, None, None, 1, 0, None, None, 0, None, 1, None, 0, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, 0, None, None, 1, None, None, None, None, None, None, 1, None, None, None, None, None, 0, None, 0, 1, None, 0, None, 1, None, None, 1, 0, None, None, None, None, None, None, None, None, None, 0, None, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, 0, None, None, None, None, None, 0, None, None, None, None, None, 1, 0, None, None, None, None, None, 1, None, None, None, 1, None, None, None, None, 1, None, 0, None, 1, 1, 0, None, None, None, 0, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, 0, None, None, None, 1, None, None, 0, None, None, None, None, None, 0, None, None, None, None, 1, None, 1, None, None, 1, None, None, 1, None, None, None, 0, 0, 1, None, None, 1, None, None, 1, 1, 0, None, None, None, None, None, None, 0, None, None, None, 0, None, None, None, None, None, None, 0, None, None, None, 1, None, None, None, None, None, None, None, None, 1, None, None, None, None, 0, None, 0, None, 1, 0, None, None, None, 1, None, 1, None, None, None, 1, None, 0, None, None, None, None, None, None, 1, None, None, 1, None, None, 0, None, None, None, None, 1, 0, None, None, None, None, 0, None, None, None, None, 1, None, 0, 0, None, None, None, None, None, 1, None, None, None, None, 0, 1, 1, None, None, None, 0, None, None, 0, None, None, 0, None, None, None, None, None, None, 0, 1, 1, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, None, 0, None, None, None, None, 0, None, 0, 1, 1, None, None, None, None, None, 1, 1, None, None, None, None, None, 0, None]

twsit_state = [ 76, 5, 29, 61, 62, 54, 66, 69, 81, 48,
                20, 64, 14, 77, 50, 79, 71, 40, 93, 58,
                59, 19, 31, 63,  2, 96, 35, 18, 85, 56,
                21, 33,  7, 99, 17, 38, 97, 89, 74, 32,
                27, 42,  3, 82, 91, 41, 86,  9, 13, 30,
                11, 87,  1, 88, 26, 67, 25, 75, 94, 45,
                68, 39, 55, 16, 28, 57, 49, 37, 52, 22,
                70, 36,  0,  8, 65, 72, 43, 12, 23, 53,
                51, 60,  4, 46, 83, 90, 84, 92, 24, 15,
                80, 98, 34, 78, 95, 44, 73, 10,  6, 47]
tmp = list(range(100))
uts = [0 for _ in range(100)]
for i in range(100):
    uts[twsit_state[i]] = tmp[i]
st = [st[100*i: 100*(i+1)] for i in range(7)]

def twist(s):
    return [s[twsit_state[i]] for i in range(100)]

def unTwisit(s):
    return [s[uts[i]] for i in range(100)]

#print(twist(unTwisit(st[1])) == st[1])
st[-1] += [None] * (100 - len(st[-1]))
for i in range(len(st)):
    for _ in range(i):
        st[i] = unTwisit(st[i])
    #print(st[i])

st2 = []
for i in range(100):
    st2 += [set([st[_][i] for _ in range(7)])]
    try:
        st2[-1].remove(None)
        st2[-1] = sorted(list(st2[-1]))
    except:
        pass
print(st2)
s0 = [6 if _==[] else _[0] for _ in st2]
s0 = unTwisit(s0)
print(s0)

key = ''.join(map(str, s0))
n = key.count('6')
key = key.replace('6', '%d')
print(key)
print(n)

import itertools
from tqdm import tqdm

for xxx in tqdm(itertools.product((0, 1), repeat=n), total=2^n):
    k = key % xxx
    y = shake_128(k.encode()).digest(len(c))
    flag = bytes([c[i] ^ y[i] for i in range(len(c))])
    if b'flag' in flag:
        print(k)
        print(flag)

'''
0111110111111111010000000000010101100101010001010011000011101111101101000011000101100111100110111001
b'flag{u_kn0w_curv3.h@v3_fun!}'
'''
```

## 最终EXP2

上面也说了，映射也可以调`isomorphism_to`实现，所以给出另一个版本的参考代码：

```python
#!/uer/bin/env sage
p = 176857581480948244867604802349863732783663856225560523858099969581030268141874483416875345636657439749959951621
n = 176857581480948244867604802349863732783663856225560523834310386551077128936406127697123918346523659026470270500
A = 1

m = 100
F1 = GF(p)
E1 = EllipticCurve(F1,[A,0])
F2.<u> = GF(p^2)
PR2 = PolynomialRing(F2, 'x')
x2 = PR2.gen()
'''
for k in range(100):
  print(gcd(n, p^k-1))
'''
ns = [500, 158465746173819028262477785344468517, 2232123796482243553563388394642252242447624758532104909445052499370196473]
r = ns[-1]
ndr = n // r

for k in range(1, 100):
  if (p^k-1) % r == 0:
    break
print('r = %d' % r)
print('k = %d' % k)

with open('./output.txt', 'r') as f:
  data = f.read().split('\n')
exec(data[0])
exec('output = %s' % data[1])

Fk.<v> = GF(p^k)
Ek1 = EllipticCurve(Fk,[A,0])
phiF_2_k = Hom(F2, Fk)(F2.gen().minpoly().roots(Fk)[0][0])

def phiE_2_k2(Q, Ek2):
  x, y = [phiF_2_k(_) for _ in Q.xy()]
  return Ek2([x, y])

st = []
for i in range(len(output)):
  x, y = output[i][4]
  a = (y^2 - x^3) * x^(-1)

  E2 = EllipticCurve(F2, [a, 0])
  Q, yQ = [E2(_) for _ in output[i][4:]]
  P, xP, yP, zP = [E1(_) for _ in output[i][:4]]

  Ek2 = EllipticCurve(Fk, [phiF_2_k(a),0])
  phiE_k2_k1 = Ek2.isomorphism_to(Ek1)

  Q, yQ = [phiE_2_k2(_, Ek2) for _ in (Q, yQ)]
  Q, yQ = [phiE_k2_k1(_) for _ in (Q, yQ)]
  P, xP, yP, zP = [Ek1(_) for _ in (P, xP, yP, zP)]
  P, xP, yP, zP = [ndr * _ for _ in (P, xP, yP, zP)]

  ez = zP.tate_pairing(Q, r, k)
  exy = xP.tate_pairing(yQ, r, k)
  if ez == 1 and exy == 1:
    st += [None]
  elif ez == exy:
    st += [1]
  else:
    st += [0]

  # Twist and Tate
  checker = PR2(x2^4-1/a).is_irreducible() and E2.order() % r == 0
  print('%d\t%s\t%s' % (i, st[-1], checker))

print(st)

'''
Sage10 -> faster
[None, None, None, None, None, None, None, 1, 1, 0, None, None, 1, None, None, None, None, None, None, None, 0, 0, 1, None, 1, None, 0, 0, 1, 1, None, None, None, 1, None, 0, None, None, 1, None, 0, None, 1, None, None, None, None, None, None, 0, None, None, None, None, None, 1, None, 1, None, None, None, None, None, None, None, None, None, None, 0, 0, None, None, None, None, None, 0, 0, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, 0, None, 1, None, 0, None, None, None, 0, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, 1, 1, None, 0, None, None, 1, 0, None, None, 1, None, None, None, 0, 0, 0, 0, 0, None, None, 1, 0, None, 1, 1, None, 1, None, None, None, None, None, 1, 1, None, 0, None, 1, None, None, None, 1, None, 0, None, None, None, None, None, None, None, None, 0, 0, None, None, None, 1, 1, 0, None, None, None, 1, None, None, None, None, 1, None, None, None, None, None, None, None, None, 0, 1, None, None, None, 1, None, None, 0, 0, None, None, 1, 1, None, 1, None, 1, None, None, None, None, None, None, 1, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, 0, 0, None, None, 1, None, None, None, 0, 1, None, None, None, None, None, None, 1, 0, None, None, 0, None, 1, None, 0, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, 0, None, None, 1, None, None, None, None, None, None, 1, None, None, None, None, None, 0, None, 0, 1, None, 0, None, 1, None, None, 1, 0, None, None, None, None, None, None, None, None, None, 0, None, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, 0, None, None, None, None, None, 0, None, None, None, None, None, 1, 0, None, None, None, None, None, 1, None, None, None, 1, None, None, None, None, 1, None, 0, None, 1, 1, 0, None, None, None, 0, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, 0, None, None, None, 1, None, None, 0, None, None, None, None, None, 0, None, None, None, None, 1, None, 1, None, None, 1, None, None, 1, None, None, None, 0, 0, 1, None, None, 1, None, None, 1, 1, 0, None, None, None, None, None, None, 0, None, None, None, 0, None, None, None, None, None, None, 0, None, None, None, 1, None, None, None, None, None, None, None, None, 1, None, None, None, None, 0, None, 0, None, 1, 0, None, None, None, 1, None, 1, None, None, None, 1, None, 0, None, None, None, None, None, None, 1, None, None, 1, None, None, 0, None, None, None, None, 1, 0, None, None, None, None, 0, None, None, None, None, 1, None, 0, 0, None, None, None, None, None, 1, None, None, None, None, 0, 1, 1, None, None, None, 0, None, None, 0, None, None, 0, None, None, None, None, None, None, 0, 1, 1, None, None, None, None, None, None, None, None, None, None, None, 1, None, None, None, None, None, None, None, None, None, None, None, 0, None, None, None, None, 0, None, 0, 1, 1, None, None, None, None, None, 1, 1, None, None, None, None, None, 0, None]
'''
```

另外，关于为什么会出现不能做Tate Pairing的原因，也稍微研究了一下

首先一个是，如果要能做同态映射的话，就需要E2E_2E2​是E1E_1E1​的Twist，上面的引文中其实有说到，就需要X4−v∈Fpk/4X^4 - v \in \mathbb{F}_{p^{k/4}}X4−v∈Fpk/4​不可约，对应到题目中即X4−1/a∈Fp2X^4 - 1/a \in \mathbb{F}_{p^{2}}X4−1/a∈Fp2​不可约

![](./images/03.webp)

这个其实可以跟二次剩余类比，差不多就是1/a1/a1/a是非二次剩余，而且扩域开方后依然是非二次剩余，于是如果要把1/a1/a1/a开四次方的话，就要把域扩到Fp8\mathbb{F}_{p^{8}}Fp8​上

个人感觉这样做是为了让点QQQ映射后与点PPP无关，有点像Distortion Maps的感觉

然后另一个原因是需要r ∣ #E2(Fp2)r\ |\ \#E_2(\mathbb{F}_{p^2})r ∣ #E2​(Fp2​)，盲猜这个点QQQ的选取有关，可能需要能够把QQQ弄到rrr阶的子群中？

关于这两点，可以结合代码中的

```python
checker = PR2(x2^4-1/a).is_irreducible() and E2.order() % r == 0
```

反正我自己测试是要符合这两点的才有解

# 外传与Distortion Maps

在查资料的时候，我还发现了另一种偷鸡方法

![](./images/06.webp)

大概意思是，如果e(P,P)=1e(P, P) = 1e(P,P)=1，可以搞一个Distortion Maps ϕ\phiϕ，把PPP映射到ϕ(P)\phi(P)ϕ(P)，然后PPP和ϕ(P)\phi(P)ϕ(P)就不再相关，于是就有e(P,P)≠1e(P, P) \ne 1e(P,P)=1

继续搜索下去，发现针对曲线y2=x3+xy^2 = x^3 + xy2=x3+x，有这样的一种Distortion Maps

![](./images/07.webp)

不过这样的映射需要p≡3(mod4)p \equiv 3 \pmod 4p≡3(mod4)，因为它需要在Fp\mathbb{F}_pFp​中的(−1)(-1)(−1)为非二次剩余

![](./images/08.webp)

这样把(−1)(-1)(−1)开方后，α\alphaα就会扩域到Fp2\mathbb{F}_{p^2}Fp2​中，而这样也会把ϕ(P)\phi(P)ϕ(P)中的yyy坐标扩到Fp2\mathbb{F}_{p^2}Fp2​，最终就可以使得PPP与ϕ(P)\phi(P)ϕ(P)不相关

不过我也不知道这样说对不对，可以参考一下这个Map的另一个引文

![](./images/09.webp)

附一下测试代码：

```python
p = 177777779
assert p % 4 == 3

F1 = GF(p)
F2.<u> = GF(p^2)
E1 = EllipticCurve(F1, [1, 0])
E2 = EllipticCurve(F2, [1, 0])
phiF_1_2 = Hom(F1, F2)(F1.gen().minpoly().roots(F2)[0][0])

def phiE_1_2(P):
  x, y = [phiF_1_2(_) for _ in P.xy()]
  return E2([x, y])

P = E1.random_point()
print(P.weil_pairing(P, P.order()))

def phi1(P):
  x, y = P.xy()
  try:
    alpha = sorted(F2(-1).sqrt(all=True))[0]
  except:
    return None

  return E2([-x, alpha * y])

def e(P, Q):
  return phiE_1_2(P).weil_pairing(phi1(Q), P.order())

print(e(P, 1997*P))
print(e(P, P)^1997)
```

不过因为题目中的ppp是p≡1(mod4)p \equiv 1 \pmod 4p≡1(mod4)，所以就偷鸡失败了

# 挖坑与Miller算法

最后，我还是搞不懂具体在什么情况下Pairing的结果才会是111，所以就挖个坑了

参考[这里](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_point.html)的话，好像只需要研究Tate Pairing就好了，因为如果Tate为111的话那么Weil和Ate好像都是1

然后从数据上看的话，如果

```python
xP._miller_(yP, r)^(p-1) == 1
```

或

```python
P._miller_(Q, r)^(p^2-1) == 1
```

的话，Pairing的结果就是111，因为Tate Pairing的结果是

```python
P._miller_(Q, r)^((p^k-1) / r)
```

而`p - 1`和`p^2 - 1`都是`p^k - 1`的因子

![](./images/10.webp)

不过至于为什么这两种情况会出现，我就不知道了

估计得什么时候有空深入一下Rational Function和Miller’s Algorithm才能知道了

# 总结

哎，dbt！

# 参考文献

1. Silverman J H, Pipher J, Hoffstein J. An introduction to mathematical cryptography[M]. Springer New York, 2014.
2. Guide to pairing-based cryptography[M]. CRC Press, 2017.
3. Miret J M, Sadornil D, Tena J. Elliptic curves with j= 0, 1728 and low embedding degree[J]. International Journal of Computer Mathematics, 2016, 93(12): 2042-2053.
