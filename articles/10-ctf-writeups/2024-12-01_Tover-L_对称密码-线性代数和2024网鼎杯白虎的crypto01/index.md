---
title: 对称密码、线性代数和2024网鼎杯白虎的crypto01
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/2024-wdb-crypto01
published_at: '2024-12-01'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
- writeup
summary: 当对称的每一个部分都是线性的时候，其实可以用线性代数的方法去解.
license: 版权归原作者所有
content_hash: sha256:5de804bf8eab280a5b3728299b0bfc5ca0e517a944f3d6965b31f7dde8341f8d
---

> **原文标题**：对称密码、线性代数和2024网鼎杯白虎的crypto01
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/2024-wdb-crypto01>
> **发布日期**：2024-12-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

当对称的每一个部分都是线性的时候，其实可以用线性代数的方法去解

[@V](https://jayxv.github.io/) 在[他的文章](https://mp.weixin.qq.com/s/2XwLC6E325u5pcgCnJj1lw)里已经总结了三种方法了，那我在这里就在补充一种

PS：同时感谢[@石卡酷](https://sh1k4ku.github.io/)提供的灵感

题目：<CRYPTO01.zip>

审题，直接看`encrypt`函数，就是执行`rounds = 14`轮的

Mi+1=P−1(S(P(Mi))⊕K)M_{i+1} = P^{-1}(S(P(M_i)) \oplus K)
Mi+1​=P−1(S(P(Mi​))⊕K)

其中MiM_iMi​是第iii轮的明文，KKK是密钥

接下来主要做的是分析PPP和SSS这两个操作

# P操作（Permutation）

P操作就是置换（Permutation）操作，即只改变传入数字的二进制比特的位置，不会把0比特变成1比特或把1变成0

位置是怎么改变的由元组`P_permutation`决定，令pip_ipi​为`P_permutation`的第iii个元素，令mim_imi​为消息MMM的第iii个比特的话，这里的P操作就是

P(M):=mi→mpiP(M) := m_i \to m_{p_i}
P(M):=mi​→mpi​​

这个操作肯定是线性的，要用线性代数的方式实现这个操作，只需要实现一个[置换矩阵](https://en.wikipedia.org/wiki/Permutation_matrix)即可

举个栗子（注：这也是Wiki上的例子），假设`P_permutation`是

π=(2,1,3,0)\pi = (2, 1, 3, 0)
π=(2,1,3,0)

根据置换矩阵的性质，其第iii行上只有第πi\pi_iπi​列为111，所以得到的矩阵就是

MP=[0010010000011000]M_P =
\begin{bmatrix}
0 & 0 & 1 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 \\
1 & 0 & 0 & 0 \\
\end{bmatrix}
MP​=⎣⎡​0001​0100​1000​0010​⎦⎤​

简单做个验算，可以得到

[0010010000011000][0123]=[2130]=π\begin{bmatrix}
0 & 0 & 1 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 \\
1 & 0 & 0 & 0 \\
\end{bmatrix}
\begin{bmatrix}
0 \\ 1 \\ 2 \\ 3
\end{bmatrix}
=
\begin{bmatrix}
2 \\ 1 \\ 3 \\ 0
\end{bmatrix}
=
\pi
⎣⎡​0001​0100​1000​0010​⎦⎤​⎣⎡​0123​⎦⎤​=⎣⎡​2130​⎦⎤​=π

对题目中的`P_permutation`构造置换矩阵也是同样的方法，只不过矩阵更大而已

那么现在的P操作就是（令vMv_{M}vM​为明文MMM的二进制向量表达）

P(vM)=Mp⋅vMP(v_M) = M_p \cdot v_M
P(vM​)=Mp​⋅vM​

然后P−1P^{-1}P−1就是PPP的逆操作，这个直接求逆矩阵即可

P−1(vM)=Mp−1⋅vMP^{-1}(v_M) = M_p^{-1} \cdot v_M
P−1(vM​)=Mp−1​⋅vM​

参考代码

```python
flag = b'flag{199999999999997}'
message = pad(flag)
message = [Integer(bytes_to_long(message[i:i+8])) for i in range(0, len(message), 8)]

n = len(P_permutation)
def n2v(m):
    return vector(m.bits() + [0] * (n - m.nbits()))

def v2n(v):
    return Integer(''.join([str(vi) for vi in v[::-1]]), 2)

# Matrix P and Pinv
m = message[0]
MP = matrix(GF(2), n)
for i in range(n):
    MP[i, P_permutation[i]] = 1
MPinv = MP ** (-1)

assert n2v(P(m)) == MP * n2v(m)
assert n2v(P_inv(m)) == MPinv * n2v(m)
```

# S操作（Substitution）

S操作就是替换（Substitution）操作，理论上S操作不应该是线性操作，但是稍微分析一下

令mim_imi​为消息MMM的第iii个比特的话，这里的S操作就是

S(M):=mi→mi ⊕ [(mi−IV & MASKi) ⊕ (mi−IV ∣ MASKi)]S(M) := m_i \to m_i\ \oplus\ [(m_{i-IV}\ \&\ MASK_i)\ \oplus\ (m_{i-IV}\ |\ MASK_i)]
S(M):=mi​→mi​ ⊕ [(mi−IV​ & MASKi​) ⊕ (mi−IV​ ∣ MASKi​)]

看起来有点复杂，先对中括号里面的化简

理论上需要一堆离散数学的运算进行化简，但因为这里只有mi−IVm_{i-IV}mi−IV​和MASKiMASK_iMASKi​两个变量，所以可以偷懒打个真值表

mi−IVMASKi(mi−IV & MASKi) ⊕ (mi−IV ∣ MASKi)000⊕0=0010⊕1=1100⊕1=1111⊕0=0\begin{array}{c|c|c}
m_{i-IV} & MASK_i & (m_{i-IV}\ \&\ MASK_i)\ \oplus\ (m_{i-IV}\ |\ MASK_i) \\
0 & 0 & 0 \oplus 0 = 0 \\
0 & 1 & 0 \oplus 1 = 1 \\
1 & 0 & 0 \oplus 1 = 1 \\
1 & 1 & 1 \oplus 0 = 0 \\
\end{array}
mi−IV​0011​MASKi​0101​(mi−IV​ & MASKi​) ⊕ (mi−IV​ ∣ MASKi​)0⊕0=00⊕1=10⊕1=11⊕0=0​

相同为000不同为111，这就是一个异或操作，所以S操作可以化简为三个东西的异或

S(M):=mi→mi ⊕ mi−IV ⊕  MASKiS(M) := m_i \to m_i\ \oplus\ m_{i-IV}\ \oplus\ \ MASK_i
S(M):=mi​→mi​ ⊕ mi−IV​ ⊕  MASKi​

这里已经可以看出其实S操作是线性的了，不妨把异或操作转换为模222的加法操作，就更明显了

S(M):=mi→mi+mi−IV+ MASKi(mod2)S(M) := m_i \to m_i + m_{i-IV} + \ MASK_i \pmod 2
S(M):=mi​→mi​+mi−IV​+ MASKi​(mod2)

到这里还有一个问题，就是i−IVi-IVi−IV可能会小于000，所以还要做个分类讨论，i−IVi-IVi−IV小于000的时候根据左移补000的性质，要设mi−IV=0m_{i-IV} = 0mi−IV​=0

S(M):=mi→{mi+mi−IV+ MASKi(mod2),i≥IVmi+ MASKi(mod2),i<IVS(M) := m_i \to
\begin{cases}
m_i + m_{i-IV} + \ MASK_i \pmod 2 &, i \ge IV \\
m_i + \ MASK_i \pmod 2 &, i < IV \\
\end{cases}
S(M):=mi​→{mi​+mi−IV​+ MASKi​(mod2)mi​+ MASKi​(mod2)​,i≥IV,i<IV​

这里直接转换为矩阵还真不好转，所以我的做法是把mi+mi−IVm_i + m_{i-IV}mi​+mi−IV​做成一个MSM_SMS​矩阵，然后把后面的`MASK`做成向量vMASKv_{MASK}vMASK​，以

S(vM)≡MS⋅vM+vMASK(mod2)S(v_M) \equiv M_S \cdot v_{M} + v_{MASK} \pmod 2
S(vM​)≡MS​⋅vM​+vMASK​(mod2)

的方式进行运算

MSM_SMS​矩阵的构造也不难，根据公式就是把mim_imi​和mi−IVm_{i-IV}mi−IV​加起来，所以如果i≥IVi \ge IVi≥IV的话把第iii行的第iii和i−IVi - IVi−IV列设为111；如果i<IVi < IVi<IV的话把第iii行设为111即可（这个就不验算了）

参考代码

```python
flag = b'flag{199999999999997}'
message = pad(flag)
message = [Integer(bytes_to_long(message[i:i+8])) for i in range(0, len(message), 8)]

n = len(P_permutation)
def n2v(m):
    return vector(m.bits() + [0] * (n - m.nbits()))

def v2n(v):
    return Integer(''.join([str(vi) for vi in v[::-1]]), 2)

# Matrix S
# m_i+1 = (m_i + m_i-7) + mask_i
m = message[0]
MS = matrix(GF(2), n)
for i in range(n):
    MS[i, i] = 1
    if i >= 7:
        MS[i, i-7] = 1

vmask = n2v(Integer(MASK))
assert n2v(S(m)) == MS * n2v(m) + vmask
```

# 加密操作

到这里就可以重写一下加密操作了

已知加密操作为`rounds = 14`轮的

Mi+1=P−1(S(P(Mi))⊕K)M_{i+1} = P^{-1}(S(P(M_i)) \oplus K)
Mi+1​=P−1(S(P(Mi​))⊕K)

而且根据上面分析可知

P(vM)=Mp⋅vMP−1(vM)=Mp−1⋅vMS(vM)≡MS⋅vM+vMASK(mod2)\begin{aligned}
P(v_M) &= M_p \cdot v_M \\
P^{-1}(v_M) &= M_p^{-1} \cdot v_M \\
S(v_M) &\equiv M_S \cdot v_{M} + v_{MASK} \pmod 2
\end{aligned}
P(vM​)P−1(vM​)S(vM​)​=Mp​⋅vM​=Mp−1​⋅vM​≡MS​⋅vM​+vMASK​(mod2)​

所以重写一下就是

vMi+1=P−1(S(Mp⋅vMi)⊕K)≡P−1((MS⋅Mp⋅vMi+vMASK)⊕K)(mod2)≡P−1(MSMp⋅vMi+vMASK+vK)(mod2)≡Mp−1⋅(MSMp⋅vMi+vMASK+vK)(mod2)≡Mp−1MSMp⋅vMi+Mp−1⋅(vMASK+vK)(mod2)\begin{aligned}
v_{M_{i+1}}
&= P^{-1}(S(M_p \cdot v_{M_i}) \oplus K) \\
&\equiv P^{-1}((M_S \cdot M_p \cdot v_{M_i} + v_{MASK}) \oplus K) \pmod 2 \\
&\equiv P^{-1}(M_S M_p \cdot v_{M_i} + v_{MASK} + v_K) \pmod 2 \\
&\equiv M_p^{-1} \cdot (M_S M_p \cdot v_{M_i} + v_{MASK} + v_K) \pmod 2 \\
&\equiv M_p^{-1}M_S M_p \cdot v_{M_i} + M_p^{-1} \cdot (v_{MASK} + v_K) \pmod 2 \\
\end{aligned}
vMi+1​​​=P−1(S(Mp​⋅vMi​​)⊕K)≡P−1((MS​⋅Mp​⋅vMi​​+vMASK​)⊕K)(mod2)≡P−1(MS​Mp​⋅vMi​​+vMASK​+vK​)(mod2)≡Mp−1​⋅(MS​Mp​⋅vMi​​+vMASK​+vK​)(mod2)≡Mp−1​MS​Mp​⋅vMi​​+Mp−1​⋅(vMASK​+vK​)(mod2)​

不妨令

A=Mp−1MSMpb=Mp−1(vMASK+vK)\begin{aligned}
A &= M_p^{-1}M_S M_p \\
b &= M_p^{-1} (v_{MASK} + v_K)
\end{aligned}
Ab​=Mp−1​MS​Mp​=Mp−1​(vMASK​+vK​)​

的话，就是

vMi+1≡A⋅vMi+b(mod2)v_{M_{i+1}} \equiv A \cdot v_{M_i} + b \pmod 2
vMi+1​​≡A⋅vMi​​+b(mod2)

重复kkk次

vMi+k≡Ak⋅vMi+(∑j=0k−1Aj)b(mod2)v_{M_{i+k}} \equiv A^k \cdot v_{M_i} + (\sum_{j=0}^{k-1} A^j) b \pmod 2
vMi+k​​≡Ak⋅vMi​​+(j=0∑k−1​Aj)b(mod2)

于是得到加密操作为

vC=Enc(vM)≡A14⋅vM+(∑j=014−1Aj)b(mod2)v_C = Enc(v_M) \equiv A^{14} \cdot v_{M} + (\sum_{j=0}^{14-1} A^j) b \pmod 2
vC​=Enc(vM​)≡A14⋅vM​+(j=0∑14−1​Aj)b(mod2)

不妨令d=(∑j=014−1Aj)bd = (\sum_{j=0}^{14-1} A^j) bd=(∑j=014−1​Aj)b，可以进一步化简为

vC≡A14⋅vM+d(mod2)v_C \equiv A^{14} \cdot v_{M} + d \pmod 2
vC​≡A14⋅vM​+d(mod2)

# 解密操作

最后就是解密了

再看一遍加密操作，加密是分组的，每一组是888个字节，而比赛中的flag头是`wdflag{`，就可以知道777个字节，那么只要枚举剩下的一个字节，就可以知道一组明密文对

也就是现在我知道vMv_MvM​和vCv_CvC​，只需要计算

d≡vC−(A14⋅vM)(mod2)d \equiv v_C - (A^{14} \cdot v_{M}) \pmod 2
d≡vC​−(A14⋅vM​)(mod2)

就可以得到一个等效的密钥ddd，后续给定任意的密文组C′C'C′，只需要计算

vM′≡(A14)−1⋅(vC′−d)(mod2)v_{M'} \equiv (A^{14})^{-1} \cdot (v_{C'} - d) \pmod 2
vM′​≡(A14)−1⋅(vC′​−d)(mod2)

即可解密

另外，因为加密时有对消息进行`pad`，所以只需要通过对最后一组解密判断`pad`是否正确，即可知道解出的等效密钥ddd是否正确

参考代码

```python
from sage.all import *
from Crypto.Util.number import *
from hashlib import md5
import string

block_size = 64
rounds = 14

MASK = 0b1110001001111001000110010000100010101111101100101110100001001001
IV = 7

b2i = lambda x: Integer(sum([x[i] * 2**i for i in range(len(x))]))

def pad(x):
    padlen = block_size - len(x) % block_size
    return x + bytes([padlen] * padlen)

def P(x):
    bit_x = x.bits()
    if len(bit_x) < block_size:
        bit_x.extend([0] * (block_size - len(bit_x)))
    bit_x = [bit_x[P_permutation[i]] for i in range(block_size)]
    return b2i(bit_x)

def P_inv(x):
    bit_x = x.bits()
    if len(bit_x) < block_size:
        bit_x.extend([0] * (block_size - len(bit_x)))
    bit_x = [bit_x[inverse_P_permutation[i]] for i in range(block_size)]
    return b2i(bit_x)

def S(x):
    x1 = x
    x2 = x << IV & MASK
    x3 = x << IV & ((1 << block_size) - 1) | MASK
    return x1 ^ x2 ^ x3

def encrypt(message_block, key):
    ret = message_block
    for i in range(rounds):
        print(ret)
        ret = P_inv(S(P(ret)) ^ key)
    return ret

ciphertext = [15556852711617030977, 17425085605625351983, 2506358089440944923, 1278751751083902772, 13156242808241775459, 2735122367365725460, 6194195534313299228, 6194195534313299228]
c = [Integer(ci) for ci in ciphertext]
P_permutation = [51, 44, 35, 24, 50, 59, 31, 58, 57, 7, 23, 10, 47, 6, 60, 18, 37, 56, 1, 36, 55, 14, 49, 0, 28, 40, 45, 25, 29, 19, 15, 26, 17, 54, 2, 8, 48, 42, 11, 32, 3, 61, 30, 22, 52, 12, 62, 9, 33, 4, 27, 53, 34, 20, 43, 41, 13, 39, 5, 46, 16, 21, 38, 63]
inverse_P_permutation = [P_permutation[i] for i in range(block_size)]

n = len(P_permutation)
def n2v(m):
    return vector(m.bits() + [0] * (n - m.nbits()))

def v2n(v):
    return Integer(''.join([str(vi) for vi in v[::-1]]), 2)

# Matrix P and Pinv
MP = matrix(GF(2), n)
for i in range(n):
    MP[i, P_permutation[i]] = 1
MPinv = MP ** (-1)

# Matrix S
# m_i+1 = (m_i + m_i-7) + mask_i
MS = matrix(GF(2), n)
for i in range(n):
    MS[i, i] = 1
    if i >= 7:
        MS[i, i-7] = 1
vmask = n2v(Integer(MASK))

A = MPinv * MS * MP
A14 = A ** rounds
A14inv = A14 ** (-1)

def dec(d, c):
    vm = A14inv * (n2v(c) - d)
    return long_to_bytes(v2n(vm))

vc0 = n2v(c[0])
for s in string.printable:
    m0 = 'wdflag{%s' % s
    m0 = Integer(bytes_to_long(m0.encode()))
    vm0 = n2v(m0)

    d = vc0 - A14 * vm0
    tmp = dec(d, c[-1])
    if tmp[-1] == tmp[-2]:
        print(s)
        break

m = b''.join([dec(d, ci) for ci in c])
print(m)
```

另外，能否直接从ddd中算出一个更准确的密钥呢

当时我试了一下，是不行的

因为

d≡(∑j=014−1Aj)b(mod2)d \equiv (\sum_{j=0}^{14-1} A^j) b \pmod 2
d≡(j=0∑14−1​Aj)b(mod2)

如果要知道vKv_KvK​的话至少需要知道bbb，所以要求∑j=014−1Aj\sum_{j=0}^{14-1} A^j∑j=014−1​Aj的逆

但实际上这个矩阵是不可逆的，也就是说密钥KKK会存在多解

虽然可以使用`solve_right`解出一组特解，但这个特解和真实的密钥也会不一样
