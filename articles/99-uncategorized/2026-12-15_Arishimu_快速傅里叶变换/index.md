---
title: 快速傅里叶变换
author: Arishimu
blog_name: arishi
blog_url: https://arishi-blog.netlify.app/
source_url: https://arishi-blog.netlify.app/posts/algo/fft
published_at: '2026-12-15'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 求多项式各项系数之和只需代入 1．那只求奇数次项呢？只求一次项呢？
license: 版权归原作者所有
content_hash: sha256:e2813421a88665a8bec5c713ae6ea45519e0157569213ca36cee757a8c08e93f
---

> **原文标题**：快速傅里叶变换
> **作者 / 博客**：Arishimu（[arishi](https://arishi-blog.netlify.app/)）
> **原文链接**：<https://arishi-blog.netlify.app/posts/algo/fft>
> **发布日期**：2026-12-15 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

3663 字

18 分钟

快速傅里叶变换

2026-12-15

[Algorithm](/archive/?category=Algorithm)

/

 [Math](/archive/?tag=Math)

/

 [Algorithm](/archive/?tag=Algorithm)

/

 [Polynomial](/archive/?tag=Polynomial)

/

 [FFT](/archive/?tag=FFT)

给定两个多项式

A(x)=1+2x+3x2,B(x)=2+xA(x) = 1 + 2x + 3x^2,\quad B(x) = 2 + xA(x)=1+2x+3x2,B(x)=2+x

求 A(x)B(x)A(x)B(x)A(x)B(x) 的各项系数之和．

你当然不会老老实实地把两个多项式乘开再把系数加起来，直接取 x=1x = 1x=1，答案为 6×3=186 \times 3 = 186×3=18．

那只求奇数次项的系数之和呢？

记 C(x)=A(x)B(x)=c0+c1x+c2x2+c3x3C(x) = A(x)B(x) = c_0 + c_1x + c_2x^2 + c_3x^3C(x)=A(x)B(x)=c0​+c1​x+c2​x2+c3​x3，我们在取 x=1x = 1x=1 的基础上，再取一个 x=−1x = -1x=−1，于是

C(1)=c0+c1+c2+c3=6×3=18C(−1)=c0−c1+c2−c3=2×1=2\begin{aligned}
C(1) &= c_0 + c_1 + c_2 + c_3 = 6 \times 3 = 18 \\
C(-1) &= c_0 - c_1 + c_2 - c_3 = 2 \times 1 = 2
\end{aligned}C(1)C(−1)​=c0​+c1​+c2​+c3​=6×3=18=c0​−c1​+c2​−c3​=2×1=2​

两式相减再除以 222，得到 c1+c3=8c_1 + c_3 = 8c1​+c3​=8．顺带把差换成和，还能求出 c0+c2=10c_0 + c_2 = 10c0​+c2​=10．

那只求一次项系数呢？

> c1=1×1+2×2=5c_1 = 1 \times 1 + 2 \times 2 = 5c1​=1×1+2×2=5，小学数学．

## 多项式的点值表示

我们暂且忘掉小学数学．既然手头上已经有了 c1+c3c_1 + c_3c1​+c3​，再想办法弄到一个 c1−c3c_1 - c_3c1​−c3​ 不就行了？

回顾刚才的做法，对于任意的 x≠0x \ne 0x=0，都有

C(x)−C(−x)2x=c1+c3x2\frac{C(x) - C(-x)}{2x} = c_1 + c_3x^22xC(x)−C(−x)​=c1​+c3​x2

令 x2=−1x^2 = -1x2=−1 即可．

为了做个多项式乘法，还得把虚数请出来．

取 x=ix = \mathrm ix=i，得到

C(i)=(−2+2i)(2+i)=−6+2iC(−i)=(−2−2i)(2−i)=−6−2i\begin{aligned}
C(\mathrm i) &= (-2 + 2\mathrm i)(2 + \mathrm i) = -6 + 2\mathrm i \\
C(-\mathrm i) &= (-2 - 2\mathrm i)(2 - \mathrm i) = -6 - 2\mathrm i
\end{aligned}C(i)C(−i)​=(−2+2i)(2+i)=−6+2i=(−2−2i)(2−i)=−6−2i​

于是 c1−c3=2c_1 - c_3 = 2c1​−c3​=2，结合 c1+c3=8c_1 + c_3 = 8c1​+c3​=8，解得 c1=5c_1 = 5c1​=5，c3=3c_3 = 3c3​=3．

别忘了我们还可以将两式相加，得到 c0−c2=−6c_0 - c_2 = -6c0​−c2​=−6，结合 c0+c2=10c_0 + c_2 = 10c0​+c2​=10，解得 c0=2c_0 = 2c0​=2，c2=8c_2 = 8c2​=8．

至此我们把 C(x)C(x)C(x) 的所有系数都求出来了．

C(x)=2+5x+8x2+3x3C(x) = 2 + 5x + 8x^2 + 3x^3C(x)=2+5x+8x2+3x3
> 仔细想想，在求解 c0,c1,c2,c3c_0, c_1, c_2, c_3c0​,c1​,c2​,c3​ 的时候，我们还用得着知道 A(x)A(x)A(x) 和 B(x)B(x)B(x) 长啥样吗？

一个次数小于 nnn 的多项式 FFF，我们可以用它的 nnn 个系数 (a0,a1,⋯ ,an−1)(a_0, a_1, \cdots, a_{n-1})(a0​,a1​,⋯,an−1​) 唯一确定，也可以用它在 nnn 个**互异**的点 x0,x1,⋯ ,xn−1x_0, x_1, \cdots, x_{n-1}x0​,x1​,⋯,xn−1​ 上的取值唯一确定．前者称为多项式的**系数表示**，后者在约定好取值点后称为多项式的**点值表示**．

> 否则存在两个不同的多项式 F,GF, GF,G 在上述 nnn 个点处取值均相同，于是非零多项式 F−GF-GF−G 的次数小于 nnn，却有至少 nnn 个不同的根，矛盾．

一般地，设 A,BA, BA,B 的系数分别为 (a0,⋯ ,ap−1)(a_0,\cdots,a_{p-1})(a0​,⋯,ap−1​) 和 (b0,⋯ ,bq−1)(b_0,\cdots,b_{q-1})(b0​,⋯,bq−1​)，欲求 C=ABC = ABC=AB 的 p+q−1p+q-1p+q−1 个系数．在系数表示下，

ck=∑u+v=k0≤u<p, 0≤v<qaubvc_k = \sum_{\substack{u+v=k\\0\le u<p,\ 0\le v<q}} a_u b_vck​=u+v=k0≤u<p, 0≤v<q​∑​au​bv​

这就是序列 aaa 与 bbb 的**卷积**．朴素地枚举 u,vu, vu,v，时间复杂度为 O(pq)O(pq)O(pq)．

而在点值表示下，取 n≥p+q−1n \ge p+q-1n≥p+q−1，只需

C(xk)=A(xk)B(xk),k=0,1,⋯ ,n−1C(x_k) = A(x_k)B(x_k), \quad k = 0, 1, \cdots, n-1C(xk​)=A(xk​)B(xk​),k=0,1,⋯,n−1

时间复杂度为 O(n)O(n)O(n)．

好像多项式乘法已经做完了．

但给你的 A,BA, BA,B 是系数表示，要求你输出的 CCC 也是系数表示．光是将一个含 nnn 个系数的多项式代入 nnn 个点逐个求值，就已经花费了 O(n2)O(n^2)O(n2) 的时间，甚至还没开始做乘法．

## 取哪些点？

### 奇偶分治

刚才求奇数次项系数之和的时候，取了 xxx 和 −x-x−x，偶数次项算出来的结果完全一样，奇数次项也仅仅差了个负号．我们干脆把这两部分分开算．

设 F(x)=∑j=0n−1ajxjF(x) = \sum_{j=0}^{n-1} a_j x^jF(x)=∑j=0n−1​aj​xj，暂且假设 nnn 是 222 的幂，n≥2n \ge 2n≥2，则

F(x)=a0+a2x2+⋯+an−2xn−2⏟E(x2)+x(a1+a3x2+⋯+an−1xn−2)⏟O(x2)=E(x2)+xO(x2)\begin{aligned}
F(x) &= \underbrace{a_0 + a_2x^2 + \cdots + a_{n-2}x^{n-2}}_{E(x^2)} \\
&\quad + x\underbrace{(a_1 + a_3x^2 + \cdots + a_{n-1}x^{n-2})}_{O(x^2)} \\
&= E(x^2) + xO(x^2)
\end{aligned}F(x)​=E(x2)a0​+a2​x2+⋯+an−2​xn−2​​+xO(x2)(a1​+a3​x2+⋯+an−1​xn−2)​​=E(x2)+xO(x2)​

此时 E,OE, OE,O 各含有 n2\dfrac n22n​ 个系数．

但我们仍需将 x02,x12,⋯ ,xn−12x_0^2, x_1^2, \cdots, x_{n-1}^2x02​,x12​,⋯,xn−12​ 共 nnn 个数分别代入 E,OE, OE,O 中求值．多项式的规模减半了，求值点的个数却没有减半．

谁规定这 nnn 个数互异的？

我们规定的是 xkx_kxk​ 互异，没规定 xk2x_k^2xk2​ 也互异．只要取点的时候成对地取 x,−xx, -xx,−x，那么

F(x)=E(x2)+xO(x2)F(−x)=E(x2)−xO(x2)\begin{aligned}
F(x) &= E(x^2) + xO(x^2) \\
F(-x) &= E(x^2) - xO(x^2)
\end{aligned}F(x)F(−x)​=E(x2)+xO(x2)=E(x2)−xO(x2)​

求一次 E(x2),O(x2)E(x^2), O(x^2)E(x2),O(x2) 就能同时得到两个答案．

> 比如欲求 888 个点的点值，我们取 ±1,±2,±3,±4\pm 1, \pm 2, \pm 3, \pm 4±1,±2,±3,±4，于是只需求 E,OE, OE,O 分别在 1,4,9,161, 4, 9, 161,4,9,16 处的点值．
>
> 接下来呢？
>
> 1,4,9,161, 4, 9, 161,4,9,16 中连一对互为相反数的数都找不到．

### 单位根

那我们倒过来取．

当多项式只剩一个常数项时，代什么进去都一样，不妨代 111．往上一层，我们需要两个数，互为相反数，且平方后均为 111，于是取 1,−11, -11,−1．再往上一层，分别给 1,−11, -11,−1 开平方，各得一对相反数，便有了 1,−1,i,−i1, -1, \mathrm i, -\mathrm i1,−1,i,−i．

这不就是开头被我们拿来做多项式乘法的四个数吗？

n=1x=1{1}n=2x2=1{1,−1}n=4x4=1{1,−i,−1,i}n=8x8=1{±1,±i,±1+i2,±1−i2}\begin{array}{ccl}
n = 1 & x = 1 & \{1\} \\
n = 2 & x^2 = 1 & \{1, -1\} \\
n = 4 & x^4 = 1 & \{1, -\mathrm i, -1, \mathrm i\} \\
n = 8 & x^8 = 1 & \left\{\pm 1, \pm \mathrm i, \pm \dfrac{1+\mathrm i}{\sqrt 2}, \pm \dfrac{1-\mathrm i}{\sqrt 2}\right\}
\end{array}n=1n=2n=4n=8​x=1x2=1x4=1x8=1​{1}{1,−1}{1,−i,−1,i}{±1,±i,±2​1+i​,±2​1−i​}​

在复平面上，方程 xn=1x^n = 1xn=1 的 nnn 个根恰好将单位圆等分成了 nnn 份，我们称它们为 nnn 次**单位根**．从 111 出发，每次顺时针转过 2πn\dfrac{2\pi}{n}n2π​，相当于每次乘上

ωn=e−2πi/n=cos⁡2πn−isin⁡2πn\omega_n = e^{-2\pi\mathrm i/n} = \cos\frac{2\pi}{n} - \mathrm i\sin\frac{2\pi}{n}ωn​=e−2πi/n=cosn2π​−isinn2π​

于是这 nnn 个点依次为 ωn0,ωn1,⋯ ,ωnn−1\omega_n^0, \omega_n^1, \cdots, \omega_n^{n-1}ωn0​,ωn1​,⋯,ωnn−1​．

上述煞费苦心安排的两件事，反映在单位根上就是

ωnk+n/2=−ωnk(ωnk)2=ωn/2k\begin{aligned}
\omega_n^{k+n/2} &= -\omega_n^k \\
(\omega_n^k)^2 &= \omega_{n/2}^k
\end{aligned}ωnk+n/2​(ωnk​)2​=−ωnk​=ωn/2k​​

第一式保证了这次能够分治，第二式保证了**分治完还能接着分治**．

## DFT 和 FFT

将序列 a=(a0,a1,⋯ ,an−1)a = (a_0, a_1, \cdots, a_{n-1})a=(a0​,a1​,⋯,an−1​) 作为多项式 FFF 的系数，依次求出

yk=F(ωnk)=∑j=0n−1ajωnjk,0≤k<ny_k = F(\omega_n^k) = \sum_{j=0}^{n-1} a_j\omega_n^{jk}, \quad 0 \le k < nyk​=F(ωnk​)=j=0∑n−1​aj​ωnjk​,0≤k<n

从 aaa 到 yyy 的映射称为**离散傅里叶变换** (Discrete Fourier Transform, DFT)．

记偶数下标的系数组成的序列为 aea_eae​，奇数下标的系数组成的序列为 aoa_oao​，设

u=DFT⁡n/2(ae),v=DFT⁡n/2(ao)u = \operatorname{DFT}_{n/2}(a_e),\quad v = \operatorname{DFT}_{n/2}(a_o)u=DFTn/2​(ae​),v=DFTn/2​(ao​)

则 uk=E(ωn/2k)u_k = E(\omega_{n/2}^k)uk​=E(ωn/2k​)，vk=O(ωn/2k)v_k = O(\omega_{n/2}^k)vk​=O(ωn/2k​)．代入先前的式子，得到

yk=uk+ωnkvkyk+n/2=uk−ωnkvk0≤k<n2\begin{aligned}
y_k &= u_k + \omega_n^k v_k \\
y_{k+n/2} &= u_k - \omega_n^k v_k
\end{aligned}
\qquad 0 \le k < \frac n2yk​yk+n/2​​=uk​+ωnk​vk​=uk​−ωnk​vk​​0≤k<2n​

这个一加一减的过程称为**蝶形运算**．

> 用开头的 A(x)=1+2x+3x2A(x) = 1 + 2x + 3x^2A(x)=1+2x+3x2 试试．补足 444 个系数后
>
> (1,2,3,0)⟶{(1,3)→DFT⁡2(4,−2)(2,0)→DFT⁡2(2,2)(1, 2, 3, 0) \longrightarrow
> \begin{cases}
> (1, 3) \xrightarrow{\operatorname{DFT}_2} (4, -2) \\
> (2, 0) \xrightarrow{\operatorname{DFT}_2} (2, 2)
> \end{cases}(1,2,3,0)⟶{(1,3)DFT2​​(4,−2)(2,0)DFT2​​(2,2)​
>
> 注意 ω41=−i\omega_4^1 = -\mathrm iω41​=−i，于是
>
> y0=4+2=6y2=4−2=2y1=−2+(−i)⋅2=−2−2iy3=−2−(−i)⋅2=−2+2i\begin{aligned}
> y_0 &= 4 + 2 = 6 \\
> y_2 &= 4 - 2 = 2 \\
> y_1 &= -2 + (-\mathrm i) \cdot 2 = -2 - 2\mathrm i \\
> y_3 &= -2 - (-\mathrm i) \cdot 2 = -2 + 2\mathrm i
> \end{aligned}y0​y2​y1​y3​​=4+2=6=4−2=2=−2+(−i)⋅2=−2−2i=−2−(−i)⋅2=−2+2i​
>
> 正好是 A(1),A(−i),A(−1),A(i)A(1), A(-\mathrm i), A(-1), A(\mathrm i)A(1),A(−i),A(−1),A(i)．

当 n=1n = 1n=1 时，DFT⁡1(a0)=(a0)\operatorname{DFT}_1(a_0) = (a_0)DFT1​(a0​)=(a0​)．于是我们可以递归求解 DFT，时间复杂度满足

T(n)=2T(n/2)+O(n)=O(nlog⁡n)T(n) = 2T(n/2) + O(n) = O(n\log n)T(n)=2T(n/2)+O(n)=O(nlogn)

这便是一种**快速傅里叶变换** (Fast Fourier Transform, FFT)．

> DFT 对于任意正整数 nnn 都有定义．nnn 是 222 的幂这一限制，是我们自己为了能一路二分到 111 加上去的．

## 逆变换

A,BA, BA,B 做完 DFT 后对应位置相乘，得到

(6, −2−2i, 2, −2+2i)×(3, 2−i, 1, 2+i)=(18, −6−2i, 2, −6+2i)\begin{aligned}
& (6,\ -2-2\mathrm i,\ 2,\ -2+2\mathrm i) \\
{}\times{} & (3,\ 2-\mathrm i,\ 1,\ 2+\mathrm i) \\
{}={} & (18,\ -6-2\mathrm i,\ 2,\ -6+2\mathrm i)
\end{aligned}×=​(6, −2−2i, 2, −2+2i)(3, 2−i, 1, 2+i)(18, −6−2i, 2, −6+2i)​

现在给你最后这个序列，怎么把一次项系数 555 取出来？

先把这四个数加起来试试．

18+(−6−2i)+2+(−6+2i)=818 + (-6-2\mathrm i) + 2 + (-6+2\mathrm i) = 818+(−6−2i)+2+(−6+2i)=8

恰好是常数项的 444 倍．

这是因为代入 1,−i,−1,i1, -\mathrm i, -1, \mathrm i1,−i,−1,i 后，常数项自始至终都是 c0c_0c0​，而其他各项在求和的时候都被消掉了．比如二次项依次为 c2,−c2,c2,−c2c_2, -c_2, c_2, -c_2c2​,−c2​,c2​,−c2​．

那我们让一次项当常数项不就行了？

把每个 C(x)C(x)C(x) 除以相应的 xxx，

C(x)x=c0x−1+c1+c2x+c3x2\frac{C(x)}{x} = c_0 x^{-1} + c_1 + c_2x + c_3x^2xC(x)​=c0​x−1+c1​+c2​x+c3​x2

此时 x−1x^{-1}x−1 依次为 1,i,−1,−i1, \mathrm i, -1, -\mathrm i1,i,−1,−i，求和后照样被消掉．于是

c1=18+i(−6−2i)−2−i(−6+2i)4=5c_1 = \frac{18 + \mathrm i(-6-2\mathrm i) - 2 - \mathrm i(-6+2\mathrm i)}{4} = 5c1​=418+i(−6−2i)−2−i(−6+2i)​=5

现在的问题是，任意指定一项让它充当常数项，能否保证其他项都被消掉？

对于任意 d∈Zd \in \mathbb Zd∈Z，考虑

∑k=0n−1(ωnk)d=1+ωnd+(ωnd)2+⋯+(ωnd)n−1\sum_{k=0}^{n-1} (\omega_n^k)^d
= 1 + \omega_n^d + (\omega_n^d)^2 + \cdots + (\omega_n^d)^{n-1}k=0∑n−1​(ωnk​)d=1+ωnd​+(ωnd​)2+⋯+(ωnd​)n−1

当 n∣dn \mid dn∣d 时，公比为 111，和为 nnn．当 n∤dn \nmid dn∤d 时，公比不为 111，和为

1−(ωnd)n1−ωnd=1−11−ωnd=0\frac{1-(\omega_n^d)^n}{1-\omega_n^d} = \frac{1-1}{1-\omega_n^d} = 01−ωnd​1−(ωnd​)n​=1−ωnd​1−1​=0

欲求 FFF 的 rrr 次项系数 ara_rar​，将 F(x)F(x)F(x) 除以 xrx^rxr，在所有 nnn 次单位根处求值并求和，得到

∑k=0n−1ykωn−kr=∑k=0n−1∑j=0n−1ajωnk(j−r)=∑j=0n−1aj∑k=0n−1ωnk(j−r)=nar\begin{aligned}
\sum_{k=0}^{n-1} y_k\omega_n^{-kr}
&= \sum_{k=0}^{n-1} \sum_{j=0}^{n-1} a_j \omega_n^{k(j-r)} \\
&= \sum_{j=0}^{n-1} a_j \sum_{k=0}^{n-1} \omega_n^{k(j-r)} \\
&= n a_r
\end{aligned}k=0∑n−1​yk​ωn−kr​​=k=0∑n−1​j=0∑n−1​aj​ωnk(j−r)​=j=0∑n−1​aj​k=0∑n−1​ωnk(j−r)​=nar​​

最后一个等号用到了 0≤j,r<n0 \le j,r < n0≤j,r<n，此时 n∣(j−r)n \mid (j-r)n∣(j−r) 当且仅当 j=rj = rj=r．

于是我们有**离散傅里叶逆变换** (IDFT)

ar=1n∑k=0n−1yk(ωn−1)kra_r = \frac 1n \sum_{k=0}^{n-1} y_k (\omega_n^{-1})^{kr}ar​=n1​k=0∑n−1​yk​(ωn−1​)kr

把它和 DFT 的式子放在一起看，连代码都省得再写一份了．让单位根沿着单位圆逆时针转，做完 FFT 后将每个数除以 nnn 即可．

### 补零

再看看上面证明的最后一个等号．假如 jjj 能取到 nnn 呢？

这次我们求 A(x)2A(x)^2A(x)2，偷个懒，沿用之前已经算好的 AAA 的 444 个点值，各自平方，再做一遍逆变换．仅看常数项

62+(−2−2i)2+22+(−2+2i)24=10\frac{6^2 + (-2-2\mathrm i)^2 + 2^2 + (-2+2\mathrm i)^2}{4} = 10462+(−2−2i)2+22+(−2+2i)2​=10

常数项明明是 1×1=11 \times 1 = 11×1=1，哪来的 999？

A(x)2A(x)^2A(x)2 的最高次项为 9x49x^49x4，但我们取的这四个点无一例外地满足 x4=1x^4 = 1x4=1，于是 9x49x^49x4 堂而皇之地混进了常数项．

> 一般地，在 nnn 次单位根上，xr+n,xr+2n,⋯x^{r+n}, x^{r+2n}, \cdotsxr+n,xr+2n,⋯ 和 xrx^rxr 完全无法区分．从多项式同余的角度看，我们求得了 A(x)B(x)A(x)B(x)A(x)B(x) 除以 xn−1x^n-1xn−1 的余式．

因此，即使两个输入多项式各自都只需 333 个位置存储，乘积也要占用 555 个位置．为了方便二分，我们将两个输入都补零至长度 888，重新做变换．

### 和频率有什么关系？

把逆变换的式子稍微改写一下

ar=∑k=0n−1ykne2πikr/na_r = \sum_{k=0}^{n-1} \frac{y_k}{n} e^{2\pi\mathrm i kr/n}ar​=k=0∑n−1​nyk​​e2πikr/n

固定 kkk，让 rrr 依次取 0,1,⋯ ,n−10, 1, \cdots, n-10,1,⋯,n−1，相当于在复平面上从 111 出发，每一步逆时针转 2πkn\dfrac{2\pi k}{n}n2πk​，走完 nnn 步恰好转了 kkk 圈．

比如取 F(x)=1−x2F(x) = 1-x^2F(x)=1−x2，补足 444 个系数，得到

(1,0,−1,0)→DFT⁡4(0,2,0,2)(1, 0, -1, 0) \xrightarrow{\operatorname{DFT}_4} (0, 2, 0, 2)(1,0,−1,0)DFT4​​(0,2,0,2)

按照逆变换的说法

(1,0,−1,0)=12(1,i,−1,−i)+12(1,−i,−1,i)(1, 0, -1, 0)
= \frac 12 (1, \mathrm i, -1, -\mathrm i)
+ \frac 12 (1, -\mathrm i, -1, \mathrm i)(1,0,−1,0)=21​(1,i,−1,−i)+21​(1,−i,−1,i)

右边第一个括号里的数每次逆时针转 90∘90^\circ90∘，第二个括号里的数每次逆时针转 270∘270^\circ270∘，也就是顺时针转 90∘90^\circ90∘．两个转向相反的单位向量取平均，虚部被消掉，实部恰好是余弦．

假如每隔 14\dfrac 1441​ 秒采样一次，两个向量一个每秒逆时针转 111 圈，一个每秒顺时针转 111 圈，合成后得到的正是频率为 1 Hz1\,\mathrm{Hz}1Hz 的余弦信号在这四个时刻的采样值．

同样是 (0,2,0,2)(0,2,0,2)(0,2,0,2)，从多项式的角度看，我们得知了 F(−i)=F(i)=2F(-\mathrm i) = F(\mathrm i) = 2F(−i)=F(i)=2．从信号的角度看，我们得知了两个转向相反的分量的系数均为 24=12\dfrac 24 = \dfrac 1242​=21​．

## 递推实现

### 位逆序置换

考虑 n=8n = 8n=8 的情况．如果使用递归，我们会按如下方式拆分系数的下标

(0,1,2,3,4,5,6,7)→(0,2,4,6),(1,3,5,7)→(0,4),(2,6),(1,5),(3,7)→(0),(4),(2),(6),(1),(5),(3),(7)\begin{aligned}
& (0,1,2,3,4,5,6,7) \\
\to{} & (0,2,4,6), (1,3,5,7) \\
\to{} & (0,4), (2,6), (1,5), (3,7) \\
\to{} & (0), (4), (2), (6), (1), (5), (3), (7)
\end{aligned}→→→​(0,1,2,3,4,5,6,7)(0,2,4,6),(1,3,5,7)(0,4),(2,6),(1,5),(3,7)(0),(4),(2),(6),(1),(5),(3),(7)​

如果事先把系数按照最后一行的顺序排好，就能自底向上，先每 222 个一组做蝶形运算，再每 444 个一组，最后每 888 个一组．

下标 333 怎么跑到下标 666 的位置上去了？

3=(011)23 = (011)_23=(011)2​，第一次拆分它是奇数，分到右边．在 (1,3,5,7)(1,3,5,7)(1,3,5,7) 中它的下标为 111，又分到右边．在 (3,7)(3,7)(3,7) 中它的下标为 000，分到左边．

用 000 表示左，111 表示右，它走的路径为 110110110，即 (110)2=6(110)_2 = 6(110)2​=6．

每次判断奇偶性，判断的都是当前下标的最低位，分完组后组内下标恰好为原下标右移一位．所以原下标从低位到高位，依次决定了新下标从高位到低位的每一位．把所有下标都写成 log⁡2n\log_2 nlog2​n 位二进制数，倒过来读就行了．

> 按照 0,1,2,⋯ ,70,1,2,\cdots,70,1,2,⋯,7 的顺序枚举原下标，每次加 111 时，从低位往高位进位．那么我们同时维护翻转后的下标，只需从高位往低位进位即可．比如从 333 到 444
>
> 011⟶100110⟶001\begin{aligned}
> 011 &\longrightarrow 100 \\
> 110 &\longrightarrow 001
> \end{aligned}011110​⟶100⟶001​
>
> 翻转两次又回到原下标，因此只在原下标小于新下标时交换一次．

### 参考实现

输入两个非空整数序列的长度 p,qp,qp,q，然后分别按次数从低到高输入系数，输出乘积的 p+q−1p+q-1p+q−1 个系数．

下面的 `h` 是每个子问题合并前的长度，同一层的每一组都用到相同的 ω2hk\omega_{2h}^kω2hk​，因此每层只需预处理一份．

```cpp
#include <algorithm>#include <bit>#include <cmath>#include <complex>#include <cstddef>#include <iostream>#include <numbers>#include <vector>
using std::size_t;using Complex = std::complex<double>;using i64 = long long;
// n 是 2 的幂void fft(std::vector<Complex>& a, bool inverse = false) {  const size_t n = a.size();
  for (size_t i = 1, j = 0; i < n; ++i) {    size_t bit = n >> 1;    while (j & bit) {      j ^= bit;      bit >>= 1;    }    j |= bit;    if (i < j) std::swap(a[i], a[j]);  }
  std::vector<Complex> w(n / 2);  for (size_t h = 1; h < n; h *= 2) {    const double angle = (inverse ? 1.0 : -1.0) * std::numbers::pi / h;    for (size_t k = 0; k < h; ++k)      w[k] = std::polar(1.0, angle * k);
    for (size_t l = 0; l < n; l += 2 * h) {      for (size_t k = 0; k < h; ++k) {        Complex u = a[l + k], t = w[k] * a[l + h + k];        a[l + k]     = u + t;        a[l + h + k] = u - t;      }    }  }
  if (inverse)    for (auto& x : a) x /= static_cast<double>(n);}
std::vector<i64> multiply(const std::vector<i64>& a,                          const std::vector<i64>& b) {  const size_t m = a.size() + b.size() - 1;  const size_t n = std::bit_ceil(m);  std::vector<Complex> A(n), B(n);  for (size_t i = 0; i < a.size(); ++i) A[i] = a[i];  for (size_t i = 0; i < b.size(); ++i) B[i] = b[i];
  fft(A);  fft(B);  for (size_t k = 0; k < n; ++k) A[k] *= B[k];  fft(A, true);
  std::vector<i64> c(m);  for (size_t i = 0; i < m; ++i) c[i] = std::llround(A[i].real());  return c;}
int main() {  size_t p, q;  if (!(std::cin >> p >> q) || !p || !q) return 0;  std::vector<i64> a(p), b(q);  for (auto& x : a) std::cin >> x;  for (auto& x : b) std::cin >> x;
  auto c = multiply(a, b);  for (size_t i = 0; i < c.size(); ++i)    std::cout << c[i] << (i + 1 == c.size() ? '\n' : ' ');  return 0;}
```

> 编译时使用 C++20．`std::bit_ceil(m)` 返回不小于 `m` 的最小的 222 的幂．

把开头的两个多项式输进去

```
3 21 2 32 1
```

得到

```
2 5 8 3
```

再让 AAA 自己乘自己

```
3 31 2 31 2 3
```

得到

```
1 4 10 12 9
```

这次 999 老老实实地待在了四次项上．

> 系数都是整数，为什么还要用 `std::llround`？因为我们用 `double` 做复数运算，算出来的一次项系数可能只有 4.9999999999999994.9999999999999994.999999999999999，直接转成整数就变成了 444．只有在结果能用 `long long` 表示且实部的绝对误差小于 12\dfrac 1221​ 时，才能保证取整正确．

设 nnn 为补零后的长度，时间复杂度为 O(nlog⁡n)O(n\log n)O(nlogn)，空间复杂度为 O(n)O(n)O(n)．

快速傅里叶变换

<https://fuwari.vercel.app/posts/algo/fft/>

作者

Arishimu

发布于

2026-12-15

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

[音乐理论中的代数](/posts/music/alg-music/)

© 2026 Arishimu. All Rights Reserved. /
[RSS](/rss.xml) /
[Sitemap](/sitemap-index.xml)
Powered by
[Astro](https://astro.build) &
[Fuwari](https://github.com/saicaca/fuwari)
