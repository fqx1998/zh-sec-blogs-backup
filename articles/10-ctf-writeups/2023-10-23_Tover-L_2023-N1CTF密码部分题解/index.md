---
title: 2023 N1CTF密码部分题解
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/2023-N1CTF-Crypto-Part
published_at: '2023-10-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
- writeup
summary: 其实就做了两题，题目质量还挺好的.
license: 版权归原作者所有
content_hash: sha256:9271d3969de9ec215cc59fdb9589cf1e1ee75f44b6e6cabc9456506d3225d636
---

> **原文标题**：2023 N1CTF密码部分题解
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/2023-N1CTF-Crypto-Part>
> **发布日期**：2023-10-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

其实就做了两题，题目质量还挺好的。

其他题目先留个坑，以后搞出来了再补

PS：所有题目和WP可以在[官方仓库](https://github.com/Nu1LCTF/n1ctf-2023)中找到

# e2W@rmup

题目：<e2W@rmup.zip>

算是密码签到题？

题目是一个ECDSA签名，搜一下就可以知道ECDSA的签名大概为（令GGG为生成元，曲线的群阶为qqq）：

Sk=dPk=d∗GR=k∗Gr=R.xs≡k−1(H(m)+rd)(modq)Sk = d \\
Pk = d * G \\
R = k * G \\
r = R.x \\
s \equiv k^{-1} (H(m) + rd) \pmod q
Sk=dPk=d∗GR=k∗Gr=R.xs≡k−1(H(m)+rd)(modq)

题目除了kkk是用`nonce_gen(msg_hash, d)`生成，其余运算都跟标准的ECDSA一致，所以基本可以确定是`nonce_gen`的问题

来看看`nonce_gen`，如果令其输入为mmm和ddd，然后令

m=2128mh+mld=2128dh+dlm = 2^{128} m_h + m_l \\
d = 2^{128} d_h + d_l
m=2128mh​+ml​d=2128dh​+dl​

的话，其输出就是

k=2128mh+dhk = 2^{128} m_h + d_h
k=2128mh​+dh​

然后把这些套进sss的话，就是

s≡k−1(m+rd)(modq)s(2128mh+dh)≡m+r(2128dh+dl)(modq)2128smh+sdh≡m+2128rdh+rdl(modq)0≡(m−2128smh)+(2128r−s)dh+rdl(modq)\begin{aligned}
s &\equiv k^{-1} (m + rd) \pmod q \\
s (2^{128} m_h + d_h) &\equiv m + r (2^{128} d_h + d_l) \pmod q \\
2^{128} s m_h + s d_h &\equiv m + 2^{128} r d_h + r d_l \pmod q \\
0 &\equiv (m - 2^{128} s m_h) + (2^{128} r - s) d_h + r d_l \pmod q \\
\end{aligned}
ss(2128mh​+dh​)2128smh​+sdh​0​≡k−1(m+rd)(modq)≡m+r(2128dh​+dl​)(modq)≡m+2128rdh​+rdl​(modq)≡(m−2128smh​)+(2128r−s)dh​+rdl​(modq)​

其中的未知数只有128 bits的dhd_hdh​和dld_ldl​，而qqq是256 bits，所以可以Coppersmith以下，但实际测试dhd_hdh​和dld_ldl​还是不够小

再来看看ddd生成的时候有`d.bit_length() == 256`，所以知道ddd的最高bit是111，令dh=2127+dh′d_h = 2^{127} + d_h'dh​=2127+dh′​，再扔进去Coppersmith，就解出来了

PS：如果还解不出来，可以考虑枚举dhd_hdh​和dld_ldl​的部分比特，根据这个界应该不用枚举多少的比特

参考代码

```python
# Sage

import hashlib
import ecdsa
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Util.number import *

g = ecdsa.NIST256p.generator
order = g.order()

E = g.curve()
p = Integer(E.p())
F = GF(p)
E = EllipticCurve(F, [E.a(), E.b()])
G = E([g.x(), g.y()])
q = Integer(order)

s = 98064531907276862129345013436610988187051831712632166876574510656675679745081
r = 9821122129422509893435671316433203251343263825232865092134497361752993786340
cipher = b'\xf3#\xff\x17\xdf\xbb\xc0\xc6v\x1bg\xc7\x8a6\xf2\xdf~\x12\xd8]\xc5\x02Ot\x99\x9f\xf7\xf3\x98\xbc\x045\x08\xfb\xce1@e\xbcg[I\xd1\xbf\xf8\xea\n-'

msg = b'welcome to n1ctf2023!'
hm = bytes_to_long(hashlib.sha256(msg).digest())
R = E.lift_x(r)
Pk = r.inverse_mod(q) * (s * R - hm * G)

load('./copper.sage')
A = (hm - 2^128 * s * (hm>>128))
B = 2^128 * r - s
C = r
R_ = Integers(q)
P.<dh, dl> = PolynomialRing(R_)
f = A + B * (2^127+dh) + C * dl   # 2^127 -> d is 256 bits (if not work, guess more bits of d...)
res = small_roots(f, [2^127, 2^128], m=5, d=3)
print(res)
dh = Integer(res[0][0])
if dh.nbits() > 127:
  dh = -dh % q
dl = Integer(res[0][1])
if dl.nbits() > 128:
  dl = -dl % q
print(dh, dl)
d = 2^128 * (2^127+dh) + dl
k = 2^128 * (hm>>128) + (2^127+dh)
assert d * G == Pk
assert k * G == R

aes = AES.new(long_to_bytes(d), mode=AES.MODE_ECB)
flag = aes.decrypt(cipher)
print(flag)

'''
[(52519103347694788037353536001474492988, 109657576978117277727118025094273115603), (115792089210356248762697446949407573529912350735155231256607165619890030234162, 115792089210356248762697446949407573529716411746844863233472397944476717552534)]
52519103347694788037353536001474492988 109657576978117277727118025094273115603
b'n1ctf{Wow!__You_bre4k_my_s1gn_chal1enge!!___}\x03\x03\x03'
'''
```

# e20k

题目：<e20k.zip>

如题，是个ZK（零知识证明，Zero-Knowledge Proof），但是前面套了个椭圆曲线做随机数种子

首先需要输入一个椭圆曲线的点作为`ECPrng`的`state`，但`E`的模数是`N`，不为素数，而我们不能在ZN\mathbb{Z}_NZN​上开平方或者解二次方程，即很难在模数NNN的椭圆曲线上找到一个点

所以需要先分解NNN，根据`keygen`，NNN由三个素数组成，不妨令N=pqrN = pqrN=pqr，其中r=2q−1r = 2q-1r=2q−1，也即2q=r+12q = r + 12q=r+1，所以2N=p(2q)r2N = p(2q)r2N=p(2q)r是一个(r+1)(r+1)(r+1)的倍数，于是就很自然（？）地想到[William’s p+1攻击](https://en.wikipedia.org/wiki/Williams%27s_p_%2B_1_algorithm)

根据Wiki上的介绍，只需要找到MMM，满足MMM是(p+1)(p+1)(p+1)的倍数，就可以通过计算gcd(N,VM−2)\text{gcd}(N, V_M - 2)gcd(N,VM​−2)计算出ppp，其中VMV_MVM​是[Lucas sequence](https://en.wikipedia.org/wiki/Lucas_sequence)的第MMM个元素

![](./images/01.webp)

由于这里的2N2N2N是个大整数，所以其实还需要一种快速计算Lucas sequence元素的算法，先来看看Lucas sequence，

![](./images/02.webp)

这不就类似Fibonacci数列吗，于是怼个矩阵运算

[A−110]k[V1V0]≡[Vk+1Vk](modN)\begin{bmatrix}
A & -1 \\
1 & 0
\end{bmatrix}^k
\begin{bmatrix}
V_1 \\ V_0
\end{bmatrix}
\equiv
\begin{bmatrix}
V_{k+1} \\ V_{k}
\end{bmatrix}
\pmod N
[A1​−10​]k[V1​V0​​]≡[Vk+1​Vk​​](modN)

把2N2N2N代入kkk就可以得到V2NV_{2N}V2N​，然后

r=gcd(N,V2N−2)q=r+12p=Nqrr = \text{gcd}(N, V_{2N} - 2) \\
q = \frac{r+1}{2} \\
p = \frac{N}{qr}
r=gcd(N,V2N​−2)q=2r+1​p=qrN​

即可分解NNN

然后找ENE_NEN​上的群元的话，只要先分别在EpE_pEp​、EqE_qEq​和ErE_rEr​上找到对应的群元，然后把他们的x、y坐标分别与(p,q,r)(p, q, r)(p,q,r)做CRT，就可得到ENE_NEN​上对应群元的x、y坐标

但是需要用怎么样的群元呢，所以先接着往下分析，可以看到`prng`主要被用在`Sample`中，如果`signal`被设为`1`的话，就会执行`random.seed(prng.next())`重置`Sample`的随机数种子

到这里的第一个想法是，我知道了种子就可以知道`Sample`后面使用的随机数了，但是`ECPrng.next`的输出中还加了个`self.bias`，是个未知数，所以并没有这么简单

继续分析，可以看到，`Sample`的`signal`被设为`1`的地方只有

```python
self.y = vector(Rq, [Sample(0.3, N, 1) for _ in range(m)])
```

注意这里是`m`个`Sample`都重置了随机种子，所以如果有办法使得`prng.next()`每次都输出一样的值的话，则每次`Sample`都重置为相同的随机种子，于是可以使得向量y\mathbf{y}y的每个元素都一样

PS：当时这个地方没有发现，所以花了很多时间在分析后面的代码，但是要不构造的格太大，要不因为qqq太小导致界不够，都不能攻击成功，最后结论是，后面的ZK应该没有漏洞

再来分析`prng.next()`，令`state`为点SSS的话，`prng.next()`做的就是

Si=4∗Si−1return Si.x+biasS_{i} = 4 * S_{i-1} \\
\text{return } S_{i}.x + b_{ias}
Si​=4∗Si−1​return Si​.x+bias​

这里的S0S_0S0​就是前面输进去的椭圆曲线点，所以有两个方法可以构造出每次`prng.next()`输出相同的值：构造SSS的阶为444使得每次输出单位元，或阶为333使得每次输出SSS,试了一下，构造444阶的话远端的`self.state.xy()[0]`会报错，所以只能选择333阶

构造333阶元素还是需要用CRT，而且需要一个前提条件是EpE_pEp​、EqE_qEq​和ErE_rEr​的阶都是333的倍数，然后分别找出里面的333阶群元做CRT就好了

如果要找EpE_pEp​中的333阶群元，只需要先随机找一个群元PPP，然后计算P′=∣Ep∣3∗PP' = \frac{|E_p|}{3} * PP′=3∣Ep​∣​∗P即可，EqE_qEq​和ErE_rEr​的类似

一顿操作后，就可以在远端的ZK协议中注入一个每个元素都相同的向量y\mathbf{y}y（当然是未知的）

参考代码：

```python
# Sage

from pwn import *
from pow import solve_challenge

def V(k, N, A=5):
  M = matrix(Zmod(N), [
    [A, -1],
    [1, 0]
  ])
  v = vector(Zmod(N), [A, 2])
  vk = M^k * v
  return Integer(vk[1])

def factorN(N):
  A = 5
  while True:
    v2n = V(2*N, N, A)
    g = gcd(v2n-2, N)
    print('[Log] %d - %d' % (A, g))
    if g.nbits() >= 256 and is_prime(g):
      r = g
      q = (r+1) // 2
      p = N // (q * r)
      if p * q * r == N:
        return p, q, r
    A = next_prime(A)

def check_order_k(fN, k):
  p, q, r = fN
  Ep = EllipticCurve(GF(p), [3, 7])
  Eq = EllipticCurve(GF(q), [3, 7])
  Er = EllipticCurve(GF(r), [3, 7])
  for Ex in (Ep, Eq, Er):
    if Ex.order() % k != 0:
      return False
  return True

def EN_random_element_k(fN, k):
  p, q, r = fN
  Ep = EllipticCurve(GF(p), [3, 7])
  Eq = EllipticCurve(GF(q), [3, 7])
  Er = EllipticCurve(GF(r), [3, 7])
  Ps = [(Ex.order() // k) * Ex.random_element() for Ex in (Ep, Eq, Er)]
  x = crt([Integer(Px.xy()[0]) for Px in Ps], [p, q, r])
  y = crt([Integer(Px.xy()[1]) for Px in Ps], [p, q, r])
  return x, y

while True:
  #context.log_level = 'debug'
  rm = remote('121.41.9.20', 6665)

  rm.recvuntil(b') solve ')
  p = rm.recvline()[:-1]
  print('p = %s' % p.decode())
  s = solve_challenge(p.decode()).encode()
  print('s = %s' % s.decode())
  rm.sendline(s)
  rm.recvuntil(b'Correct')

  rm.recvuntil(b'N = ')
  N = Integer(rm.recvline()[:-1].decode())
  print('N = %d' % N)
  fN = factorN(N)
  print('fN = %s' % str(fN))

  if not check_order_k(fN, 3):
    rm.close()
    print('\n'*4)
    continue

  x, y = EN_random_element_k(fN, 3)
  print('x, y = %d, %d' % (x, y))
  rm.sendline(str(x).encode() + b', ' + str(y).encode())

  rm.interactive()
  rm.close()
```

然后来分析下ZK协议

t=AsP             Vy←Sample(0.3)mw=Ay⟶wc←Sample(0.3)⟵cz=sc+y⟶zAz=?tc+w\begin{array}{|l|}
\hline
t = \mathbf{A} \mathbf{s} \\
\hline
\begin{array}{lcl}
\mathrm{P}
& \ \ \ \ \ \ \ \ \ \ \ \ \ &
\mathrm{V} \\
\begin{array}{l}
\mathbf{y} \leftarrow \text{Sample}(0.3)^m \\
w = \mathbf{A} \mathbf{y}
\end{array} & & \\
& \overset{w}{\longrightarrow} & \\
& &
\begin{array}{l}
c \leftarrow \text{Sample}(0.3) \\
\end{array}\\
& \overset{c}{\longleftarrow} & \\
\begin{array}{l}
\mathbf{z} = \mathbf{s} c + \mathbf{y}
\end{array} & & \\
& \overset{\mathbf{z}}{\longrightarrow} & \\
& &
\begin{array}{l}
\mathbf{A} \mathbf{z} \overset{?}{=} t c + w \\
\end{array}\\
\end{array} \\
\hline
\end{array}
t=AsPy←Sample(0.3)mw=Ay​z=sc+y​​             ⟶w​⟵c​⟶z​​Vc←Sample(0.3)​Az=?tc+w​​​​

知道公开的ttt和协议的Transcript (w,c,z)(w, c, \mathbf{z})(w,c,z)，然后主要关注z=sc+y\mathbf{z} = \mathbf{s} c + \mathbf{y}z=sc+y，由于z\mathbf{z}z、s\mathbf{s}s和y\mathbf{y}y都是向量，所以展开就有

zi=sic+yz_i = s_i c + y
zi​=si​c+y

注意，上面一顿操作后，y\mathbf{y}y中元素都一样，令其为yyy

令z\mathbf{z}z最后一个元素为zmz_mzm​的话，就有

zi−zm=(si−sm)csi−sm=(zi−zm)c−1z_i - z_m = (s_i - s_m) c \\
s_i - s_m = (z_i - z_m) c^{-1}
zi​−zm​=(si​−sm​)csi​−sm​=(zi​−zm​)c−1

如果再知道sms_msm​就可以恢复所有的sis_isi​然后恢复s\mathbf{s}s了

再来找找和s\mathbf{s}s有关的变量，就是t=Ast = \mathbf{A} \mathbf{s}t=As，展开一下有

t=A[s1s2⋮sm]=A([s1−sm⋮sm−1−sm0]+[sm⋮smsm])=Asim+sm∑i=1mAit = \mathbf{A}
\begin{bmatrix}
s_1 \\ s_2 \\ \vdots \\ s_m
\end{bmatrix}
=
\mathbf{A} (
\begin{bmatrix}
s_1 - s_m \\ \vdots \\ s_{m-1} - s_m \\ 0
\end{bmatrix} +
\begin{bmatrix}
s_m \\ \vdots \\ s_m \\ s_m
\end{bmatrix})
=
\mathbf{A} \mathbf{s_{im}} + s_m \sum_{i=1}^m A_i
t=A⎣⎡​s1​s2​⋮sm​​⎦⎤​=A(⎣⎡​s1​−sm​⋮sm−1​−sm​0​⎦⎤​+⎣⎡​sm​⋮sm​sm​​⎦⎤​)=Asim​+sm​i=1∑m​Ai​

即有

sm=(t−Asim)(∑i=1mAi)−1s_m = (t - \mathbf{A} \mathbf{s_{im}}) (\sum_{i=1}^m A_i)^{-1}
sm​=(t−Asim​)(i=1∑m​Ai​)−1

最后恢复s\mathbf{s}s然后求出AES密钥解密即可

参考代码：

```python
# Sage
from Crypto.Cipher import AES
from hashlib import md5

with open('./out', 'r') as f:
  exec(f.read())
N, q, m = (256, 4197821, 15)
PRq.<a> = PolynomialRing(Zmod(q))
Rq = PRq.quotient(a^N + 1, 'x')
A = vector(Rq, [Rq(Ai) for Ai in A])
t = Rq(t)
w = Rq(w)
c = Rq(c)
z = vector(Rq, [Rq(zi) for zi in z])
ct = bytes.fromhex(ct)

zm = z[-1]
sim = []
for i in range(m-1):
  sim += [(z[i] - zm) * c^(-1)]
vsim = vector(Rq, sim + [Rq(0)])
sa = sum(list(A))
sm = (t - A * vsim) * sa^(-1)

s = [x + sm for x in sim] + [sm]
s = vector(Rq, s)

aes = AES.new(md5(str(s).encode()).digest(), mode=AES.MODE_ECB)
flag = aes.decrypt(ct)
print(flag)

# b'n1ctf{A_Weak_RSIS_pr0bl3m_H373!!}\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f\x0f'
```

# 总结

菜
