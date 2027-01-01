---
title: CRT-RSA加密原理
author: iyheart
blog_name: iyheart的博客
blog_url: https://iyheart.github.io/
source_url: https://iyheart.github.io/2026/03/07/CTFblog/CRYPTO%E7%B3%BB%E5%88%97blog/3%E9%9D%9E%E5%AF%B9%E7%A7%B0%E5%8A%A0%E5%AF%86/RSA/CRT_RSA/CRT-RSA%E5%8A%A0%E5%AF%86%E5%8E%9F%E7%90%86
published_at: '2026-03-07'
archived_at: '2027-01-01'
category: 12-cryptography
tags:
- 博客
- 笔记
summary: 前言：随便学学简单的东西，找找状态。
license: 版权归原作者所有
content_hash: sha256:f7998399e1dfa05054dc79d90bd4f156796686f38e0a67d358c1dd38b2aed1fb
---

> **原文标题**：CRT-RSA加密原理
> **作者 / 博客**：iyheart（[iyheart的博客](https://iyheart.github.io/)）
> **原文链接**：<https://iyheart.github.io/2026/03/07/CTFblog/CRYPTO%E7%B3%BB%E5%88%97blog/3%E9%9D%9E%E5%AF%B9%E7%A7%B0%E5%8A%A0%E5%AF%86/RSA/CRT_RSA/CRT-RSA%E5%8A%A0%E5%AF%86%E5%8E%9F%E7%90%86>
> **发布日期**：2026-03-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

- `CRT-RSA`是由`Quisquater`和`Couvreur`推广，`CRT-RSA`目前是实际中实现RSA的标准方法。

- 通过利用模数的分解，可以降低`RSA`解密的计算成本。
- 设(e,N)(e,N)(e,N)是一个有效的公钥，(d,p,q)(d,p,q)(d,p,q)为其对应的私钥，其中指数是模数λ(N)\lambda(N)λ(N)定义的。

  - 对于给定的密文c=me mod( N)c=m^e~mod(~N)c=me mod( N)，RSA的标准解密是通过计算m=cd mod( N)m=c^d~mod(~N)m=cd mod( N)恢复明文，即对一个`n`位数进行一次模幂运算。
  - 由于解密方已知模数中的质数，因此明文也可以通过密文分别取模ppp和qqq进行部分解密，然后再利用中国剩余定理将这些结果结合起来计算出明文。
  - 首先我们先能计算：

  mp=cd mod pmq=cd mod qm_p = c^{d}~mod~p\\
  m_q = c^{d}~mod~q
  mp​=cd mod pmq​=cd mod q

  - 由于这两个质数互素，可以利用中国剩余定理将它们组合以得到明文。例如，使用`Garner`算法，明文计算公式为：

  m=mp+p⋅((mq−mp)⋅p−1 mod q)m=m_p+p·((m_q-m_p)·p^{-1}~mod~q)
  m=mp​+p⋅((mq​−mp​)⋅p−1 mod q)

  - 因此，我们将对一个`n`位整数的单次模幂运算替换为两个n2\frac{n}{2}2n​位整数的模幂运算，外加若干其他操作。如下面所述，标准解密中的单次模幂运算在计算上比备用方法所需的所有计算都更昂贵。
- 我们将把任何使用中国剩余定理进行解密、以类似上述方法实现的`RSA`称为`CRT-RSA`。
- 此外，我们将把`CRT-RSA`的解密方法称为**CRT解密**，就像我们把标准`RSA`的解密称为标准解密一样。由于`RSA`的素数是保密的，这种解密方法当然不能用于加密。`CRT-RSA`的加密方法和标准`RSA`相同。

  - 当私钥指数大于N12N^{\frac{1}{2}}N21​时，可以在每个部分解密中使用一个缩减后的指数。

  dp=d mod( p−1)dq=d mod( q−1)d_p=d~mod(~p-1)\\
  d_q=d~mod(~q-1)
  dp​=d mod( p−1)dq​=d mod( q−1)

  - 根据费马小定理，dpd_pdp​和dqd_qdq​可以在部分解密中替代ddd的使用，下面的dpd_pdp​和dqd_qdq​我们称之为**CRT指数**。

  mp=cdp mod pmq=cdq mod qm_p=c^{d_p}~mod~p\\
  m_q=c^{d_q}~mod~q
  mp​=cdp​ mod pmq​=cdq​ mod q

  - 由它们的定义以及RSA密钥等式可知，它们还满足：

  edp≡1 mod( p−1)edq≡1 mod( q−1)ed_p\equiv 1~mod(~p-1)\\
  ed_q\equiv 1~mod(~q-1)
  edp​≡1 mod( p−1)edq​≡1 mod( q−1)

  - 因此存在整数kpk_pkp​和kqk_qkq​使得，我们将这些称为**CRT方程**

  edp=1+kp(p−1)edq=1+kq(q−1)ed_p=1+k_p(p-1)\\
  ed_q=1+k_q(q-1)
  edp​=1+kp​(p−1)edq​=1+kq​(q−1)

  - 当私钥指数比每一个素数都小的，这就满足d=dp=dqd=d_p=d_qd=dp​=dq​
- 对于`CRT-RSA`，我们假设公钥由(e,N)(e,N)(e,N)给出，私钥由(dp,dq,p,q)(d_p,d_q,p,q)(dp​,dq​,p,q)给出。在实际中，私钥可能还包含ppp模qqq的逆元即：p−1 mod qp^{-1}~mod~qp−1 mod q，这样使用`Garner`算法合并部分解密结果时就不需要再计算这个逆元了。（例如，参考`PKCS#1 v2.1`标准）

# CRT-RSA的变种

- `CRT-RSA`的指数选择有多种方式，取决于是否需要快速加密或解密。与标准`RSA`类似，使用较小的指数可以降低计算成本。
- 在实际中，几乎总是固定的小公钥指数，例如e=216+1e=2^{16}+1e=216+1或e=3e=3e=3。此时，有极高的概率私钥指数ddd以及两个CRT指数通常都是满尺寸的。当素数是平衡素数的时候，我们可以预计d≈Nd\approx Nd≈N，那么dp,dq≈N12d_p,d_q\approx N^{\frac{1}{2}}dp​,dq​≈N21​
- 使用这样的`CRT-RSA`小公钥指数意味着以最大化解密开销代价来最小化加密开销。
- 在某些情况下，可能希望尽量降低解密开销。可以通过使用较小的私钥指数来减少解密开销，但由于私钥指数过小的情形是可以被破解的，所以私钥指数至少应大于N0.2929N^{0.2929}N0.2929，或者比这个界限更大。然而，使用`CRT`解密时，`Wiener`观察到可以使用远小于N14N^{\frac{1}{4}}N41​的`CRT`指数仍然可以保持加密安全。
  - 具体来说，在密钥生成算法中，选择不同的小`CRT`指数dpd_pdp​和dqd_qdq​，然后通过中国剩余定理计算公钥指数eee，这样高概率下而定的公钥指数仍然是满尺寸的。
  - 此外，私钥指数ddd也很可能是满尺寸的。因此，所有针对小私钥攻击都不适用。当然，`CRT`指数也不能选得过小，之后会学习相关攻击。
  - 以这种方式生成的`CRT-RSA`通常称为**Rebalanced RSA**。有关`Rebalanced RSA`的密钥生成算法的详细细节，可参见`Boneh和Shacham`。在`Rebalanced RSA`中，`CRT`解密开销被最小化，但代价是加密（以及标准加密）开销被最大化。
  - **注**：`Rebalanced RSA`其实是先生成较小的CRT指数dp,dqd_p,d_qdp​,dq​，而私钥指数ddd以及公钥指数eee都是满尺寸的，并且p,qp,qp,q也都是平衡的。这就使得加密开销非常大，解密开销非常小。
- 典型的`CRT-RSA`（使用小公钥指数）和`Rebalanced RSA`分别代表了在`CRT-RSA`中最小化（或最大化）加密或解密开销的两种极端情况。也可以生成`CRT-RSA`实例，使用加密和解密开销更加平衡。例如，可能希望加密和解密的计算量大致相等。`Galbraith`、`Heneghan`和`McKee`，`Sun`和`Wu`以及`Jochemsz`和`May`提出了几种用于生成任意大小公钥和`CRT`指数的`CRT-RSA`密钥生成算法。

# CRT-RSA的效率

- 每种`RSA`变体的效率都高于使用标准解密的`RSA`。按照前面的定义，设M(n)M(n)M(n)表示对两个nnn位数在另一个nnn位数模下相乘的复杂度。考虑一个模数为nnn位、私钥指数为d=Nδd=N^{\delta}d=Nδ的RSA系统。
- 假设私钥指数在二进制表示中`1`和`0`的数量大致相等，则解密的复杂度预计为：32δnM(n)\frac{3}{2}\delta nM(n)23​δnM(n)。对于`CRT`解密，复杂度主要由对部分解密mpm_pmp​和mqm_qmq​的两次模幂运算决定。这里假设在使用`Garner`算法时，已预先计算好p−1 mod qp^{-1}~mod~qp−1 mod q的逆元。
- 设两个`CRT`指数大约为NδpN^{\delta_p}Nδp​，其中0<δp≤120<\delta_p≤\frac{1}{2}0<δp​≤21​。假设每个`CRT`指数在二进制中`0`和`1`的数量大致相等，则`CRT`解密的复杂度预计为：2⋅32⋅δpnM(n2)2·\frac{3}{2}·\delta_p nM(\frac{n}{2})2⋅23​⋅δp​nM(2n​)，也就是说两次n2\frac{n}{2}2n​位数的模幂运算是`CRT`解密主要计算量。
- 因此，`CRT`解密预计必标准解密快的倍数为：12⋅δδp⋅M(n)M(n2)\frac{1}{2}·\frac{\delta}{\delta_p}·\frac{M(n)}{M(\frac{n}{2})}21​⋅δp​δ​⋅M(2n​)M(n)​。由于M(n)M(n)M(n)的复杂度可以在接近线性到二次之间变化，因此这种加速比大约在区间(δδp,2δδp](\frac{\delta}{\delta_p},\frac{2\delta}{\delta_p}](δp​δ​,δp​2δ​]内，。如果CRT解密的部分可以并行完成，那么加速比还可以再增加一倍。
- 下面我们来考虑这种加速在不同`CRT-RSA`变体中的表现。当公钥指数较小且私钥指数与`CRT`指数均为满尺寸时，如果素数平衡，我们有δ≈1\delta\approx1δ≈1且δp≈12\delta_p\approx \frac{1}{2}δp​≈21​。这对应的加速比大约在区间(2,4](2,4](2,4]内。因此，使用`CRT`解密的速度至少比标准解密快一倍。
- 当使用`Rebalanced RSA`时，`CRT`指数较小，但私钥指数仍为满尺寸。因此，我们有δ≈1\delta\approx 1δ≈1且δp≪12\delta_p \ll \frac{1}{2}δp​≪21​。这对应的加速比大约在取决(1δp,2δp](\frac{1}{\delta_p},\frac{2}{\delta_p}](δp​1​,δp​2​]。例如，考虑一个模数为`1024`位、`CRT`指数为`160`位的实例，这对应的加速比大约在(6.4,12.8)(6.4,12.8)(6.4,12.8)之间。
- 将`Rebalanced RSA`与典型`CRT-RSA`实例进行比较，解密开销预计快约1δp\frac{1}{\delta_p}δp​1​倍。在这里，乘法开销相同，唯一不同的是指数的大小。以前面提到的`1024`位模数和`160`位`CRT`指数为例，相比典型的`1024`位私钥指数实例，加速比约为`3.2`。在`Boneh`和`Shacham`的实现中，使用这些参数，实际中实现的加速约为`3.06`倍。
- 对于指数平衡的`CRT-RSAS`，由于公钥指数小于ϕ(N)\phi(N)ϕ(N)，私钥指数预计仍为全尺寸。因此，解密加速预计与`Rebalancd RSA`相等。如果两个`CRT`指数大约为NδpN^{\delta_p}Nδp​，则加速比预计在区间(1δp,2δp](\frac{1}{\delta_p},\frac{2}{\delta_p}](δp​1​,δp​2​]之间。实际加速值将取决于模乘运算的具体实现。同样，如果允许部分解密并行进行，这个加速比还会再增加一倍。

# 破解CRT-RSA

- 我们认为，当`CRT-RSA`的模数分解已知时，这个实例（实际上也是一个普通的RSA实例）就被破解了。由于`CRT-RSA`也是`RSA`的一个实例，因此所有针对`RSA`的攻击同样适用于`CRT-RSA`。特别地，只要计算出私钥指数ddd就足以破解`CRT-RSA`，因此此时模数可以在多项式时间内被确定分解。
- 计算出CRT指数同样足以破解`CRT-RSA`：

  - 利用CRT指数dp,dqd_p,d_qdp​,dq​，注意将CRT方程(CRT等式)

  edp−1=kp(p−1)edq−1=kq(q−1)ed_p-1=k_p(p-1)\\
  ed_q-1=k_q(q-1)
  edp​−1=kp​(p−1)edq​−1=kq​(q−1)

  - 将上面两个式子相乘得到，其中左边的所有量都是已知的

  e(edpdq−dp−dq)+1=kpkq(p−1)(q−1)e(ed_pd_q-d_p-d_q)+1=k_pk_q(p-1)(q-1)
  e(edp​dq​−dp​−dq​)+1=kp​kq​(p−1)(q−1)

  - 因此我们能计算出ϕ(N)\phi(N)ϕ(N)的一个倍数，从而利用`Miller`的结果分解模数。
  - 此外，由上述方程可知：D=−edpdq+dp+dqD=-ed_pd_q+d_p+d_qD=−edp​dq​+dp​+dq​，是一个有效的标准解密私钥指数，之后可以用它来解密任何密文。或者可以使用一种确定性的基于格的方法，其思路类似于`May`和`Coron`与`May`的结果，由`Maitra`和`Sarkar`提出，可在多项式时间内分解模数。
- 即使只知道一个CRT指数，模数仍然预计可以被轻松分解。假设我们已知dpd_pdp​。

  - 如果私钥指数ddd小于每个素数，使得d=dp=dqd=d_p=d_qd=dp​=dq​，那么edp−1ed_p-1edp​−1是λ(N)\lambda(N)λ(N)的倍数，此时可以利用MillerMillerMiller的结果以概率性方法分解模数。
  - 如果私钥指数ddd，大于每个素数，注意到由于edp=1+kp(p−1)ed_p=1+k_p(p-1)edp​=1+kp​(p−1)因此对于任意明文m∈Zp∗m\in \Z^{*}_pm∈Zp∗​，都有medp≡m mod( p)m^{ed_p}\equiv m~mod(~p)medp​≡m mod( p)
  - 因此，就有medp−m=cpm^{ed_p}-m=cpmedp​−m=cp，其中ccc是某个整数，设M=(medp−m) mod( N)M=(m^{ed_p}-m)~mod(~N)M=(medp​−m) mod( N)，当ccc不是素数qqq的倍数时，通过计算gcd(M,N)=pgcd(M,N)=pgcd(M,N)=p
  - 当ccc是qqq的倍数时，则有medp≡m mod( N)m^{ed_p}\equiv m~mod(~N)medp​≡m mod( N)，如果这对所有m∈Zp∗m\in \Z^{*}_pm∈Zp∗​都成立，那么模数可以被分解，因此dpd_pdp​只是明文mmm的一个恢复指数，目前尚不清楚这些信息能否用于分解模数。
