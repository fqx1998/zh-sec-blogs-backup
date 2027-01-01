---
title: RSA加密之小私钥攻击(一)
author: iyheart
blog_name: iyheart的博客
blog_url: https://iyheart.github.io/
source_url: https://iyheart.github.io/2026/02/11/CTFblog/CRYPTO%E7%B3%BB%E5%88%97blog/3%E9%9D%9E%E5%AF%B9%E7%A7%B0%E5%8A%A0%E5%AF%86/RSA/%E6%AD%A3%E5%B8%B8RSA/RSA%E5%8A%A0%E5%AF%86%E4%B9%8B%E5%B0%8F%E7%A7%81%E9%92%A5%E6%94%BB%E5%87%BB
published_at: '2026-02-11'
archived_at: '2027-01-02'
category: 12-cryptography
tags:
- 博客
- 笔记
summary: 前言：RSA攻击精彩的部分，同时也是重难点。
license: 版权归原作者所有
content_hash: sha256:10caed29fb603e0d9f75adf2a866e5905d629a08efc594d2d130d2883e850899
---

> **原文标题**：RSA加密之小私钥攻击(一)
> **作者 / 博客**：iyheart（[iyheart的博客](https://iyheart.github.io/)）
> **原文链接**：<https://iyheart.github.io/2026/02/11/CTFblog/CRYPTO%E7%B3%BB%E5%88%97blog/3%E9%9D%9E%E5%AF%B9%E7%A7%B0%E5%8A%A0%E5%AF%86/RSA/%E6%AD%A3%E5%B8%B8RSA/RSA%E5%8A%A0%E5%AF%86%E4%B9%8B%E5%B0%8F%E7%A7%81%E9%92%A5%E6%94%BB%E5%87%BB>
> **发布日期**：2026-02-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

- RSA加密对私钥的攻击比对公钥的攻击难多了，这篇博客主要讲解的就是RSA小私钥攻击，主要讲解如下内容，可能会分成两三篇博客进行记录，也可能只用一篇博客进行记录。

![image-20260128223929733](./images/01.webp)

- 使用小私钥指数的RSA具有一定的风险。尽管在某些场景下，尽可能降低解密成本可能是比较有吸引力的，但如果私钥指数选择得过小，就会存在非常现实且有效的攻击，使得整个密码系统完全不安全。
- 在任何密码系统中，如果私钥（或秘密密钥）是从一个较小的集合中选取的，那么总是可以通过简单的穷举法搜索出来密钥从而破坏该系统。对RSA而言所有满足d<2ld<2^{l}d<2l的私钥指数ddd都可以直接通过猜测得到，其中lll取决于当前技术的发展水平。例如，在目前的计算能力下，恢复所有满足d≤260d≤2^{60}d≤260的私钥指数是可行的，而对所有满足d≤280d≤2^{80}d≤280的私钥指数则是不可行的。
- 然而，接下来介绍的攻击方法，都能够恢复原大于简单穷举搜索所能覆盖范围的私钥指数。事实上，所有这些攻击都可以有效地攻破私钥指数大小达到NδN^{\delta}Nδ（其中δ≥14\delta ≥\frac{1}{4}δ≥41​）的RSA实例。对于一个`1024`比特的模数，即便是这些攻击中最弱的一种，也已经可以破解私钥指数满足d≤2256d≤2^{256}d≤2256的RSA实例。
- 与前面几个攻击不太相同的是，那些攻击通常是在给定公钥以及一个或多个密文的情况下恢复一个或多个明文，然而**针对小私钥指数RSA的所有攻击**，都是利用密钥等式，仅凭借公钥就通过分解模数来彻底攻破RSA实例。
- 在以下攻击中，除非另有说明，我们将假设公钥指数和私钥指数都是在模λ(N)\lambda(N)λ(N)意义下定义的，并且二者都小于λ(N)\lambda(N)λ(N)。
- 由如下密钥等式：

ed=1+kλ(N)ed=1+k\lambda(N)
ed=1+kλ(N)

- 我们可以推出如下一个不等式关系：

0<k=ed−1λ(N)<edλ(N)<min{e,d}0<k=\frac{ed-1}{\lambda(N)}<\frac{ed}{\lambda(N)}<min\{e,d\}
0<k=λ(N)ed−1​<λ(N)ed​<min{e,d}

- 特别地，由于本章关注的是小私钥指数RSA，因此有k<dk<dk<d。当指数是模ϕ(N)\phi(N)ϕ(N)定义时，同样的论证也依然成立。

# 维纳连分数攻击

## 维纳攻击 推导1

- 第一个具有重大意义的RSA小私钥指数攻击就是维纳连分数攻击。仅仅只有公钥(e,N)(e,N)(e,N)，这个攻击可以使用eN\frac{e}{N}Ne​的连分数展开某个**渐进分数**所活动信息来分解模数。
- 这里还要介绍一个定理，该定理是**勒让德连分数定理**：

  - 设α∈R\alpha\in Rα∈R，若有既约分数∣α−pq∣<12q2|\alpha-\frac{p}{q}|<\frac{1}{2q^{2}}∣α−qp​∣<2q21​
  - 那么pq\frac{p}{q}qp​必然是α\alphaα的某一个**连分数收敛子**。
- 下面的定理最一般的形式重新描述了维纳连分数攻击，记该定理为`定理5.1`，定理内容如下：

  - 设N=pqN=pqN=pq是一个RSA的模数，设eee是一个有效的公钥指数，并且ddd是定义在模λ(N)\lambda(N)λ(N)下与之对应的私钥指数。
  - 设kkk是一个满足密钥等式ed=1+kλ(N)ed=1+k\lambda(N)ed=1+kλ(N)的整数，g=gcd(p−1,q−1)g=gcd(p-1,q-1)g=gcd(p−1,q−1)，g0=ggcd(g,k)g_0=\frac{g}{gcd(g,k)}g0​=gcd(g,k)g​，以及k0=kgcd(k,g)k_0=\frac{k}{gcd(k,g)}k0​=gcd(k,g)k​
  - 如果私钥指数满足d<pq2(p+q−1)g0k0=N2sg0k0d<\frac{pq}{2(p+q-1)g_0k_0}=\frac{N}{2sg_0k_0}d<2(p+q−1)g0​k0​pq​=2sg0​k0​N​，那么NNN能在关于log(N)log(N)log(N)和gk\frac{g}{k}kg​的多项式时间内被分解。
  - 证明如下：
    - 从新回顾一下`RSA`模数N=pqN=pqN=pq，λ(N)=lcm(p−1,q−1)=ϕ(N)gcd(p−1,q−1)=N−sg\lambda(N)=lcm(p-1,q-1)=\frac{\phi(N)}{gcd(p-1,q-1)}=\frac{N-s}{g}λ(N)=lcm(p−1,q−1)=gcd(p−1,q−1)ϕ(N)​=gN−s​，其中g=gcd(p−1,q−1)g=gcd(p-1,q-1)g=gcd(p−1,q−1)
    - 因此密钥等式可以重新写为ed=1+kλ(N)=1+kϕ(N)g=1+k0gcd(k,g)g0gcd(k,g)(N−s)=1+k0g0(N−s)ed=1+k\lambda(N)=1+k\frac{\phi(N)}{g}=1+\frac{k_0gcd(k,g)}{g_0gcd(k,g)}(N-s)=1+\frac{k_0}{g_0}(N-s)ed=1+kλ(N)=1+kgϕ(N)​=1+g0​gcd(k,g)k0​gcd(k,g)​(N−s)=1+g0​k0​​(N−s)，其中k0=kgcd(k,g),g0=ggcd(k,g)k_0=\frac{k}{gcd(k,g)},g_0=\frac{g}{gcd(k,g)}k0​=gcd(k,g)k​,g0​=gcd(k,g)g​，也最终其实就是这样的形式ed=1+k0g0(N−s)ed=1+\frac{k_0}{g_0}(N-s)ed=1+g0​k0​​(N−s)
    - 接下来等式两边都同除一个dNdNdN，就有eN=1dN+k0dg0−k0sg0dN\frac{e}{N}=\frac{1}{dN}+\frac{k_0}{dg_0}-\frac{k_0s}{g_0dN}Ne​=dN1​+dg0​k0​​−g0​dNk0​s​。
    - 接下来再移项一下，就会出现∣eN−k0dg0∣=∣1dN−k0sdg0N∣=∣g0−k0sdg0N∣<k0sdg0N|\frac{e}{N}-\frac{k_0}{dg_0}|=|\frac{1}{dN}-\frac{k_0s}{dg_0N}|=|\frac{g_0-k_0s}{dg_0N}|<\frac{k_0s}{dg_0N}∣Ne​−dg0​k0​​∣=∣dN1​−dg0​Nk0​s​∣=∣dg0​Ng0​−k0​s​∣<dg0​Nk0​s​，记为式子①
    - 假设私钥指数满足不等式d<N2sg0k0⇒1N<12sdg0k0d<\frac{N}{2sg_0k_0}\Rightarrow \frac{1}{N}<\frac{1}{2sdg_0k_0}d<2sg0​k0​N​⇒N1​<2sdg0​k0​1​
    - 使用假设私钥指数满足的不等式带入到式子①就会有∣eN−k0dg0∣<k0sdg0N<12(dg0)2|\frac{e}{N}-\frac{k_0}{dg_0}|<\frac{k_0s}{dg_0N}<\frac{1}{2(dg_0)^{2}}∣Ne​−dg0​k0​​∣<dg0​Nk0​s​<2(dg0​)21​，记为式子②，这其实就满足了勒让德连分数定理的条件。
    - 有k0dg0\frac{k_0}{dg_0}dg0​k0​​是eN\frac{e}{N}Ne​的一个收敛子，设ci=aibic_i=\frac{a_i}{b_i}ci​=bi​ai​​是连分数eN\frac{e}{N}Ne​的第iii个收敛子，这下我们就知道k0dg0=ajbj\frac{k_0}{dg_0}=\frac{a_j}{b_j}dg0​k0​​=bj​aj​​。
    - 这样就有ed=1+kλ(N)=1+kϕ(N)g=1+k0g0ϕ(N)ed=1+k\lambda(N)=1+k\frac{\phi(N)}{g}=1+\frac{k_0}{g_0}\phi(N)ed=1+kλ(N)=1+kgϕ(N)​=1+g0​k0​​ϕ(N)。
    - 进而得到ϕ(N)=e(dg0k0)−g0k0=⌊e(bjaj)⌋−⌊g0k0⌋\phi(N)=e(\frac{dg_0}{k_0})-\frac{g_0}{k_0}=\lfloor e(\frac{b_j}{a_j})\rfloor-\lfloor\frac{g_0}{k_0}\rfloorϕ(N)=e(k0​dg0​​)−k0​g0​​=⌊e(aj​bj​​)⌋−⌊k0​g0​​⌋
    - 因此如果我们知道正确的连分数cjc_jcj​，并且可以猜到⌊g0k0⌋\lfloor\frac{g_0}{k_0}\rfloor⌊k0​g0​​⌋，那不就可以得到ϕ(N)\phi(N)ϕ(N)了，当ϕ(N)\phi(N)ϕ(N)知道了，并且N=pqN=pqN=pq，那就可以直接列方程解出p、qp、qp、q了。所以**维纳攻击**实际上是一种完全攻击手段，可以间接分解出RSA的两个大素数。
  - 为了找到正确的连分数从而计算出ϕ(N)\phi(N)ϕ(N)，我们需要做如下操作：
    - 从m=0m=0m=0开始，我们通过迭代eN\frac{e}{N}Ne​的连分数收敛子来计算出ϕ(N)\phi(N)ϕ(N)的候选值，并计算ϕ′=⌊eci⌋+m\phi'=\lfloor \frac{e}{c_i}\rfloor+mϕ′=⌊ci​e​⌋+m
    - 对于每一个ϕ(N)\phi(N)ϕ(N)的候选值，我们尝试分解模数。如果没有任何候选值得到ϕ(N)\phi(N)ϕ(N)，我们就将mmm的值增加`1`，重新进行上面过程。
    - 通过这种方式，我们可以保证最终计算出候选的ϕ=⌊ecj⌋+g0k0\phi=\lfloor\frac{e}{c_j}\rfloor+\frac{g_0}{k_0}ϕ=⌊cj​e​⌋+k0​g0​​，从而实现对模数NNN的因式分解。
    - 每一次测试（尝试使用NNN和ϕ(N)\phi(N)ϕ(N)的候选值来进行因式分解）是关于log(N)log(N)log(N)的多项式级别。由于eN\frac{e}{N}Ne​的连分数收敛子数量也是关于log(N)log(N)log(N)的多项式级别，并且对于每个收敛子我们最多测试g0k0=gk\frac{g_0}{k_0}=\frac{g}{k}k0​g0​​=kg​个候选值，最终结果得以实现。
  - 在证明中，获取正确的候选值的方法不是最优的。例如，当∣eN−ci∣|\frac{e}{N}-c_i|∣Ne​−ci​∣太大，我们可以根据式子②忽略它。事实上，之后会讲到候选的连分数收敛子可以缩小到一个非常小的集合。
  - 此外，当RSA的质数是随机选择时，预期的ggg会非常小g=gcd(p−1,q−1)g = gcd(p-1,q-1)g=gcd(p−1,q−1)，因此，预期gk=0\frac{g}{k}=0kg​=0，实际上只需要对候选连分数的收敛子进行一次迭代。在几乎所有的`Wiener`攻击的推导中，都假设在某个时刻gk=0\frac{g}{k}=0kg​=0，或者gk<1\frac{g}{k}<1kg​<1。
  - 上面定理`5.1`中的充分条件并不是通常与`Wiener`攻击相关的条件，更常见的条件是：

  d<1cN14d<\frac{1}{c}N^{\frac{1}{4}}
  d<c1​N41​

  - 对于某个小常数c>1c>1c>1，它是通过假设公钥指数大致与模数相同，并且生成NNN的素数满足平衡素数，并且g0g_0g0​很小得出的。在一个典型的`RSA`实例中，当质数是随机生成并且私钥指数较小的时候，这些假设是有效的，这个界限大致上就是d<N14d<N^{\frac{1}{4}}d<N41​是`Wiener`攻击的参考点（有时会被称为Wiener界限）
- 接下来举一个例子，在说明典型的小私钥指数RSA实例上进行攻击的过程：

  - 有公钥对(e,N)=(58549809,2447482909)(e,N)=(58549809,2447482909)(e,N)=(58549809,2447482909)，那么eN\frac{e}{N}Ne​的连分数为[0,41,1,4,23,78,1,6,8,1,1,1,4,3,2][0,41,1,4,23,78,1,6,8,1,1,1,4,3,2][0,41,1,4,23,78,1,6,8,1,1,1,4,3,2]
  - 先计算出一些收敛子0,141,142,5209,1164849,9053378431,9169383280,640672678111,...0,\frac{1}{41},\frac{1}{42},\frac{5}{209},\frac{116}{4849},\frac{9053}{378431},\frac{9169}{383280},\frac{64067}{2678111},...0,411​,421​,2095​,4849116​,3784319053​,3832809169​,267811164067​,...
  - 测试上面的每一个目标收敛子，并且令m=0m=0m=0，前三个收敛子不能分解NNN
  - 到第四个收敛子，就有ϕ′=⌊ec4⌋=⌊58549809(2095)⌋=2447382016\phi'=\lfloor\frac{e}{c_4}\rfloor=\lfloor58549809(\frac{209}{5})\rfloor=2447382016ϕ′=⌊c4​e​⌋=⌊58549809(5209​)⌋=2447382016
  - 通过已知ϕ(N)\phi(N)ϕ(N)分解NNN就可以得到p=60317p=60317p=60317和q=40577q=40577q=40577，这两个都是素数，因此ϕ(N)=ϕ′\phi(N)=\phi'ϕ(N)=ϕ′，并且我们分解了模数NNN。
  - 使用这个分解我们计算出，λ(N)=611845504,g=4\lambda(N)=611845504,g=4λ(N)=611845504,g=4，因此私钥对为(d,p,q)=(209,60317,40577)(d,p,q)=(209,60317,40577)(d,p,q)=(209,60317,40577)。
  - 此时就满足定理5.1的攻击条件，满足d=209<N2sg0k0≈2425.82d=209<\frac{N}{2sg_0k_0}\approx2425.82d=209<2sg0​k0​N​≈2425.82
- 在一些非典型的RSA实例中，维纳攻击的效果可能比N14N^{\frac{1}{4}}N41​更弱也可能更强，这个时候我们要牢牢抓住定理5.1的这个式子d<pq2(p+q−1)g0k0=N2sg0k0d<\frac{pq}{2(p+q-1)g_0k_0}=\frac{N}{2sg_0k_0}d<2(p+q−1)g0​k0​pq​=2sg0​k0​N​，有以下三种方式可以减小私钥指数的界限从而削弱攻击：

  - 使用不平衡的素数，使得s=p+q−1s=p+q-1s=p+q−1变得更大。
  - 使用具有大g=gcd(p−1,q−1)g=gcd(p-1,q-1)g=gcd(p−1,q−1)的质数，从而假定g0g_0g0​也变得更大。
  - 使用e>Ne>Ne>N的公钥指数，使得k≈edNk\approx\frac{ed}{N}k≈Ned​（并假定k0k_0k0​）变得更大。一个比NNN更大的公钥指数可以通过简单地将λ(N)\lambda(N)λ(N)的倍数加到现有的正常公钥指数上来实现。事实上，当e>N32e>N^{\frac{3}{2}}e>N23​时，维纳攻击完全无效。
    - 较大的公钥指数削弱攻击，而较小的公钥指数则强化攻击。考虑使用平衡指数、小g0g_0g0​、小私钥指数d=Nδ<N12d=N^{\delta}<N^{\frac{1}{2}}d=Nδ<N21​和公钥指数e=Nαe=N^{\alpha}e=Nα的RSA，其中12<α<1\frac{1}{2}<\alpha<121​<α<1。由于ed=1+kλ(N)ed=1+k\lambda(N)ed=1+kλ(N)，我们有k≈Nα+δ−1k\approx N^{\alpha+\delta-1}k≈Nα+δ−1。将这些带入`Wiener`攻击的通用条件，并忽略小常数。就可以得到Nδ<N1−12−(α+δ−1)−ϵN^{\delta}<N^{1-\frac{1}{2}-(\alpha+\delta-1)-\epsilon}Nδ<N1−21​−(α+δ−1)−ϵ，或者更简单地δ<34−α2−ϵ\delta<\frac{3}{4}-\frac{\alpha}{2}-\epsilonδ<43​−2α​−ϵ，其中ϵ>0\epsilon>0ϵ>0是一个小常数，表示任何被忽略的小因子。
    - 在典型情况下，当e≈Ne\approx Ne≈N时，我们有α≈1\alpha\approx1α≈1以及δ<14\delta<\frac{1}{4}δ<41​，这是预期的结果，对于较大的公钥指数，界限上的δ\deltaδ会减小，直到在α=32\alpha=\frac{3}{2}α=23​时消失，此时攻击无法保证任何结果，而对于较小的公钥指数，界限会增加，直到在α=12\alpha=\frac{1}{2}α=21​时达到δ<12\delta <\frac{1}{2}δ<21​

## 维纳攻击 推导2

- 上面维纳攻击的推导情况，其实用的是λ(N)\lambda(N)λ(N)。但是我们一般更经常考察的是ϕ(N)\phi(N)ϕ(N)的情况，因此我们也来考虑一下ϕ(N)\phi(N)ϕ(N)的情况。

## 维纳攻击 例题1

- 题目来源：[RSA入门 | DexterJie’Blog](https://dexterjie.github.io/2024/07/15/RSA/#%E4%B8%83%E3%80%81%E7%BB%B4%E7%BA%B3%E6%94%BB%E5%87%BB)
- 题目附件如下：

```python
import libnum
import random
import gmpy2

# 生成随机素数
p = libnum.generate_prime(512)
q = libnum.generate_prime(512)
m = "flag{20d6e2da95dcc1fa5f5432a436c4be18}"
# 字符串转数字
m = libnum.s2n(m)
n = p * q
phi_n = (p - 1) * (q - 1)

# 计算d
while True:
    nbits = 1024
    d = random.getrandbits(nbits // 4)
    if (libnum.gcd(d, phi_n) == 1 and 36 * pow(d, 4) < n):
        break
# 计算e
e = libnum.invmod(d, phi_n)

c = pow(m, e, n)

print("n=", n)
print("e=", e)
print("c=", c)
"""
n = 113881698992379349039968368927979997900777221951663104697020683691495129639829918739755194174063944178083527489820939138302751895652076620380510013941997706327553964127612610209509889011613768847759318892303231846117914554931459295347697888260576901354448014917692680573408654658384481284699735788978230690197
e = 39068960413447607023613035707248214114819409621234801785480423979473767995171860917209502861408393208940683687475760366491413173744775811644295874981290403938714121977201901942939425294427737703229098649131737380098596135730392902019429964095866394165971291108245774407908011073271822915371753470010435225545
c = 32897925577913728659288168937025744709859960639901500169867896018406263110205704273203287172003057450591000201857719871686024077615520906540631374442504017489026298422189715372129838501090730593164075113452055617571409044743698645392909829425374093273187125709095368164744188182156849031225036001381531504057
"""
```

## 维纳攻击 例题2

- 题目来源：`XYCTF2024`
- 题目附件如下：

```python
import gmpy2
import hashlib
from Crypto.Util.number import *

p = getPrime(512)
q = getPrime(512)
d = getPrime(512)
e = gmpy2.invert(d, (p**3 - 1) * (q**3 - 1))
flag = "XYCTF{" + hashlib.md5(str(p + q).encode()).hexdigest() + "}"
print(e)
print(p * q)
# 172005065945326769176157335849432320425605083524943730546805772515111751580759726759492349719668775270727323745284785341119685198468883978645793770975366048506237371435027612758232099414404389043740306443065413069994232238075194102578269859784981454218948784071599231415554297361219709787507633404217550013282713899284609273532223781487419770338416653260109238572639243087280632577902857385265070736208291583497988891353312351322545840742380550393294960815728021248513046077985900158814037534487146730483099151396746751774427787635287611736111679074330407715700153025952858666841328055071403960165321273972935204988906850585454805923440635864200149694398767776539993952528995717480620593326867245714074205285828967234591508039849777840636255379730281105670496110061909219669860172557450779495125345533232776767292561378244884362014224844319802810586344516400297830227894063759083198761120293919537342405893653545157892446163
# 99075185389443078008327214328328747792385153883836599753096971412377366865826254033534293886034828804219037466246175526347014045811852531994537520303063113985486063022444972761276531422538694915030159420989401280012025249129111871649831185047820236417385693285461420040134313833571949090757635806658958193793
```

## 维纳攻击 板子

- 收集一下板子，通过解读板子所写的代码，对维纳攻击会有更深的体会。

### 维纳攻击 Python实现

```python
import gmpy2
import libnum

def continuedFra(x, y):
    """计算连分数
    :param x: 分子
    :param y: 分母
    :return: 连分数列表
    """
    cf = []
    while y:
        cf.append(x // y)
        x, y = y, x % y
    return cf

def gradualFra(cf):
    """计算传入列表最后的渐进分数
    :param cf: 连分数列表
    :return: 该列表最后的渐近分数
    """
    numerator = 0
    denominator = 1
    for x in cf[::-1]:
        # 这里的渐进分数分子分母要分开
        numerator, denominator = denominator, x * denominator + numerator
    return numerator, denominator

def solve_pq(a, b, c):
    """使用韦达定理解出pq，x^2−(p+q)∗x+pq=0
    :param a:x^2的系数
    :param b:x的系数
    :param c:pq
    :return:p，q
    """
    par = gmpy2.isqrt(b * b - 4 * a * c)
    return (-b + par) // (2 * a), (-b - par) // (2 * a)

def getGradualFra(cf):
    """计算列表所有的渐近分数
    :param cf: 连分数列表
    :return: 该列表所有的渐近分数
    """
    gf = []
    for i in range(1, len(cf) + 1):
        gf.append(gradualFra(cf[:i]))
    return gf

def wienerAttack(e, n):
    """
    :param e:
    :param n:
    :return: 私钥d
    """
    cf = continuedFra(e, n)
    gf = getGradualFra(cf)
    for d, k in gf:
        if k == 0: continue
        if (e * d - 1) % k != 0:
            continue
        phi = (e * d - 1) // k
        p, q = solve_pq(1, n - phi + 1, n)
        if p * q == n:
            return d

n =
e =
c =

d = wienerAttack(e, n)
print(d)
m = pow(c, d, n)
print(libnum.n2s(m).decode())
```

### 维纳攻击 sagemath实现

```
1
```

# 拓展维纳攻击

- 拓展维纳攻击，需要比较扎实的连分数基础和格攻击的基础。

# Boneh and Durfee攻击

- 前面介绍了维纳攻击和拓展维纳攻击，维纳攻击可以看作是尝试在模NNN下简化的密钥方程。而`Boneh`和`Durfee`证明了一种更强大的攻击方法，即通过尝试在模公钥指数eee下解决密钥方程。
- 具体而言，就是解如下同余方程：

−k(N−s)≡1 mod( e)-k(N-s)\equiv 1~mod(~e)
−k(N−s)≡1 mod( e)

- 通过解这个方程中的未知数kkk和sss，可以对私钥指数d<N0.292d<N^{0.292}d<N0.292的RSA进行启发式攻击。这是目前已知最强大的正对小私钥指数的RSA攻击之一，适用于平衡素数的情况，并且不需要是部分密钥泄露攻击或不需要素数的特殊性质。
- 在这部分攻击中展示的所有基于格的攻击，我们假设素数是平衡的，且公钥指数和私钥指数都是模ϕ(N)\phi(N)ϕ(N)下定义的。接下来要了解`Boneh`和`Durfee`对任意大小公钥指数的攻击完整的推导，并且简要介绍`Blömer`和`May`的变种。
- 以下简称`BD`攻击

## BD攻击 推导

- 先重新陈述`Boneh`和`Durfee`针对小私钥指数RSA基于格的攻击，适用于任意公共指数。由于该结果依赖尚未证明的假设，我们只能将其表述为一种攻击方法，描述如下：

  - 对于任意的ε>0\varepsilon >0ε>0，都存在一个n0n_0n0​，使得当n>n0n>n_0n>n0​时如下结论成立
  - 设N=pqN=pqN=pq是一个`n`位的RSA模数，并且p、qp、qp、q是平衡素数；设(e,N)(e,N)(e,N)是有效的公钥对，设ddd是其对应的定义在模ϕ(N)\phi(N)ϕ(N)下的私钥指数
  - 设e=Nα,d=Nδe=N^{\alpha},d=N^{\delta}e=Nα,d=Nδ，在给定公钥的情况下，如果私钥满足δ<76−131+6α−ε\delta <\frac{7}{6}-\frac{1}{3}\sqrt{1+6\alpha}-\varepsilonδ<67​−31​1+6α​−ε，那么只要满足两个假设，就可以在关于log(N)log(N)log(N)的多项式时间内对模数NNN进行分解。
  - 假设1：在ZZZ或ZNZ_NZN​上具有已知小解的多项式，只存在唯一的一个小解。
  - 假设2：由`LLL`规约后的基向量所得到的这些多项式代数意义上彼此独立。
- 对于`Boneh`和`Durfee`攻击的说明：

  - 考虑密钥等式ed=1+k(N−s)ed=1+k(N-s)ed=1+k(N−s)，将这个密钥等式模eee就可以得到：kN−ks+1≡0 mod( e)kN-ks+1\equiv 0 ~mod(~e)kN−ks+1≡0 mod( e)，其中kkk和sss是未知量。
  - 这就启发我们寻找这个二元多项式的小根：fe(x,y)∈Z[x,y]:fe(x,y)=Nx+xy+1f_e(x,y)\in Z[x,y]: f_e(x,y)=Nx+xy+1fe​(x,y)∈Z[x,y]:fe​(x,y)=Nx+xy+1，其中(x0,y0)=(k,−s)(x_0,y_0)=(k,-s)(x0​,y0​)=(k,−s)是fe(x,y)f_e(x,y)fe​(x,y)模eee下的根。
  - 设e=Nαe=N^{\alpha}e=Nα和d=Nδd=N^{\delta}d=Nδ，注意期望得到的根满足：
    - ∣x0∣=k=ed−1ϕ(N)<ed12N=2Nα+δ−1|x_0|=k=\frac{ed-1}{\phi(N)}<\frac{ed}{\frac{1}{2}N}=2N^{\alpha+\delta-1}∣x0​∣=k=ϕ(N)ed−1​<21​Ned​=2Nα+δ−1
    - ∣y0∣=∣−s∣=p+q−1<3N12|y_0|=|-s|=p+q-1<3N^{\frac{1}{2}}∣y0​∣=∣−s∣=p+q−1<3N21​
    - 其中我们使用的ϕ(N)>12N\phi(N)>\frac{1}{2}Nϕ(N)>21​N并且s<3N12s<3N^{\frac{1}{2}}s<3N21​因为加密使用的素数是平衡素数。
  - 因此就可以将这两个变量的界限分别定为：X=2Nα+δ−1X=2N^{\alpha+\delta-1}X=2Nα+δ−1和Y=3N12Y=3N^{\frac{1}{2}}Y=3N21​，使用多项式fe(x,y)f_e(x,y)fe​(x,y)和界限XXX和YYY就可以构造一个格，使得该格中的每个元素都对应于一个多项式，并且该多项式在模eee的某个幂意义下都以(x0,y0)(x_0,y_0)(x0​,y0​)为根。
  - 对某个固定的整数m>0m>0m>0，定义如下多项式：
    - gi,k(x,y):=xife(x,y)kem−kg_{i,k}(x,y):=x^{i}f_e(x,y)^{k}e^{m-k}gi,k​(x,y):=xife​(x,y)kem−k
    - hj,k(x,y):=yjfe(x,y)kem−kh_{j,k}(x,y):=y^{j}f_e(x,y)^{k}e^{m-k}hj,k​(x,y):=yjfe​(x,y)kem−k
    - 其中gi,k(x,y)g_{i,k}(x,y)gi,k​(x,y)被称为`x-移位`，hj,k(x,y)h_{j,k}(x,y)hj,k​(x,y)被称为`y-移位`。因为他们分别通过乘xxx或yyy的幂，对基础多项式fe(x,y)f_e(x,y)fe​(x,y)进行位移。
  - 在这种构造下可以注意到：对于任意i,j≥0i,j≥0i,j≥0以及0≤k≤m0≤k≤m0≤k≤m，如果(x0,y0)(x_0,y_0)(x0​,y0​)是模fe(x,y)f_e(x,y)fe​(x,y)在模eee意义下的一个根，那么它同样也是gi,k(x,y)g_{i,k}(x,y)gi,k​(x,y)和hj,k(x,y)h_{j,k}(x,y)hj,k​(x,y)在模eme^{m}em意义下的一个根。也就是如下式子，下面这个式子是后续造格利用Coppersmith方法的关键基础：

  fe(x0,y0)≡0 mod( e)⇒{gi,k(x0,y0)≡0 mod( em)hj,k(x0,y0)≡0 mod( em)⋅⋅⋅⋅⋅⋅①f_e(x_0,y_0)\equiv 0~mod(~e)\Rightarrow
  \begin{cases}
  g_{i,k}(x_0,y_0)\equiv 0~mod(~e^{m})\\
  h_{j,k}(x_0,y_0)\equiv 0~mod(~e^{m})
  \end{cases}······①
  fe​(x0​,y0​)≡0 mod( e)⇒{gi,k​(x0​,y0​)≡0 mod( em)hj,k​(x0​,y0​)≡0 mod( em)​⋅⋅⋅⋅⋅⋅①

  - 接下来，利用多项式gi,k(xX,yY)g_{i,k}(xX,yY)gi,k​(xX,yY)和hj,k(xX,yY)h_{j,k}(xX,yY)hj,k​(xX,yY)的系数向量（其中XXX和YYY是前面定义的x0x_0x0​和y0y_0y0​的界），我们可以造出一个格LLL的基矩阵B\mathbf{B}B。该格中的每个向量，都是多项式gi,k(xX,yY)g_{i,k}(xX,yY)gi,k​(xX,yY)和hj,k(xX,yY)h_{j,k}(xX,yY)hj,k​(xX,yY)的系数向量，而这个多项式f(xX,yY)f(xX,yY)f(xX,yY)正是由gi,k(xX,yY)g_{i,k}(xX,yY)gi,k​(xX,yY)和hj,k(xX,yY)h_{j,k}(xX,yY)hj,k​(xX,yY)整数线性组合得到的。
  - 于是由式子①就可以推出这些多项式f(x,y)f(x,y)f(x,y)中的每一个都满足如下性质：fe(x0,y0)≡0 mod( e)→f(x0,y0)≡0 mod( em)f_e(x_0,y_0)\equiv 0~mod(~e)\rightarrow f(x_0,y_0)\equiv 0~mod(~e^{m})fe​(x0​,y0​)≡0 mod( e)→f(x0​,y0​)≡0 mod( em)
  - 因此每一个在格中的向量vvv都是相应的一个在模eme^mem下有根(x0,y0)(x_0,y_0)(x0​,y0​)的多项式f(x,y)f(x,y)f(x,y)，因此`Boneh`和`Durfee`所使用的基矩阵具体构造我们将其记为BBD\mathbf{B_{BD}}BBD​是由如下多项式的系数向量所组成的，其中下面的整数t>0t>0t>0，并且具有如下特征：

  {gi,k(xX,yY)∣0≤k≤m,0≤i≤m−k}{hj,k(xX,yY)∣0≤k≤m,1≤j≤t}\begin{array}{l}
  \{g_{i,k}(xX,yY)|0≤k≤m,0≤i≤m-k\}\\
  \{h_{j,k}(xX,yY)|0≤k≤m,1≤j≤t\}
  \end{array}
  {gi,k​(xX,yY)∣0≤k≤m,0≤i≤m−k}{hj,k​(xX,yY)∣0≤k≤m,1≤j≤t}​

  - 对于造出来的基矩阵从行的角度看：
    - 有ω=(m+1)(m+2)2+t(m+1)\omega=\frac{(m+1)(m+2)}{2}+t(m+1)ω=2(m+1)(m+2)​+t(m+1)总数个基向量并且它们都是线性无关的。
    - 因此这个格的维数为：dim(LBD)=ωdim(L_{BD})=\omegadim(LBD​)=ω，并且行和列被重新排列使得这个基矩阵是下三角矩阵。
    - 对于行来说，自顶向下，首先是放置`x-位移`多项式gi,k(xX,yY)g_{i,k}(xX,yY)gi,k​(xX,yY)，按照l=i+kl=i+kl=i+k的值递增排列，其中l=0,...,ml=0,...,ml=0,...,m；对于固定的lll，这写多项式按照k=0,...,lk=0,...,lk=0,...,l的递增顺序排列
    - 接下来放置的是`y-位移`多项式hj,k(xX,yY)h_{j,k}(xX,yY)hj,k​(xX,yY)，按照j=1,...,tj=1,...,tj=1,...,t的递增顺序排列；对于每个固定的jjj，这些多项式再按照k=0,....,mk=0,....,mk=0,....,m
    - 在这种向量的递增顺序排列下，每一个新的基向量都会恰好引入一个此前所以基向量都没有出现过的单项式。
  - 从列的角度看：
    - 对列从左到右进行排序，使得第nnn列对应的正是第nnn行所引入的那个单项式。具体来说就是前ωx=(m+1)(m+2)2\omega_x=\frac{(m+1)(m+2)}{2}ωx​=2(m+1)(m+2)​列对应的单项式xiykx^{i}y^{k}xiyk，它们按照i=0,...,mi=0,...,mi=0,...,m递增排列，对于每个固定的iii再按照k=0,...,ik=0,...,ik=0,...,i排列。这些对应的就是`x-移位`多项式中的单项式
    - 剩下的ωy=t(m+1)\omega_y=t(m+1)ωy​=t(m+1)列对应的单项式，xkyj+kx^{k}y^{j+k}xkyj+k它们按照j=1,...,tj=1,...,tj=1,...,t递增排列，对于每个固定的jjj，再按照k=0,...,mk=0,...,mk=0,...,m递增排列。这些列对应的是只出现在`y-移位`多项式中的单项式。
  - 在下图中，当m=2、t=1m=2、t=1m=2、t=1时，给出了这种排序下的基矩阵BBDB_{BD}BBD​，在这种基矩阵的排序方式下，其对角线元素为
    - 对于`x-位移`多项式对角线的元素是：Xi+kYkem−kX^{i+k}Y^{k}e^{m-k}Xi+kYkem−k
    - 对于`y-位移`多项式对角线的元素是：XkYj+kem−kX^{k}Y^{j+k}e^{m-k}XkYj+kem−k
    - 由于vol(LBD)=∣det(BBD)∣vol(L_{BD})=|det(B_{BD})|vol(LBD​)=∣det(BBD​)∣，而BBDB_{BD}BBD​的行列式在这里仅仅等于其对角线元素的乘积，因此格LBDL_{BD}LBD​的体积很容易计算出来。
    - 计算结果为：vol(LBD)=(Πk=0mΠi=0m−kXi+kYkem−k)(Πk=0mΠj=1tXkYj+kem−k)=(eX)m(m+1)(m+2)3+tm(m+1)2Ym(m+1)(m+2)6+t(m+1)(m+t+1)2vol(L_{BD})=(\Pi^{m}_{k=0}\Pi^{m-k}_{i=0}X^{i+k}Y^{k}e^{m-k})(\Pi^{m}_{k=0}\Pi^{t}_{j=1}X^{k}Y^{j+k}e^{m-k})=(eX)^{\frac{m(m+1)(m+2)}{3}+\frac{tm(m+1)}{2}}Y^{\frac{m(m+1)(m+2)}{6}+\frac{t(m+1)(m+t+1)}{2}}vol(LBD​)=(Πk=0m​Πi=0m−k​Xi+kYkem−k)(Πk=0m​Πj=1t​XkYj+kem−k)=(eX)3m(m+1)(m+2)​+2tm(m+1)​Y6m(m+1)(m+2)​+2t(m+1)(m+t+1)​
    - 其中第一个双重乘积对应于来自`x-位移`多项式的贡献(这样的多项式有ωx\omega_xωx​个)，第二个双重乘积对应于`y-位移`多项式的贡献（这样的多项式有ωy\omega_yωy​个）。

  ![image-20260211133550920](./images/02.webp)

  - 对格LBDL_{BD}LBD​使用LLL算法计算出规约后的基向量，由Coppersmith方法以及对应的多项式结论就可以得到，规约后的基向量最小的两个向量对应于线性无关的多项式p1(x,y),p2(x,y)p_1(x,y),p_2(x,y)p1​(x,y),p2​(x,y)，它们满足：∣∣p1(xX,yY)∣∣≤∣∣p2(xX,yY)∣∣≤2ω4vol1ω−1||p_1(xX,yY)||≤||p_2(xX,yY)||≤2^{\frac{\omega}{4}}vol^{\frac{1}{\omega-1}}∣∣p1​(xX,yY)∣∣≤∣∣p2​(xX,yY)∣∣≤24ω​volω−11​
  - 如果这两个多项式中较大的哪个也满足∣∣p2(xX,yY)∣∣<ω−12em||p_2(xX,yY)||<\omega^{-\frac{1}{2}}e^{m}∣∣p2​(xX,yY)∣∣<ω−21​em，那么根据`Howgrave-Graham`的结果，并将其应用到二元多项式的情形，我们知道(x0,y0)(x_0,y_0)(x0​,y0​)是多项式p1(x,y)p_1(x,y)p1​(x,y)和p2(x,y)p_2(x,y)p2​(x,y)在整数环上的一个公共根。满足这个公共根的一个充分条件就是：2ω4vol(L)1ω−1<ω−12em2^{\frac{\omega}{4}}vol(L)^{\frac{1}{\omega-1}}<\omega^{-\frac{1}{2}}e^{m}24ω​vol(L)ω−11​<ω−21​em
  - 或者更简单地写成：vol(L)<2−ω(ω−1)4ω−(ω−1)2em(ω−1)=γem(ω−1)vol(L)<2^{\frac{-\omega(\omega-1)}{4}}\omega^{\frac{-(\omega-1)}{2}}e^{m(\omega-1)}=\gamma e^{m(\omega-1)}vol(L)<24−ω(ω−1)​ω2−(ω−1)​em(ω−1)=γem(ω−1)，该式记为③式，其中：γ=2−ω(ω−1)4ω−(ω−1)2\gamma=2^{\frac{-\omega(\omega-1)}{4}}\omega^{\frac{-(\omega-1)}{2}}γ=24−ω(ω−1)​ω2−(ω−1)​，是一个常数（当m和t固定的时候），这是该攻击能够成功的条件
- 只要格LBDL_{BD}LBD​的体积满足上述不等式，多项式p1(x,y)p_1(x,y)p1​(x,y)和p2(x,y)p_2(x,y)p2​(x,y)就都以(x0,y0)(x_0,y_0)(x0​,y0​)作为其整数意义下的一个根。如果这两个多项式在代数上相互独立，那么我们就可以对p1(x,y)p_1(x,y)p1​(x,y)和p2(x,y)p_2(x,y)p2​(x,y)关于变量x计算它们的结式，从而得到一个多项式：p1,2(y)p_{1,2}(y)p1,2​(y)该多项式在整数上以y0=−sy_0=-sy0​=−s作为根。
- 接着，可以使用标准的一元整数多项式求根技术来求出y0y_0y0​，当sss已知之后，我们就可以计算：ϕ(N)=N−s\phi(N)=N-sϕ(N)=N−s，并且很容易地对模数NNN进行因数分解。
- 需要注意的是，上述结论对于所有满足∣x0′∣<X|x_0'|<X∣x0′​∣<X以及∣y0′∣<Y|y_0'|<Y∣y0′​∣<Y的、使得fe(x,y)≡0 mod( e)f_e(x,y)\equiv 0~mod(~e)fe​(x,y)≡0 mod( e)的根(x0′,y0′)(x_0',y_0')(x0′​,y0′​)都成立。我们假设只存在唯一的解（上面描述过的假设）
- 尽管这个使能条件在理论上是完全正确的，但是它并没有针对α\alphaα和δ\deltaδ等输入参数，提供关于该攻击成功性的太多直观认识。为了推导出一个更有用的使用条件，尤其是攻击结论所给出的条件，我们需要做出一些假设并进行简化。

  - 首先我们忽略③式中γ=2−ω(ω−1)4ω−(ω−1)2\gamma=2^{\frac{-\omega(\omega-1)}{4}}\omega^{\frac{-(\omega-1)}{2}}γ=24−ω(ω−1)​ω2−(ω−1)​，因为一但mmm和ttt被选定，这个因子就是一个固定常数，通常考虑足够大的NNN，也就是eee会比较大，这个固定常数就可以被认为是很小，可以忽略不计
  - 接下来将X=2Nα+δ−1,Y=3N12,e=NαX=2N^{\alpha+\delta-1},Y=3N^{\frac{1}{2}},e=N^{\alpha}X=2Nα+δ−1,Y=3N21​,e=Nα，代入到使能条件中，并设：t=τmt=\tau mt=τm其中τ>0\tau>0τ>0为某个实数，与处理γ\gammaγ的方式相同，我们忽略XXX和YYY中的小常数因子。
  - 得出忽略后有不等式：N(τ24+(α+δ2−14)+2α3+δ3−14)m3+o(m3)<N(ατ+α2)m3+o(m3)N^{(\frac{\tau^2}{4}+(\alpha+\frac{\delta}{2}-\frac{1}{4})+\frac{2\alpha}{3}+\frac{\delta}{3}-\frac{1}{4})m^{3}+o(m^{3})}<N^{(\alpha\tau+\frac{\alpha}{2})m^{3}+o(m^3)}N(4τ2​+(α+2δ​−41​)+32α​+3δ​−41​)m3+o(m3)<N(ατ+2α​)m3+o(m3)，其中我们只保留了来自m3m^3m3项的贡献。对于足够大的mmm（这可能需要考虑更大的NNN，以保证γ\gammaγ仍然可以忽略），我们可以使所以o(m3)o(m^3)o(m3)级别的贡献变得任意小。忽略这些低阶项，我们只关注m3m^3m3项的系数，关于指数的条件就可以被简化：14τ2+(δ2−14)τ+α6+δ3−14<0\frac{1}{4}\tau^{2}+(\frac{\delta}{2}-\frac{1}{4})\tau+\frac{\alpha}{6}+\frac{\delta}{3}-\frac{1}{4}<041​τ2+(2δ​−41​)τ+6α​+3δ​−41​<0
  - 注意对于任意的α\alphaα和δ\deltaδ，当τ=τmin=12−δ\tau=\tau_{min}=\frac{1}{2}-\deltaτ=τmin​=21​−δ时，该不等式的左端取得最小值。将这一取值代回不等式并重新整理后，可以得到

  −14δ2+712δ+α6−516<0-\frac{1}{4}\delta^{2}+\frac{7}{12}\delta+\frac{\alpha}{6}-\frac{5}{16}<0
  −41​δ2+127​δ+6α​−165​<0

  - 解出这个不等式就会得到新的使用条件：δ<76−131+6α−ε\delta<\frac{7}{6}-\frac{1}{3}\sqrt{1+6\alpha}-\varepsilonδ<67​−31​1+6α​−ε，其中加入了一个ε>0\varepsilon>0ε>0用来补偿前面被忽略的常数因子以及被舍弃的低阶项。通过取足够大的NNN和mmm，这个修正项可以被做的任意接近于零
  - 因此对于足够大的NNN，如果私钥指数d=Nδd=N^{\delta}d=Nδ，满足使用条件δ<76−131+6α−ε\delta<\frac{7}{6}-\frac{1}{3}\sqrt{1+6\alpha}-\varepsilonδ<67​−31​1+6α​−ε那么就可以找到两个以(x0,y0)=(k,−s)(x_0,y_0)=(k,-s)(x0​,y0​)=(k,−s)为根的多项式。如果这两个多项式在代数上相互独立，那么就可以计算出y0=−sy_0=-sy0​=−s，并利用它对模数进行分解，由于所以计算都可以在关于log(N)log(N)log(N)的多项式时间内完成，因此结论成立。
  - 在一个典型的小私钥指数RSA实例中，公钥指数的大小通常与模数的大小大致相同，使用近似的上述攻击中的条件就可以转换为δ<76−131+6α−ε\delta<\frac{7}{6}-\frac{1}{3}\sqrt{1+6\alpha}-\varepsilonδ<67​−31​1+6α​−ε，因此，对于足够大的模数，如果所使用的私钥指数满足上述界限，RSA将被认为是不安全的。

## BD 攻击 例题1

- 题目来源：[Coppersmith 攻击](https://www.ruanx.net/coppersmith/)
- 题目附件如下：

```python
[+]n=0xbadd260d14ea665b62e7d2e634f20a6382ac369cd44017305b69cf3a2694667ee651acded7085e0757d169b090f29f3f86fec255746674ffa8a6a3e1c9e1861003eb39f82cf74d84cc18e345f60865f998b33fc182a1a4ffa71f5ae48a1b5cb4c5f154b0997dc9b001e441815ce59c6c825f064fdca678858758dc2cebbc4d27

[+]d=random.getrandbits(1024*0.270)

[+]e=invmod(d,phin)

[+]hex(e)=0x11722b54dd6f3ad9ce81da6f6ecb0acaf2cbc3885841d08b32abc0672d1a7293f9856db8f9407dc05f6f373a2d9246752a7cc7b1b6923f1827adfaeefc811e6e5989cce9f00897cfc1fc57987cce4862b5343bc8e91ddf2bd9e23aea9316a69f28f407cfe324d546a7dde13eb0bd052f694aefe8ec0f5298800277dbab4a33bb

[+]m=random.getrandbits(512)

[+]c=pow(m,e,n)=0xe3505f41ec936cf6bd8ae344bfec85746dc7d87a5943b3a7136482dd7b980f68f52c887585d1c7ca099310c4da2f70d4d5345d3641428797030177da6cc0d41e7b28d0abce694157c611697df8d0add3d900c00f778ac3428f341f47ecc4d868c6c5de0724b0c3403296d84f26736aa66f7905d498fa1862ca59e97f8f866c

[-]long_to_bytes(m).encode('hex')=
```

## BD 攻击 例题2

- 题目来源：[BUUCTF在线评测](<https://buuoj.cn/match/matches/215/challenges#Strange> RSA)
- 题目附件如下：

```python
import random
from secret import flag, hint
from Crypto.Util.number import getPrime, GCD, bytes_to_long, inverse

def generate_flag_params(keysize=256):
    while True:
        p, q = getPrime(keysize), getPrime(keysize)
        N = p * q
        A = (p**4 - 1) * (q**4 - 1)

        while True:
            u = random.randint(2, 1 << 26)
            v = random.randint(2, 1 << 26)
            if GCD(u, v) == 1:
                break

        w = random.randint(-(v * N) + 1, v * N - 1)
        numerator = w + A * v
        if numerator % u != 0:
            continue

        e = numerator // u
        if e <= 0 or GCD(A, e) != 1:
            continue

        return {'N': N, 'u': u, 'v': v, 'e': e}

def generate_hint_params(u, v, keysize=512):
    p, q = getPrime(keysize), getPrime(keysize)
    N = p*q
    phi = (p-1)*(q-1)
    e1, e2 = 0, 0
    while True:
        try:
            x = getPrime(256)
            d1 = (v+u)*x
            d2 = (v-u)*x
            e1 = inverse(d1, phi)
            e2 = inverse(d2, phi)
            break
        except:
            continue

    return {'e1': e1, 'e2': e2, 'N': N}

def encrypt(flag, hint):
    params = generate_flag_params()
    N1, u, v, e1 = params['N'], params['u'], params['v'], params['e']
    e2, e3, N2 = generate_hint_params(u, v)

    flag_ct = pow(bytes_to_long(flag), e1, N1)
    hint_ct = pow(bytes_to_long(hint), random.choice([e2, e3]), N2)

    return {
        'flag_ct': flag_ct,
        'hint_ct': hint_ct,
        'N1': N1,
        'N2': N2,
        'e1': e1,
        'e2': e2,
        'e3': e3
    }

if __name__ == '__main__':
    res = encrypt(flag, hint)
    print(f'flag ciphertext: {res["flag_ct"]}')
    print(f'hint ciphertext: {res["hint_ct"]}')
    print(f'N1: {res["N1"]}')
    print(f'N2: {res["N2"]}')
    print(f'e1: {res["e1"]}')
    print(f'e2: {res["e2"]}')
    print(f'e3: {res["e3"]}')

    # flag_ct = 3304275694820454674685997231149613707569155279977829020394149986905099581809908257209756187158847732534210083918959247704733651870464045546533643246315075
    # hint_ct = 92640601724170927054025127187177279602224180611842629533022715235486983387366622510122048491911345879387849666443268190910926361909061627381467094692466413099146606063231426714299807657192175870860604519763163994726401817194260892563952333383283965304691493157326860489170198604706615586060763745868090002740
    # N1 = 7348121907179526913580177851026954330752768738291896096735058973559480119932817354982584848148959373549116865913413457772773261195054845650206020666330991
    # N2 = 107505436651153972868256172927458682863384962980950626300023016225072477035531962210081972740487894427658040878262205693734911880215972363343499849037411996091935215324499998500280001539069563664673471788918797180228775246203241297837846844704493266809513512780251834022988415242950525647295962207347676276159
    # e1 = 46483493180168456907876964472003342599505589423824575610973682748466876137876722746536417805454147792987530564436875226141952843276430892859209813871491418332469407742523023206446900477888407552315053106617523965303933309326359897043169707586465120984991379773865649114063608940450932600749494216244527815359
    # e2 = 45077696779822473738225957332830108221557084179697632022751654753481408195463722246182963143687869636871041685807164964262563391336227375090607312507452525793175139773473714173537596307343530651384764927086658506652872283207536853955899859738928440798959619962363749291669111681250920552149008464286936309009
    # e3 = 23550626043318531686392597908767473613369638520090152127370654817423383818034484441592543825793324637247596257173381762273905254049903422039592935871962187682259917270517329309332496277455914971819636329971254701142348560600765095893262007065327568577225527780321485212099754825195447682395092115782178271206767089362177657624379873520519398661669609981034432208973165597218334711366939977911593062941916527006025062935544853270685363226130039339985009309168493915830639441795502226746782561939904234398557509011544985054339634943750567054335128439233603858646704023191283512166289385748291358620388592170413196949907
```

## BD 攻击 板子1

- sagemath板子如下：

```python
import time

"""
设置debug模式将展示更大关于格、界限、向量的信息。
"""
debug = True

"""
设置strict为True，当我们在方阵中没有一个正确的上界，程序将停止这个算法(并且会返回(-1,-1)),
注意：这并不意味着没有解，因为理论上的上界与实际结果相差很远，这就是为什么strict = False
"""
strict = False

"""
这是实验性质的,但是到目前为止已经产生了显著结果。
它尝试尽可能的在保证效率的同时，尽可能地简化格。
我们没有理由不使用这个选项，但是如果不奏效，应该试试禁用它。
"""
helpful_only = True
dimension_min = 7 # 如果格达到这个维度,则停止移除。

############################################
# Functions
##########################################

# 展示有效的向量数量
def helpful_vectors(BB, modulus):
    nothelpful = 0
    for ii in range(BB.dimensions()[0]):
        if BB[ii,ii] >= modulus:
            nothelpful += 1

    print (nothelpful, "/", BB.dimensions()[0], " vectors are not helpful")

# 展示矩阵带有0和x的矩阵图
def matrix_overview(BB, bound):
    for ii in range(BB.dimensions()[0]):
        a = ('%02d ' % ii)
        for jj in range(BB.dimensions()[1]):
            a += '0' if BB[ii,jj] == 0 else 'X'
            if BB.dimensions()[0] < 60:
                a += ' '
        if BB[ii, ii] >= bound:
            a += '~'
        print (a)

# 尝试移除没有用的向量
# 我们开始当前的=n-1
def remove_unhelpful(BB, monomials, bound, current):
    # 递归函数的结束
    if current == -1 or BB.dimensions()[0] <= dimension_min:
        return BB

    # 我们开始检查末尾
    for ii in range(current, -1, -1):
        # 如果是没有用的向量i:
        if BB[ii, ii] >= bound:
            affected_vectors = 0
            affected_vector_index = 0
            # 让我们来检查一下它是否影响了其他向量
            for jj in range(ii + 1, BB.dimensions()[0]):
                # 如果另一个向量被影响:
                # 我们增加数量
                if BB[jj, ii] != 0:
                    affected_vectors += 1
                    affected_vector_index = jj

            # level:0
            # 如果最后没有其他向量被影响
            # 我们移除它
            if affected_vectors == 0:
                print ("* removing unhelpful vector", ii)
                BB = BB.delete_columns([ii])
                BB = BB.delete_rows([ii])
                monomials.pop(ii)
                BB = remove_unhelpful(BB, monomials, bound, ii-1)
                return BB

            # level:1
            # 如果检查到有一个向量被影响
            # 如果它影响到了其他向量
            elif affected_vectors == 1:
                affected_deeper = True
                for kk in range(affected_vector_index + 1, BB.dimensions()[0]):
                    # 如果它影响到了一个向量
                    # 我们放弃这个向量
                    if BB[kk, affected_vector_index] != 0:
                        affected_deeper = False
                # 如果没有其他向量受到影响，就将它们两都移除
                # 或者这个有用的向量与无用的向量相比，不过达不到很有用的标准，也将它两移除
                if affected_deeper and abs(bound - BB[affected_vector_index, affected_vector_index]) < abs(bound - BB[ii, ii]):
                    print ("* removing unhelpful vectors", ii, "and", affected_vector_index)
                    BB = BB.delete_columns([affected_vector_index, ii])
                    BB = BB.delete_rows([affected_vector_index, ii])
                    monomials.pop(affected_vector_index)
                    monomials.pop(ii)
                    BB = remove_unhelpful(BB, monomials, bound, ii-1)
                    return BB
    # 什么都没发生
    return BB

"""
Returns:
* 0,0  	求解失败
* -1,-1 设置`strict=true`同时行列式没有界
* x0,y0 找到解
"""
def boneh_durfee(pol, modulus, mm, tt, XX, YY):
    """Boneh and Durfee攻击
    Herrmann and May这两个人重新研究了Boneh and Durfee攻击

    找到一个解，如果满足:
    * d < N^delta
    * |x| < e^delta
    * |y| < e^0.5
   	其中 delta < 1 - sqrt(2)/2 ~ 0.292
    """

    # 替换(Herrman and May)
    PR.<u, x, y> = PolynomialRing(ZZ)
    Q = PR.quotient(x*y + 1 - u) # u = xy + 1
    polZ = Q(pol).lift()

    UU = XX*YY + 1

    # x-移位
    gg = []
    for kk in range(mm + 1):
        for ii in range(mm - kk + 1):
            xshift = x^ii * modulus^(mm - kk) * polZ(u, x, y)^kk
            gg.append(xshift)
    gg.sort()

    # x-移位单项式列表
    monomials = []
    for polynomial in gg:
        for monomial in polynomial.monomials():
            if monomial not in monomials:
                monomials.append(monomial)
    monomials.sort()

    # y位移 (被Herrman和May选择)
    for jj in range(1, tt + 1):
        for kk in range(floor(mm/tt) * jj, mm + 1):
            yshift = y^jj * polZ(u, x, y)^kk * modulus^(mm - kk)
            yshift = Q(yshift).lift()
            gg.append(yshift) # 代替

    # y位移单项式列表
    for jj in range(1, tt + 1):
        for kk in range(floor(mm/tt) * jj, mm + 1):
            monomials.append(u^kk * y^jj)

    # 构造格B
    nn = len(monomials)
    BB = Matrix(ZZ, nn)
    for ii in range(nn):
        BB[ii, 0] = gg[ii](0, 0, 0)
        for jj in range(1, ii + 1):
            if monomials[jj] in gg[ii].monomials():
                BB[ii, jj] = gg[ii].monomial_coefficient(monomials[jj]) * monomials[jj](UU,XX,YY)

    # 用于进行格基规约的原型
    if helpful_only:
        # 自动移除
        BB = remove_unhelpful(BB, monomials, modulus^mm, nn-1)
        # 重新设置维数
        nn = BB.dimensions()[0]
        if nn == 0:
            print ("failure")
            return 0,0

    # 如果向量是helpful，就检查
    if debug:
        helpful_vectors(BB, modulus^mm)

    # 如果行列式是正确地界，就检查
    det = BB.det()
    bound = modulus^(mm*nn)
    if det >= bound:
        print ("We do not have det < bound. Solutions might not be found.")
        print ("Try with highers m and t.")
        if debug:
            diff = (log(det) - log(bound)) / log(2)
            print ("size det(L) - size e^(m*n) = ", floor(diff))
        if strict:
            return -1, -1
    else:
        print ("det(L) < e^(m*n) (good! If a solution exists < N^delta, it will be found)")

    # 展示格基
    if debug:
        matrix_overview(BB, modulus^mm)

    # 默认LLL算法
    if debug:
        print ("optimizing basis of the lattice via LLL, this can take a long time")

    BB = BB.LLL()

    if debug:
        print ("LLL is done!")

    # 从LLL规约后的基向量b_i和b_j恢复出两个线性无关的多项式
    if debug:
        print ("looking for independent vectors in the lattice")
    found_polynomials = False

    for pol1_idx in range(nn - 1):
        for pol2_idx in range(pol1_idx + 1, nn):
            # 从b_i和b_j两个线性无关向量创建两个多项式
            PR.<w,z> = PolynomialRing(ZZ)
            pol1 = pol2 = 0
            for jj in range(nn):
                pol1 += monomials[jj](w*z+1,w,z) * BB[pol1_idx, jj] / monomials[jj](UU,XX,YY)
                pol2 += monomials[jj](w*z+1,w,z) * BB[pol2_idx, jj] / monomials[jj](UU,XX,YY)

            # 构造结式
            PR.<q> = PolynomialRing(ZZ)
            rr = pol1.resultant(pol2)

            # 判断是不是好的多项式环
            if rr.is_zero() or rr.monomials() == [1]:
                continue
            else:
                print ("found them, using vectors", pol1_idx, "and", pol2_idx)
                found_polynomials = True
                break
        if found_polynomials:
            break

    if not found_polynomials:
        print ("no independant vectors could be found. This should very rarely happen...")
        return 0, 0

    rr = rr(q, q)

    # 结式消元后就可以求根了
    soly = rr.roots()
	# 如果根为0，就是界限太小了
    if len(soly) == 0:
        print ("Your prediction (delta) is too small")
        return 0, 0

    soly = soly[0][0]
    ss = pol1(q, soly)
    solx = ss.roots()[0][0]

    #
    return solx, soly

def example():
    ############################################
    # 使用脚本的方法
    ##########################################

    #
    # 解决问题，编辑下面的值
    #

    # 模数
    N = 0xbadd260d14ea665b62e7d2e634f20a6382ac369cd44017305b69cf3a2694667ee651acded7085e0757d169b090f29f3f86fec255746674ffa8a6a3e1c9e1861003eb39f82cf74d84cc18e345f60865f998b33fc182a1a4ffa71f5ae48a1b5cb4c5f154b0997dc9b001e441815ce59c6c825f064fdca678858758dc2cebbc4d27
    # 公钥指数
    e = 0x11722b54dd6f3ad9ce81da6f6ecb0acaf2cbc3885841d08b32abc0672d1a7293f9856db8f9407dc05f6f373a2d9246752a7cc7b1b6923f1827adfaeefc811e6e5989cce9f00897cfc1fc57987cce4862b5343bc8e91ddf2bd9e23aea9316a69f28f407cfe324d546a7dde13eb0bd052f694aefe8ec0f5298800277dbab4a33bb

    # 关于私有指数的假设（理论最大值为0.292）
    delta = 0.280 # this means that d < N^delta

    #
    # 格 (调整这些值)
    #

    # 你应该调整这个值(在第一次运行之后), (例如增加m的值,直到找到一个解)
    m = 4 # 格的大小(越大越好,但是越大效率会越低)

    # 你需要精通格才能调整这些值
    t = int((1-2*delta) * m)  # Herrmann和May的优化
    X = 2*floor(N^delta)  # 这个界可能太大了
    Y = floor(N^(1/2))    # 如果p、q是平衡素数

    #
    # 不要修改下面的任何东西
    #

    # 设置解决问题的方程
    P.<x,y> = PolynomialRing(ZZ)
    A = int((N+1)/2)
    pol = 1 + x * (A + y)

    #
    # 找到解
    #

    # 测试界限
    if debug:
        print ("=== checking values ===")
        print ("* delta:", delta)
        print ("* delta < 0.292", delta < 0.292)
        print ("* size of e:", int(log(e)/log(2)))
        print ("* size of N:", int(log(N)/log(2)))
        print ("* m:", m, ", t:", t)

    # 开始boneh_durfee攻击
    if debug:
        print ("=== running algorithm ===")
        start_time = time.time()

    solx, soly = boneh_durfee(pol, e, m, t, X, Y)

    # 如果找到一个解
    if solx > 0:
        print ("=== solution found ===")
        if False:
            print ("x:", solx)
            print ("y:", soly)

        d = int(pol(solx, soly) / e)
        print ("private key found:", d)
    # 没有找到解
	else:
        print ("=== no solution was found ===")
	# 耗时
    if debug:
        print("=== %s seconds ===" % (time.time() - start_time))

if __name__ == "__main__":
    example()
```

## BD 攻击 板子2

- 尝试自己造个轮子。

# Boneh and Durfee 子格攻击

- 在上面的攻击中`Boneh and Durfee`展现了界限δ<0.2847\delta<0.2847δ<0.2847时能

# Blömer and May攻击
