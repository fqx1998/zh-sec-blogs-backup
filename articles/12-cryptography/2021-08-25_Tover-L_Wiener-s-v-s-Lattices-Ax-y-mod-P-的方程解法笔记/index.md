---
title: Wiener's v.s Lattices —— Ax≡y(mod P)的方程解法笔记
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/wieners-lattices-equations
published_at: '2021-08-25'
archived_at: '2026-12-29'
category: 12-cryptography
tags:
- Crypto
- Math
summary: 最近做回以前的题，补了一下Wiener攻击和格攻击的方法，发现在解某些问题（简单的同余方程，如整数版本的NTRU）上是有共通之处的，所以就“顺便”做了下笔记。（个人偏向于用格的方法，所以在格方面的笔记会较多
license: 版权归原作者所有
content_hash: sha256:7b2a149da47104605d1bb20a764f062cc6c33644271f67c5fcdd57f894756127
---

> **原文标题**：Wiener's v.s Lattices —— Ax≡y(mod P)的方程解法笔记
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/wieners-lattices-equations>
> **发布日期**：2021-08-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

（ 原文地址：https://0xffff.one/d/1062-wiener-s-v-s-lattices-ax-b-p-de-fang-cheng-xie-fa-bi-ji ）

# 前言

填一下以前的坑，补习了一下Wiener’s attack和格密码攻击的内容，找到了其中一些共通之处，在这记个笔记（主要做题被暴打了- -

**2021.10.16更新：**

- 如无特殊说明文中假设x,X,y,Y,s...x,X,y,Y,s...x,X,y,Y,s...的是未知量，a,A,b,B,P,...a, A, b, B, P, ...a,A,b,B,P,...的是已知量；其中小写字母表示“小”的数，大写字母表示“大”的数；
- RSA多组密钥用同一个ddd；

**2021.10.18更新：**

- 连分数解方程和求某种格的最短向量的等同关系；
- Wiener’s attack revisited

# 正文

## About Ax≡y(modP)Ax \equiv y \pmod PAx≡y(modP)

这个问题也可等同于：Ax+By=zAx+By=zAx+By=z ；

设有：

Ax≡y mod PAx≡y\ mod\ P
Ax≡y mod P

其中，PPP是素数~~（当然不是素数应该也可以？不过为了方便一些条件的讨论，比如求逆，还是假设素数）~~，AAA是大的数，xxx和yyy是小的数，这里说的大小关系是指（特殊情况下xxx或yyy还可以大一点，后面再说）：

A=Θ(P)x,y≤O(P1/2)A = \Theta(P)\\
x, y ≤ O(P^{1/2})
A=Θ(P)x,y≤O(P1/2)

根据Ax≡y(modP)Ax \equiv y \pmod PAx≡y(modP)，可以写成Ax+kP=yAx+kP=yAx+kP=y或Ax−kP=yAx-kP=yAx−kP=y，易得k≤O(P1/2)k ≤ O(P^{1/2})k≤O(P1/2)（Ax=y+kPAx=y+kPAx=y+kP的话，左右都是≤O(P3/2)≤O(P^{3/2})≤O(P3/2)的量级，PPP是Θ(P)\Theta(P)Θ(P)的，除一下就好了）

现在假设AAA和PPP已知，需要求xxx和yyy，那么根据以往的经验，一条方程中有三个未知数是不可解的，但现在有了大小关系的条件，就有两种方法可以解：

### Wiener’s

现有：

Ax−kP=yAx-kP=y
Ax−kP=y

左右同除xPxPxP：

AP−kx=yxP\frac{A}{P}-\frac{k}{x}=\frac{y}{xP}
PA​−xk​=xPy​

由于有x,y≤O(p1/2)x, y ≤ O(p^{1/2})x,y≤O(p1/2)，即有：

yxP=1xP/y≤12∗x2\frac{y}{xP} = \frac{1}{xP/y} ≤ \frac{1}{2*x^2}
xPy​=xP/y1​≤2∗x21​

于是就有了：

∣AP−kx∣≤12∗x2|\frac{A}{P}-\frac{k}{x}| ≤ \frac{1}{2*x^2}
∣PA​−xk​∣≤2∗x21​

就可以用连分数的方法（好像是Legendre’s theorem，其实Wiener攻击的核心就是连分数的逼近），用A/PA/PA/P逼近求出kkk和xxx（实际是k/gcd(k,x)k/gcd(k,x)k/gcd(k,x)和x/gcd(k,x)x/gcd(k,x)x/gcd(k,x)），进而也解出yyy。（到这步看不懂的话可以翻下面看Wiener’s扩展，逃

### Lattices

现有：

Ax+kP=yAx+kP=y
Ax+kP=y

如果增加一个恒等的式子：

x∗1+k∗0=xxA+kP=yx*1+k*0=x\\
xA+kP=y
x∗1+k∗0=xxA+kP=y

就可以构造出：

(x,k)∗[1A0P]=(x,y)(x, k)*\begin{bmatrix} 1 & A \\ 0 & P \\ \end{bmatrix} = (x, y)
(x,k)∗[10​AP​]=(x,y)

令上面的东西记为：

v∗M=wv*M=w
v∗M=w

还记得有x,y≤O(P1/2)x, y ≤ O(P^{1/2})x,y≤O(P1/2)，即可以算出：

∥w∥=(x2+y2)1/2≤O(P1/2)=2P1/2=2det(M)1/2≈σ(M)\|w\| = (x^2+y^2)^{1/2} ≤ O(P^{1/2}) = \sqrt{2}P^{1/2} = \sqrt{2}det(M)^{1/2} ≈ \sigma(M)
∥w∥=(x2+y2)1/2≤O(P1/2)=2​P1/2=2​det(M)1/2≈σ(M)

所以www有很大概率为MMM里的最短向量，使用LLL算法reduce后可求出最短向量，即解出w′=(x,y)w'=(x, y)w′=(x,y) 。（到这步看不懂的话可以翻下面看Latticces扩展，逃

### 更紧的界

上面考虑的都是x=Θ(y)x=\Theta (y)x=Θ(y)的情况，如果 x=o(y)x=o(y)x=o(y) 或者 y=o(x)y=o(x)y=o(x) 呢。首先假设：

x=Θ(Pα)y=Θ(Pβ)x = \Theta(P^\alpha) \\
y = \Theta(P^\beta)
x=Θ(Pα)y=Θ(Pβ)

根据上面构造出的v∗M=wv*M=wv∗M=w：

(x,k)∗[1A0P]=(x,y)(x, k)*\begin{bmatrix} 1 & A \\ 0 & P \\ \end{bmatrix} = (x, y)
(x,k)∗[10​AP​]=(x,y)

有：

w≈(Pα,Pβ)w ≈ (P^\alpha, P^\beta)
w≈(Pα,Pβ)

推算一下的话可知道，www的长度其实是由“最大”的元素决定的，就是说假设$ \alpha>\beta$的话，有：

∥w∥≈2 Pα\|w\| ≈ \sqrt{2}\ P^\alpha
∥w∥≈2​ Pα

也就是如果对www和MMM的第二列同乘一个ccc，使得a=Θ(cb)a=\Theta(cb)a=Θ(cb)的话，www的长度不会有太大变化，但det(M)det(M)det(M)会明显变大，即σ\sigmaσ会变大，推一下可知大概是c≈Pα−βc \approx P^{\alpha-\beta}c≈Pα−β。根据这个思路，可构造对角矩阵DDD：

D=[100Pα−β]D = \begin{bmatrix} 1 & 0 \\ 0 & P^{\alpha-\beta} \\ \end{bmatrix}
D=[10​0Pα−β​]

然后计算得到：

∥wD∥≈2 Pασ(MD)≈2 P1/2+α−β2\|wD\| ≈ \sqrt{2}\ P^\alpha \\
\sigma(MD) ≈ \sqrt{2}\ P^{1/2+\frac{\alpha-\beta}{2}}
∥wD∥≈2​ Pασ(MD)≈2​ P1/2+2α−β​

要能用Lattices的方法算的话，即：

α<12+α−β2α+β<1\alpha < \frac{1}{2}+\frac{\alpha-\beta}{2} \\
\alpha+\beta < 1
α<21​+2α−β​α+β<1

也就是 xy≤Θ(P)xy≤\Theta(P)xy≤Θ(P)即可，也就是xxx和yyy一个小一点的话，另一个就可以大一点。$ \alpha<\beta$的情况也一样。

### 例题

这里用[IMC]7.1节的"NTRU toy scheme"来作例子：

![](./images/01.webp)

根据题目的信息可以推出：

fh≡g mod ph=Θ(q)f,g≤O(q1/2)fh≡g\ mod\ p\\
h = \Theta(q)\\
f, g ≤ O(q^{1/2})
fh≡g mod ph=Θ(q)f,g≤O(q1/2)

Wiener’s做法：

```python
#!/usr/bin/env sage
from Crypto.Util import number

BITS = 128
q = number.getPrime(BITS)
#f = number.getRandomRange(2, floor((q//2)^(1/2)))
#g = number.getRandomRange(2, floor((q//2)^(1/2)))
f = Integer(randint(2, floor((q//2)^(1/2))))
g = Integer(randint(2, floor((q//2)^(1/2))))
h = (f.inverse_mod(q)*g) % q

print('q = %s' % q)
print('f = %s' % f)
print('g = %s' % g)
print('h = %s' % h)

# debug
k = (f*h-g)//q
assert (f*h)%q == f*h-k*q
print((h/q-k/f) < 1/(2*f^2))
# end debug

f2 = f
g2 = g
N = 20000
fra = (h/q).n(N).exact_rational().continued_fraction()
for i in range(len(fra)):
    k = fra.numerator(i)
    f = fra.denominator(i)

    if f<=floor((q//2)^(1/2)) and f*h-k*q==(f*h)%q:
        g = f*h-k*q
        if g <= floor((q//2)^(1/2)):
            print(f2==f and g2==g, f, g)
```

在实践时搞出来的f和g有时会是原f和g的某个倍数（或整除），虽然还是符合fh≡g mod pfh≡g\ mod\ pfh≡g mod p

Lattices做法：

```python
#!/usr/bin/env sage
from Crypto.Util import number

BITS = 128
q = number.getPrime(BITS)
#f = number.getRandomRange(2, floor((q//2)^(1/2)))
#g = number.getRandomRange(2, floor((q//2)^(1/2)))
f = Integer(randint(2, floor((q//2)^(1/2))))
g = Integer(randint(2, floor((q//2)^(1/2))))
h = (f.inverse_mod(q)*g) % q

print('q = %s' % q)
print('f = %s' % f)
print('g = %s' % g)
print('h = %s' % h)

M = matrix([
    [1, h],
    [0, q]
    ])

# debug
k = -(f*h-g)//q
assert (f*h)%q == f*h+k*q
a = vector(ZZ, [f, k])
b = vector(ZZ, [f, g])
assert a*M == b
lenB = (b*b)^(1/2)
detM = M.det()
print(lenB.n(10) <= ((detM)^(1/2)).n(10))
# end debug

f2 = f
g2 = g
L = M.LLL()
b = vector(ZZ, L[0])
f = abs(b[0])
g = abs(b[1])
print(f2==f and g2==g, f, g)
```

同样还是会有倍数的问题，但其实两个方法的倍数都很小，还是可以爆破出来（如果有条件爆破的话-

## What about Aixi≡Y(modP)A_ix_i \equiv Y \pmod PAi​xi​≡Y(modP) ？

~~(前两天被吊打的hws)~~
如果是YYY是未知大数的情况怎么样呢，即：

Aixi≡Y(modP)Ai,Y=Θ(P)xi≤O(Pαi)A_ix_i \equiv Y \pmod P \\
A_i, Y = \Theta(P)\\
x_i ≤ O(P^{\alpha_i})
Ai​xi​≡Y(modP)Ai​,Y=Θ(P)xi​≤O(Pαi​)

知道AiA_iAi​和PPP，求xix_ixi​和YiY_iYi​。如果有多组这样的式子的话是可以转化成Ax≡y(modP)Ax \equiv y \pmod PAx≡y(modP)的情况的。

先来看一下xiY=Ai(modP)x_iY=A_i \pmod Pxi​Y=Ai​(modP)的情况：

x1Y≡A1(modP)x2Y≡A2(modP)x_1Y \equiv A_1 \pmod P \\
x_2Y \equiv A_2 \pmod P
x1​Y≡A1​(modP)x2​Y≡A2​(modP)

可以推出（不排版了，能看懂就好-）：

x′=(A1Y−1≡x1(modP))      ≤O(Pα1)y′=(A2Y−1≡x2(modP))      ≤O(Pα2)A′=(A1−1A2≡x1−1x2(modP))      =Θ(P)x' = (A_1Y^{-1} \equiv x_1 \pmod P)\ \ \ \ \ \ ≤ O(P^{\alpha_1}) \\
y' = (A_2Y^{-1} \equiv x_2 \pmod P)\ \ \ \ \ \ ≤ O(P^{\alpha_2}) \\
A' = ({A_1}^{-1}A_2 \equiv {x_1}^{-1}x_2 \pmod P)\ \ \ \ \ \ =\Theta(P)
x′=(A1​Y−1≡x1​(modP))      ≤O(Pα1​)y′=(A2​Y−1≡x2​(modP))      ≤O(Pα2​)A′=(A1​−1A2​≡x1​−1x2​(modP))      =Θ(P)

即可消去未知大数YYY：

A′x′≡y′(modP)A'x' \equiv y' \pmod P
A′x′≡y′(modP)

再来看回Aixi≡Y(modP)A_ix_i \equiv Y \pmod PAi​xi​≡Y(modP)，其实只要稍微转化成：

xiY−1≡Ai−1(modP)x_iY^{-1} \equiv A_i^{-1} \pmod P
xi​Y−1≡Ai−1​(modP)

就是上面的情况。

## What about Aixi≡Yi(modP)A_ix_i \equiv Y_i \pmod PAi​xi​≡Yi​(modP) ？

按照上面的经验，要解这东西，就要消去YiY_iYi​，但我目前没有找到消去的方法，所以暂时不会解（？？？

## What about ∑i=1nAixi≡y(modP)\sum_{i=1}^{n} A_ix_i \equiv y \pmod P∑i=1n​Ai​xi​≡y(modP)

这个问题也可等同于： ∑i=1nAixi=y\sum_{i=1}^{n} A_ix_i = y∑i=1n​Ai​xi​=y ；

∑i=1nAixi≡y(modP)∑i=1nAixi+kP=y (x1,x2,...,xn,k)(10⋯0A101⋯0A2⋮⋮⋱⋮⋮00⋯1An00⋯0P)=(x1,x2,...,xn,y) \sum_{i=1}^{n} A_ix_i \equiv y \pmod P \\
\sum_{i=1}^{n} A_ix_i + kP = y \\
\ \\
(x_1, x_2, ..., x_n, k)
\begin{pmatrix}
1 & 0 & \cdots & 0 & A_1 \\
0 & 1 & \cdots & 0 & A_2 \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & \cdots & 1 & A_n \\
0 & 0 & \cdots & 0 & P \\
\end{pmatrix} \\
= (x_1, x_2, ..., x_n, y)\\
\ \\
i=1∑n​Ai​xi​≡y(modP)i=1∑n​Ai​xi​+kP=y (x1​,x2​,...,xn​,k)⎝⎛​10⋮00​01⋮00​⋯⋯⋱⋯⋯​00⋮10​A1​A2​⋮An​P​⎠⎞​=(x1​,x2​,...,xn​,y)

记上式为vM=wvM=wvM=w；记xmax=max(xi)x_{max} = max(x_i)xmax​=max(xi​)，有：

σ(M)≈n+1 P1/(n+1)∥w∥≈n+1 xmax\sigma(M) ≈ \sqrt{n+1}\ P^{1/(n+1)} \\
\|w\| ≈ \sqrt{n+1}\ x_{max}
σ(M)≈n+1​ P1/(n+1)∥w∥≈n+1​ xmax​

所以只要有 xmax≤O(P1/(n+1))x_{max}≤O(P^{1/(n+1)})xmax​≤O(P1/(n+1)) 就可解 xix_ixi​ ；这里同样可以用乘上一个对角阵DDD的方法尽量把σ(M)\sigma(M)σ(M)放大，跟“更紧的界”里说的一样所以略了（后面大部分方法都是适用的）。

PS：这个矩阵跟解背包密码（Knapsacks）的那个矩阵有点像，但又不完全像，因为两个问题其实就有点像，但又不完全像（逃

## What about ∑i=1nAixi≡B(modP)\sum_{i=1}^{n} A_ix_i \equiv B \pmod P∑i=1n​Ai​xi​≡B(modP)

这个问题也可等同于：∑i=1nAixi=B\sum_{i=1}^{n} A_ix_i = B∑i=1n​Ai​xi​=B ；

如果现在等式右边是大数BBB，而且BBB已知的话，就是背包密码（Knapsacks）的解法了：

∑i=1nAixi≡B(modP)∑i=1nAixi+kP−B=0 (x1,x2,...,xn,k，−1)(100⋯00A1010⋯00A2001⋯00A3⋮⋮⋮⋱⋮⋮⋮000⋯10An000⋯01P111⋯11B)=(x1−1,x2−1,...,xn−1,k−1,0) \sum_{i=1}^{n} A_ix_i \equiv B \pmod P \\
\sum_{i=1}^{n} A_ix_i + kP - B = 0 \\
\ \\
(x_1, x_2, ..., x_n, k， -1)
\begin{pmatrix}
1 & 0 & 0 & \cdots & 0 & 0 & A_1 \\
0 & 1 & 0 & \cdots & 0 & 0 & A_2 \\
0 & 0 & 1 & \cdots & 0 & 0 & A_3 \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 1 & 0 & A_n \\
0 & 0 & 0 & \cdots & 0 & 1 & P \\
1 & 1 & 1 & \cdots & 1 & 1 & B \\
\end{pmatrix} \\
= (x_1-1, x_2-1, ..., x_n-1, k-1, 0)\\
\ \\
i=1∑n​Ai​xi​≡B(modP)i=1∑n​Ai​xi​+kP−B=0 (x1​,x2​,...,xn​,k，−1)⎝⎛​100⋮001​010⋮001​001⋮001​⋯⋯⋯⋱⋯⋯⋯​000⋮101​000⋮011​A1​A2​A3​⋮An​PB​⎠⎞​=(x1​−1,x2​−1,...,xn​−1,k−1,0)

记上式为vM=wvM=wvM=w；记xmax=max(xi)x_{max} = max(x_i)xmax​=max(xi​)，有：

σ(M)≈n+2 P1/(n+2)∥w∥≈n+2 xmax\sigma(M) ≈ \sqrt{n+2}\ P^{1/(n+2)} \\
\|w\| ≈ \sqrt{n+2}\ x_{max}
σ(M)≈n+2​ P1/(n+2)∥w∥≈n+2​ xmax​

注意到这里其实www的最后一个元素是000，所以如果MMM的最后一列和www的最后一个元素同乘一个超大的CCC的话（即MMM和www同乘一个对角阵DDD，DDD的对角线上的最右下一个是CCC，其他是111），det(M)det(M)det(M)会变大，而www则不变，可以得到：

σ(MD)≈n+2 (CP)1/(n+2)∥wD∥≈n+2 xmax\sigma(MD) ≈ \sqrt{n+2}\ (CP)^{1/(n+2)} \\
\|wD\| ≈ \sqrt{n+2}\ x_{max}
σ(MD)≈n+2​ (CP)1/(n+2)∥wD∥≈n+2​ xmax​

所以如果CCC足够大的话，就会有∥wD∥≤σ(MD)\|wD\| ≤ \sigma(MD)∥wD∥≤σ(MD)，即可解 xix_ixi​（理论上

## What about Aixi≡yi(mod(P+s))A_ix_i \equiv y_i \pmod {(P+s)}Ai​xi​≡yi​(mod(P+s))

现在假设模数未知，但可以拆成(P+s)(P+s)(P+s)，PPP已知，sss未知但很“小”：

Ai=Θ(P)xi≤O(Pα)yi≤O(Pβ)s≤O(Pγ)A_i = \Theta(P) \\
x_i ≤ O(P^\alpha) \\
y_i ≤ O(P^\beta) \\
s ≤ O(P^\gamma)
Ai​=Θ(P)xi​≤O(Pα)yi​≤O(Pβ)s≤O(Pγ)

比如RSA中，ϕ(N)\phi(N)ϕ(N)并不知道，但会知道 N=ϕ(N)+(1−(p+q))N=\phi(N)+(1-(p+q))N=ϕ(N)+(1−(p+q))，用类似 扩展维纳攻击[HS99] 的方法可以用(P+s)(P+s)(P+s)代替原来的模数，然后用格的方法做，但需要的xxx和yyy要更小。~~（其实这部分就是在讲扩展维纳攻击）~~

假设现在是有两组的情况：

A1x1≡y1(mod(P+s))A2x2≡y2(mod(P+s))A_1x_1 \equiv y_1 \pmod {(P+s)} \\
A_2x_2 \equiv y_2 \pmod {(P+s)}
A1​x1​≡y1​(mod(P+s))A2​x2​≡y2​(mod(P+s))

拆开：

A1x1+k1P=y1−k1s        ①A2x2+k2P=y2−k2s        ②A_1x_1+k_1P = y_1-k_1s \ \ \ \ \ \ \ \ ① \\
A_2x_2+k_2P = y_2-k_2s \ \ \ \ \ \ \ \ ②
A1​x1​+k1​P=y1​−k1​s        ①A2​x2​+k2​P=y2​−k2​s        ②

可以看到①和②两个方程的未知数很不一样，即很难构造像之前的线性方程，但是看一下①*②的式子：

(A1x1+k1P)(A2x2+k2P)=A1A2x1x2+A1Px1k2+A2Px2k1+P2k1k2(A_1x_1+k_1P)(A_2x_2+k_2P) = A_1A_2x_1x_2+A_1Px_1k_2+A_2Px_2k_1+P^2k_1k_2
(A1​x1​+k1​P)(A2​x2​+k2​P)=A1​A2​x1​x2​+A1​Px1​k2​+A2​Px2​k1​+P2k1​k2​

通过①∗k2①*k_2①∗k2​和②∗k1②*k_1②∗k1​的方式，构造出来的未知数不会比①*②中的多，于是就可以构造出下面四条方程（构造时尽量弄成上三角的矩阵）：

1. 恒等式引入k1k2k_1k_2k1​k2​

k1k2=k1k2k_1k_2 = k_1k_2
k1​k2​=k1​k2​

2. ①∗k2①*k_2①∗k2​

A1x1k2+k1Pk2=(y1−k1s)k2A_1x_1k_2+k_1Pk_2 = (y_1-k_1s)k_2
A1​x1​k2​+k1​Pk2​=(y1​−k1​s)k2​

3. ①∗k2−②∗k1①*k_2-②*k_1①∗k2​−②∗k1​

A1x1k2−A2x2k1=(y1k2−k1sk2)−(y2k1−k2sk1)=y1k2−y2k1A_1x_1k_2-A_2x_2k_1 = (y_1k_2-k_1sk_2)-(y_2k_1-k_2sk_1) = y_1k_2-y_2k_1
A1​x1​k2​−A2​x2​k1​=(y1​k2​−k1​sk2​)−(y2​k1​−k2​sk1​)=y1​k2​−y2​k1​

4. ①*②

A1A2x1x2+A1Px1k2+A2Px2k1+P2k1k2=(y1−k1s)(y2−k2s)A_1A_2x_1x_2+A_1Px_1k_2+A_2Px_2k_1+P^2k_1k_2 = (y_1-k_1s)(y_2-k_2s)
A1​A2​x1​x2​+A1​Px1​k2​+A2​Px2​k1​+P2k1​k2​=(y1​−k1​s)(y2​−k2​s)

重点关注第3条，很巧妙地把右边的sk1k2sk_1k_2sk1​k2​消去了，使得α\alphaα或β\betaβ可以更大一点，这也是扩展维纳攻击ddd的大小比普通维纳攻击d的大小大一点的原因（吗？

于是就有：

(k1k2,x1k2,x2k1,x1x2)(1P0P20A1A1A1P00−A2A2P000A1A2)=(k1k2,(y1−k1s)k2,y1k2−y2k1,(y1−k1s)(y2−k2s))(k_1k_2, x_1k_2, x_2k_1, x_1x_2)
\begin{pmatrix}
1 & P & 0 & P^2 \\
0 & A_1 & A_1 & A_1P \\
0 & 0 & -A_2 & A_2P \\
0 & 0 & 0 & A_1A_2
\end{pmatrix} \\
=(k_1k_2, (y_1-k_1s)k_2, y_1k_2-y_2k_1, (y_1-k_1s)(y_2-k_2s))
(k1​k2​,x1​k2​,x2​k1​,x1​x2​)⎝⎛​1000​PA1​00​0A1​−A2​0​P2A1​PA2​PA1​A2​​⎠⎞​=(k1​k2​,(y1​−k1​s)k2​,y1​k2​−y2​k1​,(y1​−k1​s)(y2​−k2​s))

记作vM=wvM=wvM=w，跟之前同样的方法构造DDD把www弄齐次（这里先假设 α+γ≥β\alpha+\gamma \ge \betaα+γ≥β，即www最大元素约为P2α+2γP^{2\alpha+2\gamma}P2α+2γ）：

w≈(P2α,P2α+γ,Pα+β,P2α+2γ)D=(P2γ0000Pγ0000Pα−β+2γ00001)w ≈ (P^{2\alpha}, P^{2\alpha+\gamma}, P^{\alpha+\beta}, P^{2\alpha+2\gamma}) \\
D =
\begin{pmatrix}
P^{2\gamma} & 0 & 0 & 0 \\
0 & P^{\gamma} & 0 & 0 \\
0 & 0 & P^{\alpha-\beta+2\gamma} & 0 \\
0 & 0 & 0 & 1
\end{pmatrix} \\
w≈(P2α,P2α+γ,Pα+β,P2α+2γ)D=⎝⎛​P2γ000​0Pγ00​00Pα−β+2γ0​0001​⎠⎞​

可以计算：

σ(MD)≈2P1+5γ+α−β4∥wD∥≈2P2α+2γ\sigma(MD) ≈ 2P^{1+\frac{5\gamma+\alpha-\beta}{4}} \\
\|wD\| ≈ 2P^{2\alpha+2\gamma}
σ(MD)≈2P1+45γ+α−β​∥wD∥≈2P2α+2γ

要最短向量为www即：

∥wD∥≤σ(MD)2α+2γ≤1+5γ+α−β47α+β+3γ≤4\|wD\| ≤ \sigma(MD) \\
2\alpha+2\gamma ≤ 1+\frac{5\gamma+\alpha-\beta}{4} \\
7\alpha+\beta+3\gamma ≤ 4
∥wD∥≤σ(MD)2α+2γ≤1+45γ+α−β​7α+β+3γ≤4

在扩展维纳攻击中是β=0\beta=0β=0，γ=1/2\gamma=1/2γ=1/2，所以算出α≤5/14\alpha≤5/14α≤5/14。

另外，在假设 α+γ<β\alpha+\gamma<\betaα+γ<β 的情况下，推出：α+β≤1\alpha+\beta ≤ 1α+β≤1，即和之前一样 。

可以看出上面的情况α\alphaα和β\betaβ的系数和都是右边的两倍，而且还引入了γ\gammaγ，所以在α≈β\alpha≈\betaα≈β的情况下，α\alphaα和β\betaβ都需要更小（不会比已知(P+s)(P+s)(P+s)的解法更优）。

## What about aiX≡yi(mod(Pi+si))a_iX \equiv y_i \pmod {(P_i+s_i)}ai​X≡yi​(mod(Pi​+si​))

这个问题也可等同于：aiX+Biyi=zia_iX + B_iy_i = z_iai​X+Bi​yi​=zi​ ；（其实好像和上一个也有点像？）

RSA多组密钥用同一个ddd的情况，只不过那是eid≡1(modni)e_id \equiv 1 \pmod {n_i}ei​d≡1(modni​)；现知道ai、Pia_i、P_iai​、Pi​，其他未知，有：

X,Pi=Θ(P)ai≤O(Pα)yi≤O(Pβ)si≤O(Pγ)α,β,γ<1aiX≡yi(mod(Pi+si))aiX+kiPi=yi−kisiki≈ai≤O(Pα)X,P_i = \Theta(P) \\
a_i \le O(P^\alpha) \\
y_i \le O(P^\beta) \\
s_i \le O(P^\gamma) \\
\alpha, \beta, \gamma < 1 \\
a_iX \equiv y_i \pmod {(P_i+s_i)} \\
a_iX +k_iP_i = y_i - k_is_i \\
k_i \approx a_i \le O(P^\alpha)
X,Pi​=Θ(P)ai​≤O(Pα)yi​≤O(Pβ)si​≤O(Pγ)α,β,γ<1ai​X≡yi​(mod(Pi​+si​))ai​X+ki​Pi​=yi​−ki​si​ki​≈ai​≤O(Pα)

即可构造：

(X,k1,k2,...,kn)(1a1a2⋯an−1an0P10⋯0000P2⋯00⋮⋮⋮⋱⋮⋮000⋯Pn−10000⋯0Pn)=(X,y1−k1s1,y2−k2s2,...,yn−knsn)(X, k_1, k_2, ..., k_n)
\begin{pmatrix}
1 & a_1 & a_2 & \cdots & a_{n-1} & a_n \\
0 & P_1 & 0 & \cdots & 0 & 0 \\
0 & 0 & P_2 & \cdots & 0 & 0 \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & P_{n-1} & 0 \\
0 & 0 & 0 & \cdots & 0 & P_n \\
\end{pmatrix} \\
= (X, y_1-k_1s_1, y_2-k_2s_2, ..., y_n-k_ns_n)
(X,k1​,k2​,...,kn​)⎝⎛​100⋮00​a1​P1​0⋮00​a2​0P2​⋮00​⋯⋯⋯⋱⋯⋯​an−1​00⋮Pn−1​0​an​00⋮0Pn​​⎠⎞​=(X,y1​−k1​s1​,y2​−k2​s2​,...,yn​−kn​sn​)

记上式为vM=wvM=wvM=w；先假设β≤α+γ≤1\beta \le \alpha+\gamma \le1β≤α+γ≤1，得：

w≈(P,Pα+γ,Pα+γ,...,Pα+γ)D=(10⋯00P1−(α+γ)⋯0⋮⋮⋱⋮00⋯P1−(α+γ))w \approx (P, P^{\alpha+\gamma}, P^{\alpha+\gamma}, ..., P^{\alpha+\gamma}) \\
D =
\begin{pmatrix}
1 & 0 & \cdots & 0 \\
0 & P^{1-(\alpha+\gamma)} & \cdots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & P^{1-(\alpha+\gamma)}
\end{pmatrix} \\
w≈(P,Pα+γ,Pα+γ,...,Pα+γ)D=⎝⎛​10⋮0​0P1−(α+γ)⋮0​⋯⋯⋱⋯​00⋮P1−(α+γ)​⎠⎞​

计算出：

σ(MD)≈n+1Pnn+1+n(1−(α+γ))n+1∥wD∥≈n+1P\sigma(MD) ≈ \sqrt{n+1} P^{\frac{n}{n+1}+\frac{n(1-(\alpha+\gamma))}{n+1}} \\
\|wD\| ≈ \sqrt{n+1} P
σ(MD)≈n+1​Pn+1n​+n+1n(1−(α+γ))​∥wD∥≈n+1​P

要最短向量为www即要符合：

1≤nn+1+n(1−(α+γ))n+1=nn+1(2−(α+γ))1 \le \frac{n}{n+1}+\frac{n(1-(\alpha+\gamma))}{n+1} = \frac{n}{n+1}(2-(\alpha+\gamma))
1≤n+1n​+n+1n(1−(α+γ))​=n+1n​(2−(α+γ))

即：

1/n≤1−(α+γ)1/n \le 1-(\alpha+\gamma)
1/n≤1−(α+γ)

- 若α+γ≤β≤1\alpha+\gamma \le \beta \le1α+γ≤β≤1，同样的方法可算出需符合：

1/n≤1−β1/n \le 1-\beta
1/n≤1−β

- 若β≤1≤α+γ\beta \le 1 \le \alpha+\gammaβ≤1≤α+γ，需符合：

  α+γ≤1−1/n\alpha+\gamma \le 1-1/n
  α+γ≤1−1/n

  因为有1≤α+γ1 \le \alpha+\gamma1≤α+γ，即无解。

## What about Ai=xyi+ziA_i=xy_i+z_iAi​=xyi​+zi​

其实这是ACD问题，参考[GGM16]，和21wmctf的easylsb。

现有（把论文的符号换了一下。。。）：

x=Θ(2α)yi=Θ(2β)zi=Θ(2ρ)ρ<αρ<β↓Ai=Θ(2α+β)x = \Theta(2^\alpha)\\
y_i = \Theta(2^\beta)\\
z_i = \Theta(2^\rho)\\
\rho<\alpha\\
\rho<\beta\\
↓\\
A_i = \Theta(2^{\alpha+\beta})
x=Θ(2α)yi​=Θ(2β)zi​=Θ(2ρ)ρ<αρ<β↓Ai​=Θ(2α+β)

其中[GGM16]第三章中提到一个技巧，AAA是很大的，但是Aiy0−A0yiA_iy_0-A_0y_iAi​y0​−A0​yi​可以减少规模：

Aiy0−A0yi=(xyi+zi)y0−(xy0+z0)yi=y0zi−yiz02α+2β→2β+ρA_iy_0-A_0y_i = (xy_i+z_i)y_0-(xy_0+z_0)y_i = y_0z_i-y_iz_0\\
2^{\alpha+2\beta} → 2^{\beta+\rho}
Ai​y0​−A0​yi​=(xyi​+zi​)y0​−(xy0​+z0​)yi​=y0​zi​−yi​z0​2α+2β→2β+ρ

于是构造：

(y0,y1,...,yn)(RA1A2⋯An0−A00⋯000−A0⋯0⋮⋮⋮⋱⋮000⋯−A0)(n+1)∗(n+1)=(y0R,A1y0−A0y1,...,Any0−A0yn)=(y0R,y0z1−y1z0,...,y0zn−ynz0)(y_0, y_1, ..., y_n)
\begin{pmatrix}
R & A_1 & A_2 & \cdots & A_n \\
0 & -A_0 & 0 & \cdots & 0 \\
0 & 0 & -A_0 & \cdots & 0 \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & -A_0 \\
\end{pmatrix} _{(n+1)*(n+1)} \\
=(y_0R, A_1y_0-A_0y_1, ..., A_ny_0-A_0y_n)\\
=(y_0R, y_0z_1-y_1z_0, ..., y_0z_n-y_nz_0)
(y0​,y1​,...,yn​)⎝⎛​R00⋮0​A1​−A0​0⋮0​A2​0−A0​⋮0​⋯⋯⋯⋱⋯​An​00⋮−A0​​⎠⎞​(n+1)∗(n+1)​=(y0​R,A1​y0​−A0​y1​,...,An​y0​−A0​yn​)=(y0​R,y0​z1​−y1​z0​,...,y0​zn​−yn​z0​)

记上式为vM=wvM=wvM=w，其中设R=2ρR=2^\rhoR=2ρ，这里的RRR的作用其实是上面“更紧的界”里说的要把www配齐次。可以算出：

σ(M)≈n+1 2(n(α+β)+ρ)/(n+1)∥w∥≈n+1 2β+ρ
\sigma(M) ≈ \sqrt{n+1}\ 2^{(n(\alpha+\beta)+\rho)/(n+1)} \\
\|w\| ≈ \sqrt{n+1}\ 2^{\beta+\rho}
σ(M)≈n+1​ 2(n(α+β)+ρ)/(n+1)∥w∥≈n+1​ 2β+ρ

要能用格解，则：

β+ρ≤(n(α+β)+ρ)/(n+1)β≤n(α−rho)\beta+\rho \le (n(\alpha+\beta)+\rho)/(n+1)\\
\beta \le n(\alpha-rho)
β+ρ≤(n(α+β)+ρ)/(n+1)β≤n(α−rho)

在“easylsb”中是n=4,β=α=512,ρ=368n=4, \beta=\alpha=512, \rho=368n=4,β=α=512,ρ=368，512≤4(512−368)=4∗144=576512 \le 4(512-368) = 4*144=576512≤4(512−368)=4∗144=576

(PS：瞎写的，待验证)

## Wiener’s 扩展

现在说的Wiener’s attack指Wiener在[Wiener90]提出的针对RSA的攻击，但其实更多时候说的是他用到的方法，即Legendre’s theorem（其实这里说的也是，也许只是Wiener当时的攻击比较出名？）：

![](./images/02.webp)

就是说如果能找到α\alphaα符合上面的关系的话，那p/qp/qp/q就是α\alphaα那堆连分数里的其中一个，α\alphaα是知道的，所以α\alphaα的连分数可以求出来，ppp和qqq就是α\alphaα某一个连分数的分子和分母（当然也可能会是某个倍数）。

Wiener’s attack说的是在RSA中，当ddd很小时（d<13N1/4d<\frac{1}{3}N^{1/4}d<31​N1/4），可以通过连分数的方法解出ddd。先来看看RSA的密钥生成，ed≡1 mod ϕ(N)ed ≡ 1 \ mod\ \phi(N)ed≡1 mod ϕ(N)，eee是大的，ddd是小的，111是小的，刚好符合上面说的方程大小关系，于是可以：

ed≡1 mod ϕ(N)ed−kϕ(N)=1∣eϕ(N)−kd∣=1dϕ(N)<12d2ed ≡ 1 \ mod\ \phi(N) \\
ed-k\phi(N) = 1 \\
|\frac{e}{\phi(N)}-\frac{k}{d}| = \frac{1}{d\phi(N)} < \frac{1}{2d^2}
ed≡1 mod ϕ(N)ed−kϕ(N)=1∣ϕ(N)e​−dk​∣=dϕ(N)1​<2d21​

好像可以解，但问题在于ϕ(N)\phi(N)ϕ(N)是不知道的，于是需要一些“近似替换”的方法。由于p,q≈O(N1/2)p, q ≈ O(N^{1/2})p,q≈O(N1/2)，所以：

ϕ(N)=(p−1)(q−1)=N−p−q+1≈N\phi(N) = (p-1)(q-1) = N-p-q+1 ≈ N
ϕ(N)=(p−1)(q−1)=N−p−q+1≈N

于是就可以用N来近似ϕ(N)\phi(N)ϕ(N)，由于NNN是知道的就可以求kkk和ddd，但需要一个证明[Bon99 Th.2]：

![](./images/03.webp)

然后就可以愉快地用eee和NNN计算kkk和ddd了。

Wiener’s attack是1990提出来的东西了，所以后来也有了很多改进的版本，用其他的东西近似替换ϕ(N)\phi(N)ϕ(N)，而不是用NNN，比如

![](./images/04.webp)

上面那个是[OP12]里的一个定理：

![](./images/05.webp)

2020的湖湘杯的crypto4就照搬了这个定理（网上找不到writeup，最近拿出来鞭尸x）（原题忘了，只剩个图）

![](./images/06.webp)

wp：

```python
# sage
from gmpy2 import iroot
import libnum

n = 45644374572906696918751526371540317432552767574531146725947197073091284249824311652929876880761183040024642912502639494246699284890420348711755152172125722304276541146638287085067604879135037538874624825231963426170448359129554061563687341132377272549120305441316002675552272436786866637426883885955669
e = 41481590714555165448395765336905824124002290841668481529563451625379681482568747653473952507567741287320305714776744069287119560788311144707988486438017581271859974139810844158857833808782692691546769253874942787868189158458052798618813933937987400708792117152522747046613196233766095230599127585735387
c = 25790054143492912038696919999059363251926853333642241274795090550534183356849875749287324824373062006504574906179764092648413976672912657535347328280694667704633525599132436478280986985933339098397197660180557793681265237430974006426519650760258181942099887311223904706872308373765682748061276137390494
i = 11
j = 2

X = 1000
rho = 11/2
sn = (sqrt(n)).n(X)
sr = (sqrt(rho)).n(X)
sij = (sqrt(i*j)).n(X)

left = e/(n-((i+j)/sqrt(i*j))*sqrt(n)+1)
fra = (left.n(X).exact_rational()).continued_fraction()
print(len(fra))

for i in range(1, len(fra)):
    k = fra.numerator(i)
    d = fra.denominator(i)
    if (e*d-1)%k==0:
        print(k, d)
        x = var('x')
        sol = solve([x^2-(n+1-(e*d-1)/k)*x+n==0], x)
        p = sol[0].right()
        q = sol[1].right()
        if p.is_integer() and q.is_integer():
            print('d = %s' % d)
            print('p = %s' % p)
            print('q = %s' % q)
            print(libnum.n2s(int(pow(c, d, n))))
            break
    #print(i)

# DASCTF{d10a6523ab3c9b26238b523f1a9e3c73}
```

## Lattices 扩展

格（Lattices）的话可以看成是一个向量空间里的一堆点，就是一组基通过“整数”的线性组合“张成”的空间（具体可以看[IMC]的7.4，那里会说得更详细）。

![](./images/07.webp)

这里主要说一下用格解方程的方法和原理。主要用到一个叫Gaussian expected shortest length的东西：

![](./images/08.webp)

就是说，在格LLL中的最短非零向量的长度大概有σ(L)\sigma(L)σ(L)那么长，如果可以构造出整数向量vvv、www和格LLL（其中vvv、www未知，LLL已知），使得：

vL=w∣∣B∣∣≤σ(L)vL = w \\
||B|| ≤ \sigma(L)
vL=w∣∣B∣∣≤σ(L)

的话，www就大概率是LLL的最短向量（第一个式子说明向量www在格LLL中，第二个式子说明www大概率是LLL的最短向量），通过找LLL的最短向量可解出www，通过w∗L−1w*L^{-1}w∗L−1可解vvv。在LLL的维度不大的情况下，用LLL算法可以找到L的最短向量（Sage中可以直接调用，详细原理可以看[IMC]的7.13），LLL算法主要用于把“垂直程度低”的格“reduce”成“垂直程度高”的格，而且reduce后的第一个基即是L的最短向量（见下图性质）。另外格很“垂直”的话，就可以用Babai的算法解CVP问题（略）。

![](./images/09.webp)

总结来说，只要构造出LLL和vL=wvL = wvL=w并且符合∣∣B∣∣≤σ(L)||B|| ≤ \sigma(L)∣∣B∣∣≤σ(L)的关系的话就可以解出vvv和www，然后利用vvv和www中的元素解决其他的问题。在用格攻击密码算法时基本都是这个套路，~~（所以略了）~~

个人感觉**用连分数（Wiener’s）的做法和格（Lattices）的做法应该是等价**的，以下给个不太严谨的证明：

### 能用连分数解的都可以用格解

**Theorem1：** 如果给定a、b、c、da、b、c、da、b、c、d，有：

∣ab−cd∣≤12d2|\frac{a}{b}-\frac{c}{d}| \le \frac{1}{2d^2}
∣ba​−dc​∣≤2d21​

的话，则可以用“上述格的方法”解出ccc和ddd。

**proof：** 上面说的那个式子只是Legendre’s theorem换了一种表述；首先给定一个大小关系：

d=Θ(2α)b=Θ(2β)d = \Theta(2^\alpha) \\
b = \Theta(2^\beta)
d=Θ(2α)b=Θ(2β)

为了拆开绝对值先考虑a/b≥c/da/b \ge c/da/b≥c/d的情况，拆绝对值后左右同乘bdbdbd得：

ad−bc≤b2dad-bc \le \frac{b}{2d}
ad−bc≤2db​

为了方便计算，引入一个sss，即：

s=ad−bc=O(2β−α−1)s = ad-bc = O(2^{\beta-\alpha-1})
s=ad−bc=O(2β−α−1)

于是就可以构造格的表达式：

(d,c)[1a0−b]=(d,s)(d, c)
\begin{bmatrix} 1 & a \\ 0 & -b \\ \end{bmatrix}
= (d, s)
(d,c)[10​a−b​]=(d,s)

记上面式子为vM=wvM=wvM=w，算一下可知w≈(2α,2β−α−1)w \approx (2^\alpha, 2^{\beta-\alpha-1})w≈(2α,2β−α−1)，为了“配平”www，需要做个分类讨论：

- 如果β−1≤2α\beta-1 \le 2\alphaβ−1≤2α，即s≤ds \le ds≤d：这时需要给MMM和www乘上一个对角阵：

  D=[10022α−β+1]D = \begin{bmatrix} 1 & 0 \\ 0 & 2^{2\alpha-\beta+1} \\ \end{bmatrix}
  D=[10​022α−β+1​]

  然后就可以计算出：

  σ(MD)≈2β2+2α−β+12=2α+12∥wD∥≈2α∥wD∥≤σ(MD)\sigma(MD) \approx 2^{\frac{\beta}{2}+\frac{2\alpha-\beta+1}{2}} = 2^{\alpha+\frac{1}{2}} \\
  \|wD\| \approx 2^\alpha \\
  \|wD\| \le \sigma(MD)
  σ(MD)≈22β​+22α−β+1​=2α+21​∥wD∥≈2α∥wD∥≤σ(MD)
- 如果2α<β−12\alpha < \beta-12α<β−1，即d<sd<sd<s：算出的对角阵为：

  D=[2β−2α−1001]D = \begin{bmatrix} 2^{\beta-2\alpha-1} & 0 \\ 0 & 1 \\ \end{bmatrix}
  D=[2β−2α−10​01​]

  然后就是：

  σ(MD)≈2β2+β−2α−12=2β−α−12∥wD∥≈2β−α−1∥wD∥≤σ(MD)\sigma(MD) \approx 2^{\frac{\beta}{2}+\frac{\beta-2\alpha-1}{2}} = 2^{\beta-\alpha-\frac{1}{2}} \\
  \|wD\| \approx 2^{\beta-\alpha-1} \\
  \|wD\| \le \sigma(MD)
  σ(MD)≈22β​+2β−2α−1​=2β−α−21​∥wD∥≈2β−α−1∥wD∥≤σ(MD)

即大概率可以解出w=(d,s)w=(d, s)w=(d,s)，然后v=wM−1v=wM^{-1}v=wM−1解出v=(d,c)v=(d, c)v=(d,c)；

a/b<c/da/b < c/da/b<c/d的情况其实是相似的，只是构造出来的格的表达式为：

(d,c)[1a0−b]=(d,−s)(d, c)
\begin{bmatrix} 1 & a \\ 0 & -b \\ \end{bmatrix}
= (d, -s)
(d,c)[10​a−b​]=(d,−s)

## 能用某种格构造解的都可以用连分数解

**Theorem2：** 假设现在可以构造vM=wvM=wvM=w：

(d,c)[2γa0−b]=(2γd,ad−bc)(d, c)
\begin{bmatrix} 2^\gamma & a \\ 0 & -b \\ \end{bmatrix}
= (2^\gamma d, ad-bc)
(d,c)[2γ0​a−b​]=(2γd,ad−bc)

使得www为MMM中的最短向量，且ad−bc=Θ(2γ+1d)ad-bc=\Theta(2^{\gamma+1} d)ad−bc=Θ(2γ+1d)，则会有：

∣ab−cd∣≤12d2|\frac{a}{b}-\frac{c}{d}| \le \frac{1}{2d^2}
∣ba​−dc​∣≤2d21​

**proof：** 首先给定几个关系：

d=Θ(2α)b=Θ(2β)ad−bc=Θ(2α+γ+1)d = \Theta(2^\alpha) \\
b = \Theta(2^\beta) \\
ad-bc = \Theta(2^{\alpha+\gamma+1})
d=Θ(2α)b=Θ(2β)ad−bc=Θ(2α+γ+1)

最后一个即构造2γ+1=Θ(ad−bcd)2^{\gamma+1} = \Theta(\frac{ad-bc}{d})2γ+1=Θ(dad−bc​)， ~~（为了避免讨论ddd和ad−bcad-bcad−bc的大小问题，可以认为γ\gammaγ可以是负的，但好像这样也要做一些讨论，逃）~~ ；可以计算出：

σ(M)≈2β+γ2∥w∥≈2α+γ+1\sigma(M) \approx 2^{\frac{\beta+\gamma}{2}} \\
\|w\| \approx 2^{\alpha+\gamma+1}
σ(M)≈22β+γ​∥w∥≈2α+γ+1

根据Hermite’s Theorem [IMC Theorem 7.25]，有（大概-）：

∥w∥≤σ(M)\|w\| \le \sigma(M)
∥w∥≤σ(M)

即：

α+γ+1≤β+γ22α+γ+2≤βα+(α+γ+1)≤β−1\alpha+\gamma+1 \le \frac{\beta+\gamma}{2} \\
2\alpha+\gamma+2 \le \beta \\
\alpha+(\alpha+\gamma+1) \le \beta-1
α+γ+1≤2β+γ​2α+γ+2≤βα+(α+γ+1)≤β−1

这个是指数上的关系，可以推出：

d(ad−bc)≤b/2ad−bc≤b2dd(ad-bc) \le b/2 \\
ad-bc \le \frac{b}{2d}
d(ad−bc)≤b/2ad−bc≤2db​

左右同除bdbdbd再加个绝对值：

∣ab−cd∣≤12d2|\frac{a}{b}-\frac{c}{d}| \le \frac{1}{2d^2}
∣ba​−dc​∣≤2d21​

### Wiener’s attack revisited

有了连分数和格的等价后，就可以用格来“复现”一下Wiener攻击了，然后也可以推出一些有趣的结论；

首先根据RSA的性质，会有：

ϕ(N)=(p−1)(q−1)=N−ss=p+q−1=Θ(N1/2)\phi(N) = (p-1)(q-1) = N-s \\
s = p+q-1 = \Theta(N^{1/2})
ϕ(N)=(p−1)(q−1)=N−ss=p+q−1=Θ(N1/2)

最后的s=Θ(N1/2)s=\Theta(N^{1/2})s=Θ(N1/2)是保证RSA安全所必须的，即ppp和qqq的规模要是一样的，不然NNN就有被分解的风险；然后攻击的主要目标是公私钥对：

ed≡1(modϕ(N))ed \equiv 1 \pmod {\phi(N)} \\
ed≡1(modϕ(N))

把上面的代进来：

ed≡1(mod(N−s))ed+k(N−s)=1ed+kN=ks+1ed \equiv 1 \pmod {(N-s)} \\
ed + k(N-s) = 1 \\
ed + kN = ks+1
ed≡1(mod(N−s))ed+k(N−s)=1ed+kN=ks+1

然后就可以构造格了：

(k,d)[N1/2N0e]=(kN1/2,ks+1)(k, d)
\begin{bmatrix} N^{1/2} & N \\ 0 & e \\ \end{bmatrix}
= (kN^{1/2}, ks+1)
(k,d)[N1/20​Ne​]=(kN1/2,ks+1)

这里选择(k,d)(k, d)(k,d)而不是(d,k)(d, k)(d,k)是为了后面“配平”方便（事实上已经配完了-）；记上面式子vM=wvM=wvM=w，记大小关系：

e=Θ(Nα)d=Θ(Nβ)k=Θ(Nα+β−1)s=Θ(N1/2)e = \Theta(N^\alpha) \\
d = \Theta(N^\beta) \\
k = \Theta(N^{\alpha+\beta-1}) \\
s = \Theta(N^{1/2})
e=Θ(Nα)d=Θ(Nβ)k=Θ(Nα+β−1)s=Θ(N1/2)

即可计算出：

σ(M)≈Nα2+14∥w∥≈N(α+β−12)\sigma(M) \approx N^{\frac{\alpha}{2}+\frac{1}{4}} \\
\|w\| \approx N^{(\alpha+\beta-\frac{1}{2})}
σ(M)≈N2α​+41​∥w∥≈N(α+β−21​)

需要∥w∥≤σ(M)\|w\| \le \sigma(M)∥w∥≤σ(M)的话即：

α+β−12≤α2+14\alpha+\beta-\frac{1}{2} \le \frac{\alpha}{2}+\frac{1}{4}
α+β−21​≤2α​+41​

化简：

α+2β≤3/2\alpha+2\beta \le 3/2
α+2β≤3/2

即其实实际会被攻击的界是：

ed2≤N32ed^2 \le N^{\frac{3}{2}}
ed2≤N23​

如果有e=Θ(N)e=\Theta(N)e=Θ(N)的话，才会有现在大多数人认为的d≤N1/4d \le N^{1/4}d≤N1/4；以下给个Demo code，可以拿去玩一下：

```python
# sage
bound = 2/5
bits = 64
while True:  # gen ed = phi+1
  p = random_prime(2^bits)
  q = random_prime(2^bits)
  n = p*q
  phi = (p-1)*(q-1)

  for f in factor(phi+1)[::-1]:
    if f[0] < n^(1/2):
      if f[0] >= n^bound:
        d = f[0]
        break
  else:
    continue
  e = (d*(phi+1))//d^2
  break

print('p = %s' % p)
print('q = %s' % q)
print('n = %s' % n)
print('e = %s' % e)
print('d = %s' % d)

assert d >= n**(bound)     # of course n**(2/5) > n**(1/4)
assert e*d**2 <= n**(3/2)  # the bound with e

N = 10000
fra = (e/n).n(N).exact_rational().continued_fraction()
for i in range(len(fra)):
    k = fra.numerator(i)
    d2 = fra.denominator(i)

    if d2 == d:
      print(d2, d2==d)
```

PS：以上代码生成的是de=ϕ(n)+1de=\phi(n)+1de=ϕ(n)+1，当ededed接近的时候ed2ed^2ed2才会变小，但ddd不会小于N1/2N^{1/2}N1/2

### n-RSA ?

（咕）

# 总结

一个方程里如果知道所有的“大数”（包括未知的“大数”可以消去的情况），可以用Wiener’s（Legendre’s theorem）或格（Lattices）的方法解出未知的“小数”。这里的具体大小关系可能需要计算一下，一般会是 小数≤O((最大数)^{1/小未知数的数量}) （当然，只是一般，-

我个人比较偏向用格的方法（很明显上面写的几乎都是用格的-），感觉格的话会更通用（特别高维的情况），但也不排除自己对Legendre’s theorem那堆东西不是很熟了（逃

另外，遇到不等式的关系时可以多考虑Wiener’s的方法；遇到等式时可以考虑Lattices的方法。

再另外，用两种方法都会有一些 **“玄学”** 问题，首先是上面说过的求出来的两个数可能会和原来有一定的倍数关系；如果用格的话还需要考虑某些格的特殊性，即即使有∥w∥≤σ(M)\|w\| \le \sigma(M)∥w∥≤σ(M)也可能会在那个“Ball”里有很多的短向量，即www有可能只是个短向量而不是最短向量。

# 引用

[IMC] [Hoffstein J, Pipher J, Silverman J H, et al. An introduction to mathematical cryptography[M]. New York: Springer, 2008.](https://www.springer.com/gp/book/9781441926746)
[Wiener90] [M. J. Wiener, Cryptanalysis of short RSA secret exponents", IEEE Transactions on Information Theory, vol. IT(36), pp. 553-558, 1990.](https://ieeexplore.ieee.org/document/54902)
[Bon99] [Boneh D. Twenty years of attacks on the RSA cryptosystem[J]. Notices of the AMS, 1999, 46(2): 203-213.](https://www.ams.org/notices/199902/boneh.pdf)
[OP12] [Ojha N, Padhye S. Weak Keys in RSA over The Work of Blomer & May[J]. Int. J. Netw. Secur., 2012, 14(2): 80-85.](http://ijns.jalaxy.com.tw/contents/ijns-v14-n2/ijns-2012-v14-n2-p80-85.pdf)
[HS99] [Howgrave-Graham N, Seifert J P. Extending Wiener’s attack in the presence of many decrypting exponents[C]//International Exhibition and Congress on Network Security. Springer, Berlin, Heidelberg, 1999: 153-166.](https://link.springer.com/chapter/10.1007/3-540-46701-7_14)
[GGM16] [Galbraith S D, Gebregiyorgis S W, Murphy S. Algorithms for the approximate common divisor problem[J]. LMS Journal of Computation and Mathematics, 2016, 19(A): 58-72.](https://eprint.iacr.org/2016/215.pdf)

[May03] [May A. New RSA vulnerabilities using lattice reduction methods[D]. University of Paderborn, 2003.](https://www.math.uni-frankfurt.de/~dmst/teaching/WS2014/Vorlesung/Alex.May.pdf)

[BD00] [Boneh D, Durfee G. Cryptanalysis of RSA with private key d less than N/sup 0.292[J]. IEEE transactions on Information Theory, 2000, 46(4): 1339-1349.](https://staff.emu.edu.tr/alexanderchefranov/Documents/CMSE491/Fall2019/BonehIEEETIT2000%20Cryptanalysis%20of%20RSA.pdf)

[Gm1y] [密码学硬核笔记——扩展维纳攻击](https://blog.csdn.net/jcbx_/article/details/109306542)

[silent] [基于格的通用私钥攻击（RSA用了同一个d）](https://blog.csdn.net/qq_50258818/article/details/116894866)
