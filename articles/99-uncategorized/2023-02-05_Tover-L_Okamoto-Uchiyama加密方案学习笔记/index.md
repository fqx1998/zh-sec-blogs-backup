---
title: Okamoto-Uchiyama加密方案学习笔记
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/OU98
published_at: '2023-02-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Crypto
- Math
summary: 一个拥有很好用的同态性质的加密方案，文章：A New Public-Key Cryptosystem as Secure as Factoring.
license: 版权归原作者所有
content_hash: sha256:f1d7ad1e8178b68a5e1ee0af4e4dd43f0d96e096eaf36ac8bc13913213556aec
---

> **原文标题**：Okamoto-Uchiyama加密方案学习笔记
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/OU98>
> **发布日期**：2023-02-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 参考

[OU98] [Okamoto T, Uchiyama S. A new public-key cryptosystem as secure as factoring[C]//Advances in Cryptology—EUROCRYPT’98: International Conference on the Theory and Application of Cryptographic Techniques Espoo, Finland, May 31–June 4, 1998 Proceedings 17. Springer Berlin Heidelberg, 1998: 308-318.](https://link.springer.com/content/pdf/10.1007/BFb0054135.pdf)

# 前言

之所以选择写这个加密方案，主要原因是它有一种很好用的同态性质，即摘要的第6点，次要原因是它用了一些挺“漂亮”的构造，次次要原因是我自己有可能会用到，所以做个笔记。

![](./images/01.webp)

设E(m,r)\rm{E}(m, r)E(m,r)是在该方案中使用随机数rrr对明文mmm进行加密，密文落在Zn∗\mathbb{Z}_n^*Zn∗​中，如果有两个明文m0m_0m0​和m1m_1m1​达到条件m0+m1<pm_0 + m_1 < pm0​+m1​<p（ppp是一个模数，可以参考下面的理论部分），上图摘要第6点的同态性质说的是（虽然论文里没说，但其实随机数部分也有同态）：

E(m0,r0)E(m1,r1)≡E(m0+m1,r0+r1)(modn)\rm{E}(m_0, r_0) \rm{E}(m_1, r_1) \equiv \rm{E}(m_0 + m_1, r_0 + r_1) \pmod n
E(m0​,r0​)E(m1​,r1​)≡E(m0​+m1​,r0​+r1​)(modn)

从这个关系可以轻松推出摘要第7点的密文转换：

E(m,r)E(0,r′)≡E(m+0,r+r′)≡E(m,r′′)(modn)\rm{E}(m, r) \rm{E}(0, r') \equiv \rm{E}(m + 0, r + r') \equiv \rm{E}(m, r'') \pmod n
E(m,r)E(0,r′)≡E(m+0,r+r′)≡E(m,r′′)(modn)

另外文章没说的是，这个方案还有一个“乘法同态”的属性（可以姑且称上面的同态是“加法同态”），设存在一个x∈Zpx \in \mathbb{Z}_px∈Zp​使得xm<pxm < pxm<p（如果不用正确解密甚至不需要这个条件），则：

E(m,r)x≡E(xm,xr)(modn)\rm{E}(m, r)^x \equiv \rm{E}(xm, xr) \pmod n
E(m,r)x≡E(xm,xr)(modn)

## 知识清单

如果看到这里还没把你劝退的话，接下来的阅读可能需要：

- 群论知识，最好也知道环
- 看过RSA/ElGamal等加密方案，虽然只是方便作类比而已
- 英语论文阅读能力
- Sagemath/Python代码阅读、编写能力

# 理论部分

## 前置知识

这里需要先说明方案加解密时用到一些东西。首先是解密需要用到的一个[p-西罗子群](https://zh.wikipedia.org/zh-hans/%E8%A5%BF%E7%BE%85%E5%AE%9A%E7%90%86)（[OU98]定义1），令ppp是奇素数，下面的Γ\GammaΓ是Zp2∗\mathbb{Z}_{p^2}^*Zp2∗​的p-西罗子群：

Γ={x∈Zp2∗ ∣ x≡1(modp)}\Gamma = \{x \in \mathbb{Z}_{p^2}^* \ |\ x \equiv 1 \pmod p \}
Γ={x∈Zp2∗​ ∣ x≡1(modp)}

实际上也可以看成下面的写法（虽然我没严格证明过但两个东西应该等同，而且文章中实际计算时也会用下面比较具象的表述）：

Γ={xp−1(modp2) ∣ x∈Zp2∗}\Gamma = \{x^{p-1} \pmod {p^2} \ |\ x \in \mathbb{Z}_{p^2}^* \}
Γ={xp−1(modp2) ∣ x∈Zp2∗​}

文章中直接由Zp2∗\mathbb{Z}_{p^2}^*Zp2∗​的阶是p(p−1)p(p-1)p(p−1)（和x≡1(modp)x \equiv 1 \pmod px≡1(modp)，根据[拉格朗日定理](https://zh.wikipedia.org/zh-sg/%E6%8B%89%E6%A0%BC%E6%9C%97%E6%97%A5%E5%AE%9A%E7%90%86_(%E7%BE%A4%E8%AB%96))？）就推出Γ\GammaΓ的阶是ppp。

用上面的“具象表述”也可以给出比较严格的推理：设ggg是Zp2∗\mathbb{Z}_{p^2}^*Zp2∗​的一个生成元（根据广义原根定理，Zp2∗\mathbb{Z}_{p^2}^*Zp2∗​是循环群，所以一定有生成元）

![](./images/02.webp)

Γ\GammaΓ表述中的xxx表示的其实是Zp2∗\mathbb{Z}_{p^2}^*Zp2∗​中的所有元素，那么借助生成元使用gig^igi也可以达到同样的效果，所以Γ\GammaΓ可以被写作（其中φ(⋅)\varphi(·)φ(⋅)是[欧拉函数](https://zh.m.wikipedia.org/zh-cn/%E6%AC%A7%E6%8B%89%E5%87%BD%E6%95%B0)，φ(p2)=p(p−1)\varphi(p^2) = p(p-1)φ(p2)=p(p−1)）：

Γ={(gi)p−1(modp2) ∣ i∈Zφ(p2)}\Gamma = \{(g^i)^{p-1} \pmod {p^2} \ |\ i \in \mathbb{Z}_{\varphi(p^2)} \}
Γ={(gi)p−1(modp2) ∣ i∈Zφ(p2)​}

根据[欧拉定理](https://zh.m.wikipedia.org/zh-cn/%E6%AC%A7%E6%8B%89%E5%AE%9A%E7%90%86_(%E6%95%B0%E8%AE%BA))，有

g(i+p)(p−1)≡gi(p−1)+p(p−1)≡gi(p−1)gφ(p2)≡gi(p−1)(modp2)g^{(i + p) (p-1)} \equiv g^{i(p-1) + p(p-1)} \equiv g^{i(p-1)} g^{\varphi(p^2)} \equiv g^{i(p-1)} \pmod {p^2}
g(i+p)(p−1)≡gi(p−1)+p(p−1)≡gi(p−1)gφ(p2)≡gi(p−1)(modp2)

说明iii和i+pi+pi+p生成的值是一样的，即只要i≥pi \ge pi≥p，生成的值就是多余的，只有落在Zp\mathbb{Z}_pZp​中的iii有用，所以Γ\GammaΓ可以被写作：

Γ={(gi)p−1(modp2) ∣ i∈Zp}\Gamma = \{(g^i)^{p-1} \pmod {p^2} \ |\ i \in \mathbb{Z}_{p} \}
Γ={(gi)p−1(modp2) ∣ i∈Zp​}

所以∣Γ∣=∣Zp∣=p|\Gamma| = |\mathbb{Z}_p| = p∣Γ∣=∣Zp​∣=p，即Γ\GammaΓ阶为ppp。

观察Γ\GammaΓ的结构，只要x∈Γx \in \Gammax∈Γ，就有x−1≡0(modp)x - 1 \equiv 0 \pmod px−1≡0(modp)，即x−1=kpx-1 = kpx−1=kp（k∈Zp−1k \in \mathbb{Z}_{p-1}k∈Zp−1​），也就是x−1x-1x−1可以被ppp整除，于是就可以定义一个文章中称作Fp-valued\mathbb{F}_p \text{-valued}Fp​-valued的函数LLL：

L(x):=x−1pL(x) := \frac{x-1}{p}
L(x):=px−1​

之所以定义这个LLL是因为解密需要用到**其同态属性**（其中L(⋅)L(·)L(⋅)括号里是Zp2\mathbb{Z}_{p^2}Zp2​上的运算，括号外是Zp\mathbb{Z}_pZp​上的运算）：

L(ab)≡L(a)+L(b)(modp)L(ab) \equiv L(a) + L(b) \pmod p
L(ab)≡L(a)+L(b)(modp)

简要证明：首先

L(ab)=ab−1p=(a−1)(b−1)+(a−1)+(b−1)p=a−1p(b−1)+a−1p+b−1p=L(a)(b−1)+L(a)+L(b)\begin{aligned}
L(ab) = &\frac{ab-1}{p} \\
= &\frac{(a-1)(b-1)+(a-1)+(b-1)}{p} \\
= &\frac{a-1}{p}(b-1) + \frac{a-1}{p} + \frac{b-1}{p} \\
= &L(a)(b-1) + L(a) + L(b)
\end{aligned}
L(ab)====​pab−1​p(a−1)(b−1)+(a−1)+(b−1)​pa−1​(b−1)+pa−1​+pb−1​L(a)(b−1)+L(a)+L(b)​

最后，因为b∈Γb \in \Gammab∈Γ，所以b−1≡0(modp)b-1 \equiv 0 \pmod pb−1≡0(modp)，故

L(ab)≡L(a)(b−1)+L(a)+L(b)≡L(a)+L(b)(modp)\begin{aligned}
L(ab) \equiv & L(a)(b-1) + L(a) + L(b) \\
\equiv & L(a) + L(b) \pmod p
\end{aligned}
L(ab)≡≡​L(a)(b−1)+L(a)+L(b)L(a)+L(b)(modp)​

得证。

最后说明一下怎么用LLL的同态属性解密：设x∈Γx \in \Gammax∈Γ，L(x)≢0(modp)L(x) \not\equiv 0 \pmod pL(x)≡0(modp)，设y≡xm(modp2)y \equiv x^m \pmod {p^2}y≡xm(modp2)模拟一个密文，m∈Zpm \in \mathbb{Z}_pm∈Zp​，那么可以通过计算

m≡∑i=1mL(x)L(x)≡L(y)L(x)≡y−1x−1(modp)m \equiv \frac{\sum_{i=1}^{m}L(x)}{L(x)} \equiv \frac{L(y)}{L(x)} \equiv \frac{y-1}{x-1} \pmod p
m≡L(x)∑i=1m​L(x)​≡L(x)L(y)​≡x−1y−1​(modp)

实现解密。

另外，文章中介绍了**取样“x∈Γx \in \Gammax∈Γ”的方法**，只要ggg是Zp2∗\mathbb{Z}_{p^2}^*Zp2∗​的一个生成元（或者原文叫原根），就会有gp−1∈Γg^{p-1} \in \Gammagp−1∈Γ。

讲证明前先讲一个换模公式：若y≡x(modab)y \equiv x \pmod {ab}y≡x(modab)，则y≡x(moda)y \equiv x \pmod ay≡x(moda)且y≡x(modb)y \equiv x \pmod by≡x(modb)。

简要证明：由y≡x(modab)y \equiv x \pmod {ab}y≡x(modab)可得，存在k∈Zk \in \mathbb{Z}k∈Z使得y=x+kaby = x + kaby=x+kab，所以

y≡x+kab≡x(moda)y \equiv x + kab \equiv x \pmod a
y≡x+kab≡x(moda)

同理y≡x+kab≡x(modb)y \equiv x + kab \equiv x \pmod by≡x+kab≡x(modb)。

而在上述取样中，由于gp−1∈Zp2g^{p-1} \in \mathbb{Z}_{p^2}gp−1∈Zp2​（注意因为Γ\GammaΓ是Zp2\mathbb{Z}_{p^2}Zp2​的子群），所以需要证的是

(gp−1(modp2))≡1(modp)(g^{p-1} \pmod {p^2}) \equiv 1 \pmod p
(gp−1(modp2))≡1(modp)

使用上面的换模公式后，即证

gp−1≡1(modp)g^{p-1} \equiv 1 \pmod p
gp−1≡1(modp)

根据欧拉定理，显然成立。

## 加密方案

**密钥生成**：

- 取俩大素数ppp和qqq，其中ppp和qqq都是κ\kappaκ位的素数，即∣p∣=∣q∣=κ|p| = |q| = \kappa∣p∣=∣q∣=κ，另外还需要满足gcd(p,q−1)=gcd(q,p−1)=1\rm{gcd}(p, q-1) = \rm{gcd}(q, p-1) = 1gcd(p,q−1)=gcd(q,p−1)=1；
- 设n=p2qn = p^2qn=p2q；
- 采样Zp2∗\mathbb{Z}_{p^2}^*Zp2∗​的一个生成元ggg，文章的做法是，先任意取g∈Zn∗g \in \mathbb{Z}_n^*g∈Zn∗​，若gp≡gp−1(modp2)g_p \equiv g^{p-1} \pmod {p^2}gp​≡gp−1(modp2)的阶为ppp则保留，否则重选ggg（大概意思是让ggg的阶是φ(p2)\varphi(p^2)φ(p2)）；
- 设h≡gn(modn)h \equiv g^n \pmod nh≡gn(modn)；
- 公钥设置为：(n,g,h,κ)(n, g, h, \kappa)(n,g,h,κ)，其实hhh不公开也行，文章说公开是为了效率；
- 私钥设置为： (p,q)(p, q)(p,q)。

**加密**：

- 明文空间为0<m<2κ−10 < m < 2^{\kappa - 1}0<m<2κ−1，实际上mmm的取值是Zp\mathbb{Z}_pZp​，但是由于ppp不公开，而{0,1}κ−1⊆Zp\{0, 1\}^{\kappa-1} \sube \mathbb{Z}_p{0,1}κ−1⊆Zp​，所以取{0,1}κ−1\{0, 1\}^{\kappa-1}{0,1}κ−1作明文空间，另外个人觉得mmm可以等于000；
- 取随机数r∈Znr \in \mathbb{Z}_nr∈Zn​，实际上rrr的取值是Zφ(n)\mathbb{Z}_{\varphi(n)}Zφ(n)​，同样因为ppp、qqq不公开，而hr+φ(n)≡hr(modn)h^{r+\varphi(n)} \equiv h^r \pmod nhr+φ(n)≡hr(modn)，所以问题不大；
- 计算密文：C≡gmhr(modn)C \equiv g^m h^r \pmod nC≡gmhr(modn)。

**解密**：

- 收到密文CCC后，计算Cp≡Cp−1(modp2)C_p \equiv C^{p-1} \pmod {p^2}Cp​≡Cp−1(modp2)；
- 计算明文：

  Cp≡gm(p−1)hr(p−1)≡gm(p−1)+rn(p−1)≡gm(p−1)+rpqφ(p2)≡gm(p−1)≡gpmC_p
  \equiv g^{m(p-1)}h^{r(p-1)}
  \equiv g^{m(p-1) + rn(p-1)}
  \equiv g^{m(p-1) + rpq \varphi(p^2)}
  \equiv g^{m(p-1)}
  \equiv g_p^m
  Cp​≡gm(p−1)hr(p−1)≡gm(p−1)+rn(p−1)≡gm(p−1)+rpqφ(p2)≡gm(p−1)≡gpm​

  所以：

  L(Cp)L(gp)≡Cp−1gp−1≡gpm−1gp−1≡L(gpm)L(gp)≡m(modp)\frac{L(C_p)}{L(g_p)}
  \equiv \frac{C_p - 1}{g_p - 1}
  \equiv \frac{g_p^m - 1}{g_p - 1}
  \equiv \frac{L(g_p^m)}{L(g_p)}
  \equiv m \pmod p
  L(gp​)L(Cp​)​≡gp​−1Cp​−1​≡gp​−1gpm​−1​≡L(gp​)L(gpm​)​≡m(modp)

最后回来看一下**同态性质**，设两个密文C0≡gm0hr0(modn)C_0 \equiv g^{m_0} h^{r_0} \pmod nC0​≡gm0​hr0​(modn)和C1≡gm1hr1(modn)C_1 \equiv g^{m_1} h^{r_1} \pmod nC1​≡gm1​hr1​(modn)，则有

C0C1≡gm0hr0gm1hr1≡gm0+m1hr0+r1(modn)C_0 C_1 \equiv g^{m_0} h^{r_0} g^{m_1} h^{r_1} \equiv g^{m_0 + m_1} h^{r_0 + r_1} \pmod n
C0​C1​≡gm0​hr0​gm1​hr1​≡gm0​+m1​hr0​+r1​(modn)

即C0C1C_0 C_1C0​C1​就是使用随机数r0+r1r_0 + r_1r0​+r1​对m0+m1m_0 + m_1m0​+m1​加密的密文。

设C≡gmhr(modn)C \equiv g^m h^r \pmod nC≡gmhr(modn)，0≤xm<p0 \le xm < p0≤xm<p，则有

Cx≡(gmhr)x≡gxmhxr(modn)C^x \equiv (g^m h^r)^x \equiv g^{xm} h^{xr} \pmod n
Cx≡(gmhr)x≡gxmhxr(modn)

即CxC^xCx就是使用随机数xrxrxr对xmxmxm加密的密文。

## 安全性证明

应该没人会看的，会看的还不如看论文（逃

# 实现代码

代码基本上是根据上面理论部分写的，只是为了一些微不足道的实用性加了一堆`if`和`assert`，如果懂Python/Sagemath应该不难看懂。

- `keyGen(self, kappa=1024)`基本上按上面理论部分写，只是我只判断gp≠1g_p \ne 1gp​=1，因为gpg_pgp​的阶只能是ppp或111，而阶为111时只可能是gp=1g_p = 1gp​=1；
- `L(self, x)`只是简单地返回`(x-1) // self.p`，为了统一类型，所有函数的返回值我都设置成整数（`Integer`）类型，所以就没判断xxx是否属于Zp2\mathbb{Z}_{p^2}Zp2​，最后返回也要包一层`Integer(·)`；
- `encrypt(self, m)`也是按理论部分写，中间加了个mmm的范围判断，实际上这步感觉应该由用户判定，因为限死mmm落在Zp\mathbb{Z}_pZp​会少了很多“骚操作”（
- `decrypt(self, c)`那里，在理论部分（和文章中）只是写了m≡L(Cp)L(gp)(modp)m \equiv \frac{L(C_p)}{L(g_p)} \pmod pm≡L(gp​)L(Cp​)​(modp)，这个除法就很迷惑，实际上应该是一个Zp\mathbb{Z}_pZp​中的求逆（因为L(Cp)L(C_p)L(Cp​)和L(gp)L(g_p)L(gp​)都会小于ppp）；
- 最后测试了一下，在密钥生成中最耗时的是密钥生成部分，加密解密几乎瞬间完成，估计是素数采样需要时间，应该可以换作[使用伪素数](https://tover.xyz/p/sage-huge-prime/)解决

参考代码：

```python
# Sage

class OU98:
  def __init__(self, kappa=1024, g=None, n=None, p=None, q=None):
    self.debug = False
    self.kappa = kappa
    if g==None and n==None and p==None and q==None:
      self.p, self.q, self.n, self.g, self.h, self.gp = self.keyGen(self.kappa)
    elif g!=None and n!=None:
      self.p, self.q, self.n, self.g = p, q, n, g
      self.h = pow(g, n, n)
    else:
      raise RuntimeError('give me at least g and n')

  def test(self):
    assert self.debug == True
    print('p = %s' % self.p)
    print('q = %s' % self.q)
    print('g = %s' % self.g)

  def keyGen(self, kappa=1024):
    while True:
      # gen p with kappa size
      while True:
        p = random_prime(2^kappa)
        if len(p.bits()) == kappa:
          break

      # gen q with kappa size
      while True:
        q = random_prime(2^kappa)
        if len(q.bits()) == kappa:
          break

      if gcd(p, q-1)==1 and gcd(q, p-1)==1:
        break

    # gen n, g, h
    n = p*p*q

    while True:
      g = randrange(2, n)
      gp = pow(g, p-1, p^2)
      if gp != 1:
        break

    h = pow(g, n, n)

    return Integer(p), Integer(q), Integer(n), Integer(g), Integer(h), Integer(gp)

  def L(self, x):
    if self.p==None:
      raise RuntimeError('give me private keys!')
    assert x % self.p == 1
    assert x > 0 and x < self.p^2

    return Integer((x-1) // self.p)

  def encrypt(self, m):
    if self.g==None or self.n==None:
      raise RuntimeError('give me public keys!')

    if type(m) != type(123):
      raise TypeError
    assert m >= 0
    assert m < 2^(self.kappa-1)

    r = randrange(1, self.n)
    c = pow(self.g, m, self.n) * pow(self.h, r, self.n) % self.n

    return Integer(c)

  def decrypt(self, c):
    if self.p==None:
      raise RuntimeError('give me private keys!')

    try:
      self.gp
    except:
      self.gp = Integer(pow(self.g, self.p-1, self.p^2))

    # cp = Integer(pow(c, self.p-1, self.p^2))
    cp = Integer(pow(c, self.p-1, self.p^2) % self.p^2)
    m = self.L(cp) * self.L(self.gp).inverse_mod(self.p) % self.p

    return m

if __name__ == '__main__':
  # test correctness
  # test time
  import time

  kappa = 512
  for i in range(5):
    t = time.time()
    ou = OU98(kappa)
    print('gen used: %s' % (time.time() - t))
    #ou.test()

    m = Integer(randrange(2, 2^(kappa-1)))
    t = time.time()
    c = ou.encrypt(m)
    print('enc used: %s' % (time.time() - t))

    t = time.time()
    m2 = ou.decrypt(c)
    print('dec used: %s' % (time.time() - t))
    if m != m2:
      break

    print('--------------\n')
  else:
    print('passed!')

  # test function
  kappa = 256
  ou1 = OU98(kappa,
    231647749704830516191856775735058951582973748052376493876005550179680339768002386735844553860651472418830670763203401111501099820999265532225823653146633600539271633141439807033626938099143244499458112180922003084575670170749439549,
    449965027732786705204448970702653854316346349301045875495834129686323103419549315275112897318530198300450662598129396177920876892924334677401170876443274521113887362004858500246223292731098144098170050605521176321065811898811575921
  )
  m = Integer(randrange(2, 2^(kappa-1)))
  c = ou1.encrypt(m)

  ou2 = OU98(kappa,
    231647749704830516191856775735058951582973748052376493876005550179680339768002386735844553860651472418830670763203401111501099820999265532225823653146633600539271633141439807033626938099143244499458112180922003084575670170749439549,
    449965027732786705204448970702653854316346349301045875495834129686323103419549315275112897318530198300450662598129396177920876892924334677401170876443274521113887362004858500246223292731098144098170050605521176321065811898811575921,
    64870160335526547317489515685800845826224255169675627357037302268782157579143,
    106927353523516648126355464793570089637028921500478312009962497218537911288129
  )
  print(m == ou2.decrypt(c))
```

# 同态性质应用

（2023.04.04更新）

理论上同态只要跟着文章开始时的几条式子操作就好了，即明文的加法是密文的乘法、明文的数乘是密文取对应常数的幂，不过在应用上需要注意的是，进行若干次同态操作后**需要保证明文依然落在Zp\mathbb{Z}_pZp​中（或{0,1}κ\{0, 1\}^\kappa{0,1}κ中）**，否则不能解密，下面给一个应用上的例子。

假设在服务器端有一个度（Degree）为ddd的多项式

f(x)=a0x0+a1x1+...+adxdf(x) = a_0 x^0 + a_1 x^1 + ... + a_d x^d
f(x)=a0​x0+a1​x1+...+ad​xd

服务端想要在保证自己的多项式系数（a0,a1,...,ada_0, a_1, ..., a_da0​,a1​,...,ad​）不被暴露给用户端计算f(x)f(x)f(x)；而用户也不想服务端知道自己的输入xxx是什么。那么可以设计以下协议：

User(x)             Server(a0,a1,...,ad)pk=(g,n),sk=(p,q)←KeyGen(1κ)cx=(Encpk(x0),Encpk(x1),...,Encpk(xd))⟶pk,cxcf(x)≡∏i=0dcx,iai(modn)⟵cf(x)f(x)=Decsk(cf(x))\begin{array}{|l|}
\hline
\begin{array}{lcl} \\
\mathrm{User}(x)
& \ \ \ \ \ \ \ \ \ \ \ \ \ &
\mathrm{Server}(a_0, a_1, ..., a_d) \\
\begin{array}{l} \\
\text{pk} = (g, n), \text{sk} = (p, q) \leftarrow \text{KeyGen}(1^\kappa) \\
c_x = (\text{Enc}_\text{pk}(x^0), \text{Enc}_\text{pk}(x^1), ..., \text{Enc}_\text{pk}(x^d)) \\
\end{array} & & \\
& \overset{_\text{pk}, c_x}{\longrightarrow} & \\
& &\begin{array}{l}
c_{f(x)} \equiv \prod_{i=0}^{d} c_{x, i} ^ {a_i} \pmod n \\
\end{array} \\
& \overset{c_{f(x)}}{\longleftarrow} & \\
\begin{array}{l}
f(x) = \text{Dec}_\text{sk}(c_{f(x)}) \\
\end{array} & & \\
\end{array} \\
\hline
\end{array}
User(x)pk=(g,n),sk=(p,q)←KeyGen(1κ)cx​=(Encpk​(x0),Encpk​(x1),...,Encpk​(xd))​f(x)=Decsk​(cf(x)​)​​             ⟶pk​,cx​​⟵cf(x)​​​Server(a0​,a1​,...,ad​)cf(x)​≡∏i=0d​cx,iai​​(modn)​​​​

即用户先对自己的每一项xix^ixi进行加密，然后发送给服务端，服务端通过同态操作实现线性运算，得出f(x)f(x)f(x)的密文cf(x)c_{f(x)}cf(x)​（服务端没有私钥不能解密），然后把cf(x)c_{f(x)}cf(x)​发送回用户，用户解密后便可得到f(x)f(x)f(x)（直观上用户不能通过cf(x)c_{f(x)}cf(x)​获取客户端的系数）。

上面说过，需要保证明文依然落在Zp\mathbb{Z}_pZp​中，所以需要稍微计算一下参数的取值，为了简化，假设参数和未知数都是λ\lambdaλ比特的数（x,a0,a1,...,ad∈{0,1}λx, a_0, a_1, ..., a_d \in \{0, 1\}^\lambdax,a0​,a1​,...,ad​∈{0,1}λ），那么只要设置

λ(d+1)+1≤κ\lambda (d + 1) + 1 \le \kappa
λ(d+1)+1≤κ

即可，推导过程有点像二进制编码，adxda_d x^dad​xd项最大λ(d+1)\lambda (d + 1)λ(d+1)，前面的项加起来不会大于adxda_d x^dad​xd，所以f(x)f(x)f(x)不会大于adxda_d x^dad​xd的两倍。（大概意思，逃

当然以上只是一个小玩具，实际应用时还要考虑很多东西，比如这个多项式只能进行有限次（没记错是最多ddd次）的运算，否则用户可以通过解线性方程的方法恢复系数；又比如在参数设计方面，要考虑攻击者能否进行类似对背包密码的格攻击，等。

另外，OU98的加密算法只能进行加法和数乘（Scalar）同态，而不能进行乘法同态，即对E(a)\text{E}(a)E(a)和E(b)\text{E}(b)E(b)操作后获得E(ab)\text{E}(ab)E(ab)，如果选用能够乘法同态的算法的话，上面协议估计能有更多骚操作，比如用户只用对xxx进行加密，又或者可以对多元多项式进行运算，等。

下面给一下上面玩具协议的参考代码，在运行前还要进行一些操作：

假设上面代码文件叫`OU98.sage`，理论上运行一次后会生成一个`OU98.sage.py`的文件，为了能在别的代码中通过`import`引用上面代码，需要稍微先改一下文件的名字：

```shell
cp ./OU98.sage.py ./OU98.py
```

还有上面代码中，需要把`decrypt`函数中对应行修改为（后来才找到的Bug，我也不知道这里Sagemath抽了什么风x）：

```python
cp = Integer(pow(c, self.p-1, self.p^2) % self.p^2)
```

最后参考代码（有空再考虑把同态写个函数，逃）：

```python
# Sage
# An example of computing a*x^2 + b*x + c
from OU98 import OU98
bits = 15
degree = 16
kappa, g, n, p, q = (256,
    231647749704830516191856775735058951582973748052376493876005550179680339768002386735844553860651472418830670763203401111501099820999265532225823653146633600539271633141439807033626938099143244499458112180922003084575670170749439549,
    449965027732786705204448970702653854316346349301045875495834129686323103419549315275112897318530198300450662598129396177920876892924334677401170876443274521113887362004858500246223292731098144098170050605521176321065811898811575921,
    64870160335526547317489515685800845826224255169675627357037302268782157579143,
    106927353523516648126355464793570089637028921500478312009962497218537911288129
  )
assert bits * (degree + 1) + 1 <= kappa   # ensure fx < 2^kappa

def User():
  global kappa, g, n, p, q  # Omit KeyGen and GetKey...
  ou = OU98(kappa, g, n, p, q)
  x = Integer(randint(0, 2^bits-1))

  cx = [ou.encrypt(x^i) for i in range(degree + 1)] # degree+1 terms (0 ~ ...), maybe cx0 can be omitted.
  return (kappa, g, n), cx, x

def Server(pk, cx):
  kappa, g, n = pk
  ou = OU98(kappa, g, n)
  coeff = [Integer(randint(0, 2^bits-1)) for i in range(degree + 1)] # Term degree: 0-2

  # By homomorphic:
  cfx = product([pow(cx[i], coeff[i], n) for i in range(degree + 1)]) % n
  return cfx, coeff

def Checker(cfx, coeff, x):
  global kappa, g, n, p, q
  ou = OU98(kappa, g, n, p, q)

  fx = ou.decrypt(cfx)
  print('[Debug] fx1 = %d' % fx)
  realFx = sum([coeff[i] * x^i for i in range(degree + 1)])
  print('[Debug] fx2 = %d' % realFx)
  return fx == realFx

def Transcriber():
  pk, cx, x = User()
  cfx, coeff = Server(pk, cx)
  result = Checker(cfx, coeff, x)
  return result

if __name__ == '__main__':
  for i in range(5):
    print('--------------\n')
    print(Transcriber())
```
