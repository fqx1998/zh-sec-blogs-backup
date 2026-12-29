---
title: ECC
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/ecc
published_at: '2025-03-21'
archived_at: '2026-12-29'
category: 12-cryptography
tags:
- Crypto
- ECC
summary: 椭圆曲线密码学（ECC）是一种基于椭圆曲线数学结构的公钥密码学方法。ECC 的安全性基于椭圆曲线离散对数问题（ECDLP） 椭圆曲线 Weierstrass 曲线 Weierstrass 曲线通常是一个在平面上由关于 $x$
  和 $y$ 的方程定义的曲线，形式通常为 $$ y^2 = x^3 + ax + b $$ !
license: 版权归原作者所有
content_hash: sha256:a57d9782188a68dffbad44a0580cf3c4769f8db7fe5cd24eb4ab2fc67b9c165f
---

> **原文标题**：ECC
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/ecc>
> **发布日期**：2025-03-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

椭圆曲线密码学（ECC）是一种基于椭圆曲线数学结构的公钥密码学方法。ECC 的安全性基于椭圆曲线离散对数问题（ECDLP）

## 椭圆曲线

### Weierstrass 曲线

Weierstrass 曲线通常是一个在平面上由关于 xxx 和 yyy 的方程定义的曲线，形式通常为

y2=x3+ax+by^2 = x^3 + ax + by2=x3+ax+b

![](./images/01.webp)

这样形式的曲线，也通常称为 Weierstrass 曲线。

当这个方程表示的曲线是一条连续的曲线时，当且仅当判别式

Δ=−16(4a3+27b2)≠0\Delta=-16(4a^3+27b^2)\ne 0Δ=−16(4a3+27b2)=0

成立的时候，称该曲线为非奇异曲线，也是密码学中常用的曲线。当判别式为0时，该曲线则被称为奇异曲线。详见这篇文章[ECC中的奇异曲线](https://seandictionary.top/ecc-singular-curve/)。

为了能符合密码学的使用，需要对其变换使得能够在有限群上进行运算，先选出大素数ppp，然后可以定义出在椭圆曲线上的点的加法运算。先定义 0 点为椭圆曲线上的无穷远点，记作 O\mathcal{O}O。对于两个点 PPP 和 QQQ，可以通过以下步骤计算它们的和 R=P+QR = P + QR=P+Q：

1. 连接 PPP 和 QQQ 的直线，找到与椭圆曲线的交点。
2. 该直线与椭圆曲线的第三个交点 R’R’R’。
3. 将 R’R’R’ 关于 xxx 轴对称得到点 RRR 即为 P+QP + QP+Q 的结果。

此外，推广一下能得到当P=QP=QP=Q时，两点的连线即为切线。以及−P=(Px,−Py)-P=(P_x,-P_y)−P=(Px​,−Py​)

那么根据加法运算的定义，可以推导出加法的计算方法

K=yP−yQxP−xQK = \frac{y_P-y_Q}{x_P-x_Q} K=xP​−xQ​yP​−yQ​​
R=P+Q=(K2–xP–xQ,–yP+K(xP–xR))R = P + Q = (K^2 – x_P – x_Q, – y_P + K(x_P – x_R)) R=P+Q=(K2–xP​–xQ​,–yP​+K(xP​–xR​))

当P=QP=QP=Q时

K=3xP2+a2yPK = \frac{3x_P^2 + a}{2y_P} K=2yP​3xP2​+a​

有了加法，就能很简单的推出乘法的计算了。但如果普通的不断加法计算乘法的话，时间复杂度是 O(n)O(n)O(n) 的。于是可以利用二进制来实现快速乘法，这样时间复杂度就能降到 O(log⁡n)O(\log n)O(logn)

例如，计算 (101001)2⋅P(101001)_2\cdot P(101001)2​⋅P 的时候可以计算出 25⋅P2^5\cdot P25⋅P，23⋅P2^3\cdot P23⋅P和20⋅P2^0\cdot P20⋅P 然后相加就是要计算的乘法结果。

相似的，和一般意义上的群有生成元和群阶一样，对于这个椭圆曲线有限群，一样存在生成元，也称为基点，记作 GGG。也存在群阶，记作 nnn。

### Montgomery 曲线

Montgomery 曲线通常是一个在平面上由关于 xxx 和 yyy 的方程定义的曲线，形式通常为

By2=x3+Ax2+xBy^2 = x^3 + Ax^2 + xBy2=x3+Ax2+x

对于该曲线的加法运算有

α=(yQ−yP)xQ−xP\alpha = \frac{(y_Q-y_P)}{x_Q-x_P}α=xQ​−xP​(yQ​−yP​)​ R=P+Q=(Bα2−A−xP−xQ,α(xP−xR)−yP)R = P + Q = (B\alpha^2-A-x_P-x_Q,\alpha(x_P-x_R)-y_P)R=P+Q=(Bα2−A−xP​−xQ​,α(xP​−xR​)−yP​)

同时，Montgomery 曲线也可以转化为 Weierstrass 曲线。对于

By2=x3+Ax2+x↦y2=x3+ax+bBy^2 = x^3 + Ax^2 + x \mapsto y^2 = x^3 + ax + bBy2=x3+Ax2+x↦y2=x3+ax+b (x,y)↦(1Bx+A3B,1By)(x,y) \mapsto \left(\frac{1}{B}x+\frac{A}{3B},\frac{1}{B}y\right)(x,y)↦(B1​x+3BA​,B1​y)

于是有

a=3−A23B2,b=2A3−9A27B3a=\frac{3-A^2}{3B^2},b=\frac{2A^3-9A}{27B^3}a=3B23−A2​,b=27B32A3−9A​

## 椭圆曲线加密

明白椭圆曲线的一些基本概念之后，就可以开始探究 ECC 的原理了

1. 首先选定一个椭圆曲线 EEE 和一个基点 GGG，假设这个椭圆曲线的群阶为 nnn。
2. 选择一个私钥 ddd，计算出公钥 P=dGP = dGP=dG。
3. 公开曲线 EEE、GGG、ppp，以及公钥 PPP
4. **加密**：选取一个随机数 kkk，计算出 Q=kGQ = kGQ=kG 和 C=M+kPC = M + kPC=M+kP，得到加密结果(Q,C)(Q,C)(Q,C)。
5. **解密**：接收方使用私钥 aaa 计算 M=C–dQM = C – dQM=C–dQ，得到明文 MMM。

ECC 的安全性基于椭圆曲线离散对数问题（ECDLP），即给定 PPP 和 QQQ，计算出 ddd 使得 Q=dPQ = dPQ=dP 是一个困难的问题。

但是还是不乏有一些对于较小数情况下的 ECDLP 算法，下文讲讲解常见的三种 DLP 算法。

## 常用算法

ps.下述的算法在不同领域有很多不同的变体但核心思想是一致的

1. 大整数的分解
2. 离散对数的求解
3. 椭圆曲线上的离散对数求解

### BSGS

#### 1.离散对数

对于这样的一个式子gx=h mod mg^x=h\ mod\ mgx=h mod m对于一般暴力算法的复杂度是O(φ(m))O(\varphi(m))O(φ(m))，对于较大m会计算困难。于是有BSGS算法将复杂度减小到O(m)O(\sqrt{m})O(m​)。个人认为其算法思想和MITM攻击类似。

主要操作如下，先将等式变化

gA⌈m⌉−B=h mod mg^{A\left \lceil \sqrt{m}\right \rceil-B}=h\ mod\ mgA⌈m​⌉−B=h mod m

gA⌈m⌉=hgB mod mg^{A\left \lceil \sqrt{m}\right \rceil}=hg^B\ mod\ mgA⌈m​⌉=hgB mod m

对等式右边遍历B(B<m)B(B<\sqrt{m})B(B<m​)并打表，然后遍历等式左侧的A遍历并且找到相同的值，返回解A⌈m⌉−BA\left \lceil \sqrt{m}\right \rceil-BA⌈m​⌉−B

```python
def bsgs(g,h,p):
    tmp = ceil(sqrt(p))
    bs = {}
    for B in range(tmp):
        bs[h*pow(g,B,p)%p] = B
    tmp1 = pow(g,tmp,p)
    for A in range(tmp):
        if pow(tmp1,A,p) in bs:
            return A*tmp - bs[pow(g,tmp*A,p)]
```

修改了一下如果x的大小是已知的可以添加参数x最大值pi来减小复杂度

```python
def bsgs(g,h,p,pi=None):
    if pi is None:
        pi = p
    tmp = ceil(sqrt(pi))
    bs = {}
    for B in range(tmp):
        bs[h*pow(g,B,p)%p] = B
    tmp1 = pow(g,tmp,p)
    for A in range(tmp):
        if pow(tmp1,A,p) in bs:
            return A*tmp - bs[pow(g,tmp*A,p)]
```

#### 2.椭圆曲线

对于Q=xPQ=xPQ=xP，相似的可以得到

P=(a⌈m⌉+b)GP=(a\left \lceil \sqrt{m}\right \rceil+b)GP=(a⌈m​⌉+b)G

P−bG=a⌈m⌉GP-bG=a\left \lceil \sqrt{m}\right \rceil GP−bG=a⌈m​⌉G

同理

```python
def bsgs(G,P,p,pi=None):
    if pi == None:
        pi = p
    tmp = ceil(sqrt(pi))
    bs = {}
    for b in range(tmp):
        bs[P-b*G] = b
    tmp1 = G*tmp
    for a in range(tmp):
        if tmp1*a in bs:
            return a*tmp+bs[tmp1*a]
```

### Pollard rho

这个算法其实有点运用了🐒算法即随机游走

#### 1.大整数分解

🐒算法体现在构造了一个环上的伪随机生成函数例如f(x)=x2+c mod nf(x)=x^2+c\ mod\ nf(x)=x2+c mod n，将这个函数用作递推数列产生不断的随机数。由于是在有限域上所以必定最终随机数会进入循环。易得当x≡yx\equiv yx≡y时，f(x)≡f(y)f(x)\equiv f(y)f(x)≡f(y)。

可以使用 Floted 算法判环。在一个ρ形图中，可以使用两个指针x、y，每次让x前进一步，y 前进两步，如果x和y重合了，就说明有环。同时可以对x，y计算gcd判断来猜测是否存在因数

```python
def pollard_rho(n):
    c = random.randint(1, n-1)
    f = lambda x: (x*x + c) % n

    x, y, d = 0, 0, 1
    while d == 1 or d == n:
        x = f(x)
        y = f(f(y))
        if x == y:
            return pollard_rho(n)
        d = GCD(abs(x - y), n)
    return d
```

拓展一下有这样的分解因数算法

```python
def factor(n):
    factors = []
    while n != 1:
        p = pollard_rho(n)
        times = 0
        while n % p == 0:
            n //= p
            times += 1
        factors.append((p,times))
    return factors
```

#### 2.离散对数

对于gx≡hmod  pg^x\equiv h \mod pgx≡hmodp，类似的使用相似的思想，先令x≡gahbmod  nx\equiv g^ah^b\mod nx≡gahbmodn，我们会试图构造一个关于xxx生成函数，同时使用分区映射（为了快速游走，且满足良好的随机性），将整个群GGG分成数量大致相同的三部分SSS，最终得到这样的生成函数

f(x)=f(φ(a,b))={φ(2a,2b)x∈S1φ(a+1,b)x∈S2φ(a,b+1)x∈S3f(x)=f(\varphi(a,b))=\left\{\begin{matrix} \varphi(2a,2b) & x\in S_1 \\ \varphi(a+1,b) & x\in S_2 \\ \varphi(a,b+1) & x\in S_3 \\ \end{matrix}\right.f(x)=f(φ(a,b))=⎩⎨⎧​φ(2a,2b)φ(a+1,b)φ(a,b+1)​x∈S1​x∈S2​x∈S3​​

然后同样的使用 Floted 算法判环，寻找到φ(a1,b1)=φ(a2,b2)\varphi(a_1,b_1)=\varphi(a_2,b_2)φ(a1​,b1​)=φ(a2​,b2​)，基于对xxx的构造，可以推导出

φ(a1,b1)≡φ(a2,b2)mod  p⇒ga1hb1≡ga2hb2mod  p⇒ga1−a2≡gx(b2−b1)mod  p⇒x≡a1−a2b2−b1mod  ord(g)\begin{matrix} & \varphi(a_1,b_1) & \equiv & \varphi(a_2,b_2) & \mod p \\ \Rightarrow & g^{a_1}h^{b_1} & \equiv & g^{a_2}h^{b_2} & \mod p \\ \Rightarrow & g^{a_1-a_2} & \equiv & g^{x(b_2-b_1)} & \mod p \\ \Rightarrow & x & \equiv & \frac{a_1-a_2}{b_2-b_1} & \mod ord(g) \end{matrix}⇒⇒⇒​φ(a1​,b1​)ga1​hb1​ga1​−a2​x​≡≡≡≡​φ(a2​,b2​)ga2​hb2​gx(b2​−b1​)b2​−b1​a1​−a2​​​modpmodpmodpmodord(g)​

下面是示范用的代码实现，不保证一定有解。

```python
def pollard_rho(g, h, p, o=None):
    if o is None:
        o = p - 1
    f = lambda x, a, b: (x**2%p,2*a,2*b) if x%3 == 0 else ((x*g%p,a+1,b) if x%3 == 1 else (x*h%p,a,b+1))
    phi = lambda a,b: pow(g, a, p) * pow(h, b, p) % p
    a1,b1 = random.randint(0, o),random.randint(0, o)
    x1 = phi(a1,b1)
    x2,a2,b2 = f(x1,a1,b1)
    while x1 != x2:
        x1,a1,b1 = f(x1,a1,b1)
        x2,a2,b2 = f(*f(x2,a2,b2))

    gcd = lambda a,b: gcd(b,a%b) if b else a
    tmp = gcd(o, abs(b2-b1))
    if (a1-a2) % tmp != 0:
        return pollard_rho(g, h, p, o)
    res = ((a1-a2)//tmp)*pow((b2-b1)//tmp,-1,o//tmp) % (o//tmp)
    return res
```

⚠ 该代码在指定底数的阶的时候一定有解，但是当阶未知的时候，会使用群阶作为元素的阶，此时可能出现无解，所以使用随机初始状态来尝试多个不同的环，来保证能输出解。此外阶未知时，输出的解只能保证res≡xmod  ord(g)res\equiv x \mod ord(g)res≡xmodord(g)

#### 3.椭圆曲线

同样的使用类似的思想，对于P=x⋅GP=x\cdot GP=x⋅G，先令X=a⋅G+b⋅PX=a\cdot G+b\cdot PX=a⋅G+b⋅P，然后类似的构造相同的函数f(x)f(x)f(x)

f(X)=f(φ(a,b))={φ(2a,2b)x∈S1φ(a+1,b)x∈S2φ(a,b+1)x∈S3f(X)=f(\varphi(a,b))=\left\{\begin{matrix} \varphi(2a,2b) & x\in S_1 \\ \varphi(a+1,b) & x\in S_2 \\ \varphi(a,b+1) & x\in S_3 \\ \end{matrix}\right.f(X)=f(φ(a,b))=⎩⎨⎧​φ(2a,2b)φ(a+1,b)φ(a,b+1)​x∈S1​x∈S2​x∈S3​​

并且使用 Floted 算法判环，寻找到X1=X2X_1=X_2X1​=X2​，基于对XXX的构造，可以推导出

φ(a1,b1)≡φ(a2,b2)mod  p⇒a1⋅G+b1⋅P≡a2⋅G+b2⋅Pmod  p⇒(a1−a2)⋅G≡(b2−b1)x⋅Gmod  p⇒x≡a1−a2b2−b1mod  ord(G)\begin{matrix} & \varphi(a_1,b_1) & \equiv & \varphi(a_2,b_2) & \mod p \\ \Rightarrow & {a_1}\cdot G+{b_1}\cdot P & \equiv & {a_2}\cdot G+{b_2}\cdot P & \mod p \\ \Rightarrow & (a_1-a_2)\cdot G & \equiv & (b_2-b_1)x\cdot G & \mod p \\ \Rightarrow & x & \equiv & \frac{a_1-a_2}{b_2-b_1} & \mod ord(G) \end{matrix}⇒⇒⇒​φ(a1​,b1​)a1​⋅G+b1​⋅P(a1​−a2​)⋅Gx​≡≡≡≡​φ(a2​,b2​)a2​⋅G+b2​⋅P(b2​−b1​)x⋅Gb2​−b1​a1​−a2​​​modpmodpmodpmodord(G)​

下面是示范用的代码实现

```python
def pollard_rho(E, G, P, o=None):
    if o == None:
        o = E.order()
    f = lambda X, a, b: (2*X, 2*a, 2*b) if int(X[0])%3 == 0 else ((X+G, a+1, b) if int(X[0])%3 == 1 else (X+P, a, b+1))
    phi = lambda a,b: a*G + b*P
    a1,b1 = random.randint(0, o), random.randint(0, o)
    X1 = phi(a1, b1)
    X2,a2,b2 = f(X1, a1, b1)
    while X1 != X2:
        X1,a1,b1 = f(X1, a1, b1)
        X2,a2,b2 = f(*f(X2, a2, b2))

    R.<x> = PolynomialRing(Zmod(o))
    f = (b2-b1)*x - (a1-a2)
    res = f.roots(multiplicities=False)
    if len(res) > 1e6:  # 限制增根数量
        return pollard_rho(E, G, P, o)
    for i in res:
        if i*G == P:
            return i
    else:
        return pollard_rho(E, G, P, o)
```

这里把反求x的过程使用了Sage的求根运算，因为我们只能保证x是该多项式的一个根，而不是唯一的根，同时防止大素数p导致增根数量过多，这里限制为1e6。

### Pohlig-Hellman

#### 1.离散对数

条件：ppp为质数，且φ(p)\varphi(p)φ(p)是光滑数

对于ax=b mod pa^x=b\ mod\ pax=b mod p，确定原根g，可以转化为gux=gv mod pg^{ux}=g^v\ mod\ pgux=gv mod p

也就是x=v⋅u−1 mod p−1x=v\cdot u^{-1}\ mod\ p-1x=v⋅u−1 mod p−1，因此只需要计算出u，v即可解的x

下面推导如何计算gu=a mod pg^u=a\ mod\ pgu=a mod p中的u

对于p−1p-1p−1可以分解因数得到p−1=p1q1p2q2⋯pnqnp-1=p_1^{q_1}p_2^{q_2}\cdots p_n^{q_n}p−1=p1q1​​p2q2​​⋯pnqn​​

可以构造uuu使得满足u=c0p10+c1p11+c2p12+⋯+cq1−1p1q1−1 mod p1q1u=c_0p_1^0+c_1p_1^1+c_2p_1^2+\cdots+c_{q_1-1}p_1^{q_1-1}\ mod\ p_1^{q_1}u=c0​p10​+c1​p11​+c2​p12​+⋯+cq1​−1​p1q1​−1​ mod p1q1​​

于是就有

{u=c0+c1p1+c2p12+⋯+cq1−1p1q1−1 mod p1q1u=c0’+c1’p2+c2’p22+⋯+cq2−1’p2q2−1 mod p2q2⋯u=c0”+c1”p3+c2”p32+⋯+cq3−1”p3q3−1 mod p3q3\left\{\begin{matrix} u=c_0+c_1p_1+c_2p_1^2+&\cdots&+c_{q_1-1}p_1^{q_1-1}\ mod\ p_1^{q_1}\\ u=c_0’+c_1’p_2+c_2’p_2^2+&\cdots&+c_{q_2-1}’p_2^{q_2-1}\ mod\ p_2^{q_2}\\ &\cdots&\\ u=c_0^{”}+c_1^{”}p_3+c_2^{”}p_3^2+&\cdots&+c_{q_3-1}^{”}p_3^{q_3-1}\ mod\ p_3^{q_3}\\ \end{matrix}\right.⎩⎨⎧​u=c0​+c1​p1​+c2​p12​+u=c0​’+c1​’p2​+c2​’p22​+u=c0”​+c1”​p3​+c2”​p32​+​⋯⋯⋯⋯​+cq1​−1​p1q1​−1​ mod p1q1​​+cq2​−1​’p2q2​−1​ mod p2q2​​+cq3​−1”​p3q3​−1​ mod p3q3​​​

求解每个同余方程的c再用crt合并即可得到

下面解c

构造此式子(gu)p−1p1r=ap−1p1r mod p(g^u)^{\frac{p-1}{p_1^r}}=a^{\frac{p-1}{p_1^r}}\ mod\ p(gu)p1r​p−1​=ap1r​p−1​ mod p

于是令r=1r=1r=1时有gc0p−1p1=ap−1p1 mod pg^{c_0\frac{p-1}{p_1}}=a^{\frac{p-1}{p_1}}\ mod\ pgc0​p1​p−1​=ap1​p−1​ mod p

此时只需要爆破即可解出c0c_0c0​，且p是光滑数，显然爆破是可行的

接着调整r=2r=2r=2，同理爆破就可以得到c1c_1c1​

所有c解出来之后用crt合并即可得到u

然后回代上式，得到x

```python
from Crypto.Util.number import *
from sage.all import *

def Pohlig_Hellman(a, b, p):
    g = int(GF(p).primitive_element())
    factors = list(factor(p-1))
    mods = [a**b for a,b in factors]
    def cal(a):
        residues = []
        for i in range(len(factors)):
            tmp = 0
            tmp1 = pow(g,(p-1)//factors[i][0],p)
            cs = []
            for r in range(1,factors[i][1]+1):
                tmp2 = pow(g,tmp,p)
                tmp3 = pow(a,(p-1)//factors[i][0]**r,p)
                for c in range(factors[i][0]):
                    if tmp2*pow(tmp1,c,p) == tmp3:
                        cs.append(c)
                        tmp += c*(p-1)//factors[i][0]
                        tmp //= factors[i][0]
                        break
            residues.append(sum(c*factors[i][0]**k for k,c in enumerate(cs))%mods[i])
        u = crt(residues,mods)

        return u

    u = cal(a)
    v = cal(b)

    if GCD(u,p-1) == 1:
        return v*pow(u,-1,p-1)
    else:
        tmp = 1
        while True:
            gcd = GCD(u,p-1)
            if gcd == 1:
                break
            tmp *= gcd
            u //= gcd
        return ZZ(v*pow(u,-1,p-1))//tmp

if __name__ == '__main__':
    p = 7863166752583943287208453249445887802885958578827520225154826621191353388988908983484279021978114049838254701703424499688950361788140197906625796305008451719
    a = getRandomNBitInteger(256)
    x = getRandomNBitInteger(256)
    b = pow(a,x,p)

    print(x)
    print(Pohlig_Hellman(a, b, p))
```

ps.在暴破c的时候还有一说可以用BSGS来优化算法，如下

```python
# Sample
# BSGS & Pohlig_Hellman for DLP

from Crypto.Util.number import *
from sage.all import *

def bsgs(g,h,p,pi):
    if pi == None:
        pi = p
    tmp = ceil(sqrt(pi))
    bs = {}
    for B in range(tmp):
        bs[h*pow(g,B,p)%p] = B
    tmp1 = pow(g,tmp,p)
    for A in range(tmp):
        if pow(tmp1,A,p) in bs:
            return A*tmp - bs[pow(g,tmp*A,p)]

def Pohlig_Hellman(a, b, p):
    g = int(GF(p).primitive_element())
    factors = list(factor(p-1))
    mods = [a**b for a,b in factors]

    def cal(a):
        residues = []
        for i in range(len(factors)):
            tmp = 0
            tmp1 = pow(g,(p-1)//factors[i][0],p)
            cs = []
            for r in range(1,factors[i][1]+1):
                tmp2 = pow(a,(p-1)//factors[i][0]**r,p)*pow(g,-tmp,p)
                c = bsgs(tmp1,tmp2,p,factors[i][0])
                cs.append(c)
                tmp += c*(p-1)//factors[i][0]
                tmp //= factors[i][0]
            residues.append(sum(c*factors[i][0]**k for k,c in enumerate(cs))%mods[i])
        u = crt(residues,mods)

        return u

    u = cal(a)
    v = cal(b)

    if GCD(u,p-1) == 1:
        return v*pow(u,-1,p-1)
    else:
        tmp = 1
        while True:
            gcd = GCD(u,p-1)
            if gcd == 1:
                break
            tmp *= gcd
            u //= gcd
        return ZZ(v*pow(u,-1,p-1))//tmp

if __name__ == '__main__':
    p = 7863166752583943287208453249445887802885958578827520225154826621191353388988908983484279021978114049838254701703424499688950361788140197906625796305008451719
    a = getRandomNBitInteger(256)
    x = getRandomNBitInteger(512)
    b = pow(a,x,p)

    print(x)
    print(Pohlig_Hellman(a, b, p))
```

#### 2.椭圆曲线

大致思想和DLP相同

对于椭圆曲线上P=kGP=kGP=kG求解kkk时

先确定G基点的阶n，即nG=0，然后同样的对进行因式分解，得到n=p1q1p2q2⋯pnqnn=p_1^{q_1}p_2^{q_2}\cdots p_n^{q_n}n=p1q1​​p2q2​​⋯pnqn​​

相似的构造如下的同余方程组

{k=c0+c1p1+c2p12+⋯+cq1−1p1q1−1 mod p1q1k=c0’+c1’p2+c2’p22+⋯+cq2−1’p2q2−1 mod p2q2⋯k=c0”+c1”p3+c2”p32+⋯+cq3−1”p3q3−1 mod p3q3\left\{\begin{matrix} k=c_0+c_1p_1+c_2p_1^2+&\cdots&+c_{q_1-1}p_1^{q_1-1}\ mod\ p_1^{q_1}\\ k=c_0’+c_1’p_2+c_2’p_2^2+&\cdots&+c_{q_2-1}’p_2^{q_2-1}\ mod\ p_2^{q_2}\\ &\cdots&\\ k=c_0^{”}+c_1^{”}p_3+c_2^{”}p_3^2+&\cdots&+c_{q_3-1}^{”}p_3^{q_3-1}\ mod\ p_3^{q_3}\\ \end{matrix}\right.⎩⎨⎧​k=c0​+c1​p1​+c2​p12​+k=c0​’+c1​’p2​+c2​’p22​+k=c0”​+c1”​p3​+c2”​p32​+​⋯⋯⋯⋯​+cq1​−1​p1q1​−1​ mod p1q1​​+cq2​−1​’p2q2​−1​ mod p2q2​​+cq3​−1”​p3q3​−1​ mod p3q3​​​

同理，构造此式子np1rP=np1rnG mod p\frac{n}{p_1^r}P=\frac{n}{p_1^r}nG\ mod\ pp1r​n​P=p1r​n​nG mod p

当r=1r=1r=1时有np1P=c0np1G\frac{n}{p_1}P=c_0\frac{n}{p_1}Gp1​n​P=c0​p1​n​G

爆破即可解出c然后依次遍历r

crt合并恢复k

```python
# Sample
# BSGS & Pohlig_Hellman for ECDLP

from Crypto.Util.number import *

def bsgs(G,P,p):
    tmp = ceil(sqrt(p))
    bs = {}
    for b in range(tmp):
        bs[P-b*G] = b
    tmp1 = G*tmp
    for a in range(tmp):
        if tmp1*a in bs:
            return a*tmp+bs[tmp1*a]

def Pohlig_Hellman(G,P):
    n = G.order()
    factors = list(factor(n))
    mods = []
    residues = []
    for i in range(len(factors)):
        if factors[i][0] > 10**9:
            break
        tmp = 0
        tmp1 = G*(n//factors[i][0])
        cs = []
        for r in range(1,factors[i][1]+1):
            tmp2 = P*(n//factors[i][0]**r)-G*tmp
            c = bsgs(tmp1,tmp2,factors[i][0])
            cs.append(c)
            tmp += c*n//factors[i][0]
            tmp //= factors[i][0]
        log = sum(c*factors[i][0]**k for k,c in enumerate(cs))%(factors[i][0]**factors[i][1])
        print(log)
        residues.append(log)
        mods.append(factors[i][0]**factors[i][1])
    k = crt(residues,mods)

    return k
```

感觉对于较大的数e7~e9计算有点慢，似乎是BSGS本身复杂度的问题，但我尝试用sage内置的对数运算却报错显示无解，真复杂，最后还是用自己的BSGS算了

[Lazzaro大佬的板子](https://lazzzaro.github.io/2020/11/07/crypto-ECC/#Pohlig-Hellman%E7%AE%97%E6%B3%95)，将BSGS的部分替换成sage内置的对数运算了

这个板子很快不知道为什么

```python
E = EllipticCurve(GF(p), [a, b])
P =
Q =

n = E.order()

factors = list(factor(n))
m = 1
moduli = []
remainders = []

print(f"[+] Running Pohlig Hellman")
print(factors)

for i, j in factors:
    if i > 10**9:
        print(i)
        break
    mod = i**j
    g2 = P*(n//mod)
    q2 = Q*(n//mod)
    r = discrete_log(q2, g2, operation='+')
    remainders.append(r)
    moduli.append(mod)
    m *= mod

r = crt(remainders, moduli)
print(r)
```

这个也很慢

```python
E = EllipticCurve(GF(p), [a, b])
P =
Q =

factors, exponents = zip(*factor(E.order()))
primes = [factors[i] ^ exponents[i] for i in range(len(factors))]
print(primes)
dlogs = []
for fac in primes:
	t = int(int(P.order()) // int(fac))
	dlog = discrete_log(t*Q,t*P,operation="+")
	dlogs += [dlog]
	print("factor: "+str(fac)+", Discrete Log: "+str(dlog)) #calculates discrete logarithm for each prime order

l = crt(dlogs,primes)
print(l)
```

### Shor 量子算法

咕咕ing

## ECDH

ECDH 是 Diffie-Hellman 密钥交换算法在椭圆曲线上的实现。其原理与 DH 密钥交换算法类似。

1. Alice 和 Bob 选择一个椭圆曲线 EEE 和一个基点 GGG。
2. Alice 选择一个私钥 aaa，计算出公钥 A=aGA = aGA=aG，并将 AAA 发送给 Bob。
3. Bob 选择一个私钥 bbb，计算出公钥 B=bGB = bGB=bG，并将 BBB 发送给 Alice。
4. Alice 接收到 Bob 的公钥后，计算出共享密钥 KA=bAK_A = bAKA​=bA。
5. Bob 接收到 Alice 的公钥后，计算出共享密钥 KB=aBK_B = aBKB​=aB。
6. 最终，Alice 和 Bob 都得到了相同的共享密钥 K=abGK = abGK=abG。

## ECDSA

咕咕ing

## 常见攻击

### Smart’s attack

条件：E.order()=pE.order()=pE.order()=p

```python
def SmartAttack(P,Q,p):
    E = P.curve()
    Eqp = EllipticCurve(Qp(p, 2), [ ZZ(t) + randint(0,p)*p for t in E.a_invariants() ])

    P_Qps = Eqp.lift_x(ZZ(P.xy()[0]), all=True)
    for P_Qp in P_Qps:
        if GF(p)(P_Qp.xy()[1]) == P.xy()[1]:
            break

    Q_Qps = Eqp.lift_x(ZZ(Q.xy()[0]), all=True)
    for Q_Qp in Q_Qps:
        if GF(p)(Q_Qp.xy()[1]) == Q.xy()[1]:
            break

    p_times_P = p*P_Qp
    p_times_Q = p*Q_Qp

    x_P,y_P = p_times_P.xy()
    x_Q,y_Q = p_times_Q.xy()

    phi_P = -(x_P/y_P)
    phi_Q = -(x_Q/y_Q)
    k = phi_Q/phi_P
    return ZZ(k)
```

[[1]](https://link.springer.com/article/10.1007/s001459900052) Smart N P. The discrete logarithm problem on elliptic curves of trace one[J]. Journal of cryptology, 1999, 12: 193-196.

### MOV attack

条件：E.order()=p+1E.order()=p+1E.order()=p+1

使用双线性配对，使得原 ECDLP 问题变为了 DLP 问题，最重要的意义在于实质证明了 ECDLP 问题与 DLP 问题是等价的。

```python
a =
b =
p =
Fp = GF(p)
E = EllipticCurve(Fp, [a, b])
G = E(, )
P = E(, )

order = E.order()
k = 1
while (p**k - 1) % order:
    k += 1

K.<a> = Fp.extension(k)
EK = E.base_extend(K)
PK = EK(P)
GK = EK(G)
QK = EK.lift_x(a + 3)  # Independent from PK
AA = PK.tate_pairing(QK, E.order(), k)
GG = GK.tate_pairing(QK, E.order(), k)
r = AA.log(GG)
print(r)
```

[[2]](https://ieeexplore.ieee.org/document/259647) Menezes A, Vanstone S, Okamoto T. Reducing elliptic curve logarithms to logarithms in a finite field[C]//Proceedings of the twenty-third annual ACM symposium on Theory of computing. 1991: 80-89.

### Invalid Curve Attack

无效曲线攻击（Invalid Curve Attack）是一种针对椭圆曲线密码学（ECC）的攻击方法，主要利用了靶机在对于传入的点没有验证其正确性，造成的安全性漏洞。

这个攻击通常发生在 ECDH 密钥交换过程中，攻击者可以通过发送一个无效的椭圆曲线点来破坏密钥交换的安全性。

基于 ECDH，我们可以知道，当我们向靶机发送一个点的时候，靶机会计算这个点和私钥的乘积并返回计算结果。

假如当我们选取了一个无效的点 PPP，并且根据椭圆曲线上的加法定义可以显然得到在计算乘法的时候完全和 bbb 的取值无关，因此返回的点一定是在该无效曲线上的

于是可以尝试构造出一个带有小阶的无效点 PPP，然后通过计算 kPkPkP 的方式来得到点 QQQ，那么就能很容易得到 k’=kmod  P.order()k’ = k \mod P.order()k’=kmodP.order()

当有足够数量的同余式后，用 CRT 合并即可得到靶机的私钥

## 双线性配对

### 除子

在代数几何中，对于一个曲线 EEE，可以定义一个除子 D=∑nPPD=\sum n_PPD=∑nP​P（这是一个形式和，而非一个确切的元素），其中 PPP 为曲线 EEE 上的点，nP∈Zn_P\in \mathbb{Z}nP​∈Z 且只有有限个 nP≠0n_P\ne 0nP​=0。所以可以说除子可以看作是曲线上点的**形式线性组合**。 当选取有限个 nPn_PnP​ 后，所表达的除子例如 D=10(A)–3(B)D = 10(A) – 3(B)D=10(A)–3(B)，即这个除子在形式上表示 AAA 是 10 阶零点，BBB 是 3 阶极点。

对于除子，我们讨论有关除子的两个操作：

1. **度数**：deg(D)=∑nPdeg(D)=\sum n_Pdeg(D)=∑nP​，表示除子中各个点的系数之和（即零点阶数和减去极点阶数和）。

2. **群和**：sum(D)=∑nPPsum(D)=\sum n_PPsum(D)=∑nP​P，表示除子中各个点的加权和。

在对于该曲线 EEE 上的有理函数 fff，可以定义 fff 的除子为 div(f)=∑ordP(f)Pdiv(f) = \sum ord_P(f)Pdiv(f)=∑ordP​(f)P，其中 ordP(f)ord_P(f)ordP​(f) 表示函数 fff 在点 PPP 处的零点阶数（若为负则表示极点阶数）。除子 div(f)div(f)div(f) 表示了函数在曲线上各个点的零点和极点的信息。

当一个除子 DDD 满足 deg(D)=0deg(D) = 0deg(D)=0 且 sum(D)=Osum(D) = \mathcal{O}sum(D)=O 时，称该除子为**主除子**。

当一个除子是主除子时，一定存在一个有理函数 fff 使得 D=div(f)D = div(f)D=div(f)。这是一个**充要条件**。

### Weil Pairing

威尔配对 *Weil Pairing* 是一种双线性映射，定义在椭圆曲线的点集上。可以将两点映射到一个 nnn 阶单位根上，并保留原有的线性结构。

定义 en(P,Q)e_n(P,Q)en​(P,Q) 表示对于曲线 EEE 上两个阶为 nnn 的点 PPP 和 QQQ 的威尔配对。它满足以下性质：

1. en(P1+P2,Q)=en(P1,Q)⋅en(P2,Q)e_n(P_1+P_2,Q) = e_n(P_1,Q) \cdot e_n(P_2,Q)en​(P1​+P2​,Q)=en​(P1​,Q)⋅en​(P2​,Q)
2. en(P,Q1+Q2)=en(P,Q1)⋅en(P,Q2)e_n(P,Q_1+Q_2) = e_n(P,Q_1) \cdot e_n(P,Q_2)en​(P,Q1​+Q2​)=en​(P,Q1​)⋅en​(P,Q2​)
3. en(P,P)=1e_n(P,P) = 1en​(P,P)=1
4. en(P,Q)n=1e_n(P,Q)^n = 1en​(P,Q)n=1
5. en(P,Q)=en(Q,P)−1e_n(P,Q) = e_n(Q,P)^{-1}en​(P,Q)=en​(Q,P)−1

当 en(P,Q)=1e_n(P,Q) = 1en​(P,Q)=1 时，则 PPP 和 QQQ 是线性相关的。

对于威尔配对的计算，有这样的关系：

en(P,Q)=fP(Q+S)fP(S) ⋅fQ(−S)fQ(P−S)e_n(P,Q) = \frac{f_P(Q+S)}{f_P(S)}  \cdot \frac{f_Q(-S)}{f_Q(P-S)}en​(P,Q)=fP​(S)fP​(Q+S)​ ⋅fQ​(P−S)fQ​(−S)​

其中，fPf_PfP​ 和 fQf_QfQ​ 是分别与点 PPP 和 QQQ 相关的有理函数，需要满足以下条件：

div(fP)=n(P)–n(O)div(fQ)=n(Q)–n(O)\begin{aligned} div(f_P) = n(P) – n(O)\\ div(f_Q) = n(Q) – n(O) \end{aligned}div(fP​)=n(P)–n(O)div(fQ​)=n(Q)–n(O)​

同时根据唯一性，在除子确定的情况下，有理函数 fPf_PfP​ 和 fQf_QfQ​ 也是唯一确定的。但由于 fPf_PfP​ 和 fQf_QfQ​ 表达式会比较复杂，因此在实际计算中，通常使用 Miller 算法来直接计算函数在点处的值，从而避免显式构造有理函数。

Miller 算法的步骤如下：

1. 初始化 f=1f = 1f=1，R=PR = PR=P。
2. 将 nnn 转换为二进制形式，并从最高位开始处理每一位。
3. 对于每一位：
   - 先计算 f=f2⋅lR,R(T)v2R(T)f = f^2 \cdot \frac{l_{R,R}(T)}{v_{2R}(T)}f=f2⋅v2R​(T)lR,R​(T)​，并更新 R=2RR = 2RR=2R。
   - 如果当前位为 1，则计算 f=f⋅lR,P(T)vR+P(T)f = f \cdot \frac{l_{R,P}(T)}{v_{R+P}(T)}f=f⋅vR+P​(T)lR,P​(T)​，并更新 R=R+PR = R + PR=R+P。
4. 最终返回 fff 的值。

其中有：

lR1,R2(T)=T.x−R1.x−λ(T.y–R1.y)vR(T)=T.x–R.xλ={R2.y–R1.yR2.x–R1.x(R1≠R2)3R1.x2+a2R1.y(R1=R2)\begin{aligned} l_{R_1,R_2}(T) &= T.x-R_1.x-\lambda (T.y – R_1.y)\\ v_{R}(T) &= T.x – R.x\\ \lambda &= \begin{cases} \frac{R_2.y – R_1.y}{R_2.x – R_1.x} \quad (R_1 \neq R_2) \\ \\ \frac{3R_1.x^2 + a}{2R_1.y} \quad (R_1 = R_2) \end{cases} \end{aligned}lR1​,R2​​(T)vR​(T)λ​=T.x−R1​.x−λ(T.y–R1​.y)=T.x–R.x=⎩⎨⎧​R2​.x–R1​.xR2​.y–R1​.y​(R1​=R2​)2R1​.y3R1​.x2+a​(R1​=R2​)​​

于是便能够计算出威尔配对 en(P,Q)e_n(P,Q)en​(P,Q) 的值。

```python
from sage.all import *

def miller_algorithm(P, T, n):
    def miller_F(R1, R2, T):
        if R1[0] != R2[0]:
            k = (R2[1] - R1[1]) / (R2[0] - R1[0])
        elif R1[1] == R2[1]:
            k = (3 * R1[0]**2 + a) / (2 * R1[1])
        else:
            return T[0] - R1[0]
        return (T[1] - R1[1] - k * (T[0] - R1[0])) / (R1[0] + R2[0] + T[0] - k**2)

    E = P.curve()
    a, b = E.a4(), E.a6()
    F = E.base_ring()
    f, R = F(1), P

    n = bin(n)[2:]
    for i in n[1:]:
        f = f**2 * miller_F(R, R, T)
        R = 2 * R
        if int(i):
            f = f * miller_F(R, P, T)
            R += P
    return f

def weil_pairing(P, Q, n):
    S = E.random_point()
    tmp1 = miller_algorithm(P, Q+S, n) / miller_algorithm(P, S, n)
    tmp2 = miller_algorithm(Q, P-S, n) / miller_algorithm(Q, -S, n)
    return tmp1 / tmp2
```
