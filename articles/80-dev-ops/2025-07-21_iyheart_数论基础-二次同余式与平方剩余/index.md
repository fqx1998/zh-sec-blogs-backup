---
title: 数论基础-二次同余式与平方剩余
author: iyheart
blog_name: iyheart的博客
blog_url: https://iyheart.github.io/
source_url: https://iyheart.github.io/2025/07/21/%E6%95%B0%E5%AD%A6blog/%E5%88%9D%E7%AD%89%E6%95%B0%E8%AE%BA/%E6%95%B0%E8%AE%BA%E5%9F%BA%E7%A1%80-%E4%BA%8C%E6%AC%A1%E5%90%8C%E4%BD%99%E5%BC%8F
published_at: '2025-07-21'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 博客
- 笔记
summary: 前言：数论最关键一章
license: 版权归原作者所有
content_hash: sha256:afead1a3862143a66e3d96e4ce6addaca0124a38447b13d9b5b692e39e678a5c
---

> **原文标题**：数论基础-二次同余式与平方剩余
> **作者 / 博客**：iyheart（[iyheart的博客](https://iyheart.github.io/)）
> **原文链接**：<https://iyheart.github.io/2025/07/21/%E6%95%B0%E5%AD%A6blog/%E5%88%9D%E7%AD%89%E6%95%B0%E8%AE%BA/%E6%95%B0%E8%AE%BA%E5%9F%BA%E7%A1%80-%E4%BA%8C%E6%AC%A1%E5%90%8C%E4%BD%99%E5%BC%8F>
> **发布日期**：2025-07-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

- 二次同余式中有非常多重点、难点，并且还有整个数论最重要的东西即**二次互反律**

# 二次同余式

> **定义1**：
>
> 式子ax2+bx+c≡0( mod m),a≢0 (mod m)ax^2+bx+c\equiv0(~mod~m),a\not\equiv0~(mod~m)ax2+bx+c≡0( mod m),a≡0 (mod m)称为**二次同余式**
>
> **注解**：
>
> 设模`m`的标准分解式是m=p1α1...pkαkm=p^{\alpha_1}_1...p^{\alpha_k}_km=p1α1​​...pkαk​​，则由前面的高次同余式的知识点可知ax2+bx+c≡0 ( mod m)ax^{2}+bx+c\equiv0~(~mod~m)ax2+bx+c≡0 ( mod m)有解的充分必要条件是同余式ax2+bx+c≡0( mod piαi)ax^{2}+bx+c\equiv 0(~mod~p^{\alpha_i}_i)ax2+bx+c≡0( mod piαi​​)有解。所以讨论二次同余式解的问题都转换为讨论ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv 0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)的解的问题。
>
> **定义2**：
>
> 设p、ap、ap、a是两个整数p>0p>0p>0，如果pr∣ap^{r}|apr∣a，但是pr+1∤ap^{r+1}\not\mid apr+1∣a，则称prp^{r}pr恰整除a，记pr∣∣ap^{r}\mid\mid apr∣∣a
>
> **定义3**：
>
> 若同余式x2≡a( mod m),(a,m)=1x^{2}\equiv a(~mod~m),(a,m)=1x2≡a( mod m),(a,m)=1有解，则a叫做模m的**平方剩余**，若同余式x2≡a mod( m)x^{2}\equiv a~mod(~m)x2≡a mod( m)无解，则a叫做模m的**平方非剩余**。
>
> 注意：x≡0( mod m)x\equiv 0(~mod~m)x≡0( mod m)是x2≡a( mod m)x^{2}\equiv a(~mod~m)x2≡a( mod m)的解，但不是x2≡a( mod m),(a,m)=1x^{2}\equiv a(~mod~m),(a,m)=1x2≡a( mod m),(a,m)=1的解，所以由同余式的定义，a可以从模m的一个完全剩余系中选取。
>
> **注解**：一般的二次同余式的解的问题，最终讨论的是x2≡a( mod pα),(α,pα)=1x^{2}\equiv a(~mod~p^{\alpha}),(\alpha,p^{\alpha})=1x2≡a( mod pα),(α,pα)=1，而该式子可以进一步转换为x2≡a( mod m),(a,m)=1x^{2}\equiv a(~mod~m),(a,m)=1x2≡a( mod m),(a,m)=1是否有解的问题，从而引出了平方剩余与平方非剩余。

接下来讨论二次同余式解的情况

> **命题1**：
>
> 对于二次同余式ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)
>
> 1. 若pα∣(a,b,c)p^{\alpha}\mid(a,b,c)pα∣(a,b,c)，则任一整数都满足ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)
> 2. 若pr∣∣(a,b,c)p^{r}\mid\mid (a,b,c)pr∣∣(a,b,c)，2<r<α2<r<\alpha2<r<α，则该二次同余式可以化为一个形如ax2+bx+c≡0 (mod pα′)ax^{2}+bx+c\equiv0~(mod~p^{\alpha'})ax2+bx+c≡0 (mod pα′)
>
> **命题2**：
>
> 设p∤(a,b,c)p\not\mid(a,b,c)p∣(a,b,c)则同余式ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)的解的情况为：
>
> 1. 若p∣ap|ap∣a，p∣bp|bp∣b，但p∤cp\not\mid cp∣c，ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)无解
> 2. 若p∣ap\mid ap∣a，p∤bp\not\mid bp∣b，则ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)有解
> 3. 若p∤a,p>2p\not\mid a,p>2p∣a,p>2，则ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)有解的充分必要条件为y2−A≡0 (mod pα)y^{2}-A\equiv0~(mod~p^{\alpha})y2−A≡0 (mod pα)有解，其中y2=(2ax+b),A=b2−4acy^2=(2ax+b),A=b^{2}-4acy2=(2ax+b),A=b2−4ac，即(2ax+b)2≡b2−4ac (mod pα)(2ax+b)^{2}\equiv b^2-4ac~(mod~p^{\alpha})(2ax+b)2≡b2−4ac (mod pα)
> 4. 若2∤a2\not\mid a2∣a，2∤b2\not\mid b2∣b，则ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)有解的充要条件为,2∣c2\mid c2∣c
> 5. 若2∤2\not\mid2∣a，2∣b2\mid b2∣b，则ax2+bx+c≡0( mod pα)ax^{2}+bx+c\equiv0(~mod~p^{\alpha})ax2+bx+c≡0( mod pα)有解的充要条件是y2−A≡0 (mod pα)y^{2}-A\equiv0~(mod~p^{\alpha})y2−A≡0 (mod pα)有解
>
> **命题3**：
>
> 对于y2−A≡0 (mod pα)y^{2}-A\equiv0~(mod~p^{\alpha})y2−A≡0 (mod pα)，其中y2=(2ax+b),A=b2−4acy^2=(2ax+b),A=b^{2}-4acy2=(2ax+b),A=b2−4ac，即(2ax+b)2≡b2−4ac (mod pα)(2ax+b)^{2}\equiv b^2-4ac~(mod~p^{\alpha})(2ax+b)2≡b2−4ac (mod pα)
>
> 若pα∣Ap^{\alpha}\mid Apα∣A，则y2−A≡0 (mod pα)y^{2}-A\equiv0~(mod~p^{\alpha})y2−A≡0 (mod pα)有解
>
> **命题4**：
>
> 对于y2−A≡0 (mod pα)y^{2}-A\equiv0~(mod~p^{\alpha})y2−A≡0 (mod pα)，其中y2=(2ax+b),A=b2−4acy^2=(2ax+b),A=b^{2}-4acy2=(2ax+b),A=b2−4ac，即(2ax+b)2≡b2−4ac (mod pα)(2ax+b)^{2}\equiv b^2-4ac~(mod~p^{\alpha})(2ax+b)2≡b2−4ac (mod pα)
>
> 若pα∣Ap^{\alpha}\mid Apα∣A，则同余式y2−A≡0( mod pα)y^2-A\equiv0(~mod~p^{\alpha})y2−A≡0( mod pα)有解的充分必要条件是t2−A1≡0( pα−β),(A1,pα−β)=1t^{2}-A_1\equiv0(~p^{\alpha-\beta}),(A_1,p^{\alpha-\beta})=1t2−A1​≡0( pα−β),(A1​,pα−β)=1有解。其中
>
> y=prt,A=pβA1y=p^{r}t,A=p^{\beta}A_1y=prt,A=pβA1​

# 奇素数模的平方剩余

- 注意：模2的平方剩余不存在，所以讨论素数模的平方剩余就变成了只讨论**奇素数的平方剩余**。所以约定本章使用`p`表示大于2的素数。
- 模`p`的平方剩余和平方非剩余构成模ppp的即约剩余系：1,2,...,p−11,2,...,p-11,2,...,p−1，共偶数多个即`p-1`个

> **定理1**（欧拉判别条件）：
>
> 若(a,p)=1，则a是模p的平方剩余的充分条件是ap−12≡1( mod p)a^{\frac{p-1}{2}}\equiv1(~mod~p)a2p−1​≡1( mod p)
>
> 而a是模p的平方非剩余的充分必要条件是ap−12≡−1( mod p)a^{\frac{p-1}{2}}\equiv-1(~mod~p)a2p−1​≡−1( mod p)
>
> 且若a是模p的平方剩余，则x2≡a (mod p)x^{2}\equiv a ~(mod~p)x2≡a (mod p)恰有俩解
>
> **定理2**：模p的既约剩余系中的平方剩余与平方非剩余的个数各为p−12\frac{p-1}{2}2p−1​，而且p−12\frac{p-1}{2}2p−1​个平方剩余分别与序列12,22,...,(p−12)21^2,2^{2},...,(\frac{p-1}{2})^{2}12,22,...,(2p−1​)2中之一数同余，且仅与一数同余。

# 勒让德符号

> **定义1**：
>
> 设p是一个奇素数，a是任意一个整数，定义如下分段函数为勒让德符号，并称(ap)(\frac{a}{p})(pa​)，为勒让德符号，读作a对p的勒让德符号
>
> (ap)={1,a是模p的平方剩余−1,a是模p的平方非剩余0,p∣a(\frac{a}{p})=\begin{cases}
> 1,&a是模p的平方剩余\\
> -1,&a是模p的平方非剩余\\
> 0,&p\mid a
> \end{cases}
> (pa​)=⎩⎪⎪⎨⎪⎪⎧​1,−1,0,​a是模p的平方剩余a是模p的平方非剩余p∣a​
>
> 注意：勒让德符号其实是一个函数，定义域是整数集，而值域其实就是0,1,−1{0,1,-1}0,1,−1。并且由勒让德符号的定义可以看出，如果能够很快的计算出它的值，那么也就会立即知道同余式x2≡a (mod p)x^{2}\equiv a~(mod~p)x2≡a (mod p)有解与否

> **勒让德符号的运算**：
>
> 1. (ap)≡ap−12 (mod p)(\frac{a}{p})\equiv a^{\frac{p-1}{2}}~(mod~p)(pa​)≡a2p−1​ (mod p)
> 2. (1p)=1(\frac{1}{p})=1(p1​)=1
> 3. (−1p)=(−1)p−12(\frac{-1}{p})=(-1)^{\frac{p-1}{2}}(p−1​)=(−1)2p−1​
> 4. (a1a2...anp)=(a1p)(a2p)...(anp)(\frac{a_1a_2...a_n}{p})=(\frac{a_1}{p})(\frac{a_2}{p})...(\frac{a_n}{p})(pa1​a2​...an​​)=(pa1​​)(pa2​​)...(pan​​)
> 5. (ab2p)=(ap),p∤b(\frac{ab^2}{p})=(\frac{a}{p}),p\not\mid b(pab2​)=(pa​),p∣b
>
> **定理**：
>
> 1. (2p)=(−1)p2−18(\frac{2}{p})=(-1)^{\frac{p^2-1}{8}}(p2​)=(−1)8p2−1​
> 2. 若(a,p)=1,2∤a(a,p)=1,2\not\mid a(a,p)=1,2∣a，则(ap)=(−1)∑k=1p1[akp](\frac{a}{p})=(-1)^{\sum^{p_1}_{k=1}[\frac{ak}{p}]}(pa​)=(−1)∑k=1p1​​[pak​]，其中p1=p−12p1=\frac{p-1}{2}p1=2p−1​
>
> **推论**：
>
> 1. 当p=8∗m±1p=8*m\pm1p=8∗m±1时，2是p的平方剩余
> 2. 当p=8∗m±3p=8*m\pm3p=8∗m±3时，2是p的平方非剩余
>
> **勒让德与二次剩余**：
>
> 设p是奇素数，a是任意整数，(a,p)=1(a,p)=1(a,p)=1，则二次同余式x2≡a (mod p)x^{2}\equiv a~(mod~p)x2≡a (mod p)有解当且仅当(ap)=1(\frac{a}{p})=1(pa​)=1

# 雅可比符号

- 雅可比符号其实是勒让德符号的一个拓展

> **定义1**：
>
> 设m是一个大于1的奇数，a是任意一个整数，且m=p1p2...pr,pi是素数m=p_1p_2...p_r,p_i是素数m=p1​p2​...pr​,pi​是素数，则定义(am)=(ap1)(ap2)...(apr)(\frac{a}{m})=(\frac{a}{p_1})(\frac{a}{p_2})...(\frac{a}{p_r})(ma​)=(p1​a​)(p2​a​)...(pr​a​)。
>
> 并称(am)(\frac{a}{m})(ma​)为雅可比符号，读作a对m的雅可比符号，这里(api)(\frac{a}{p_i})(pi​a​)是a对pip_ipi​的勒让德符号。
>
> **注意**：
>
> 1. 雅可比符号可以视为勒让德符号的自然推广，所以大多数勒让德符号的运算都适用于雅可比符号
> 2. 勒让德符号与二次同余式有密切关系，但雅可比符号不如此

> **雅可比符号的运算**
>
> 1. 若a≡a1 (mod p)a\equiv a_1~(mod~p)a≡a1​ (mod p)，则(am)=(a1m)(\frac{a}{m})=(\frac{a_1}{m})(ma​)=(ma1​​)
> 2. (1m)=1(\frac{1}{m})=1(m1​)=1
> 3. (−1m)=(−1)m−12(\frac{-1}{m})=(-1)^{\frac{m-1}{2}}(m−1​)=(−1)2m−1​
> 4. (a1a2...anm)=(a1m)(a2m)...(anm)(\frac{a_1a_2...a_n}{m})=(\frac{a_1}{m})(\frac{a_2}{m})...(\frac{a_n}{m})(ma1​a2​...an​​)=(ma1​​)(ma2​​)...(man​​)
> 5. (ab2m)=(am),(b,m)=1(\frac{ab^{2}}{m})=(\frac{a}{m}),(b,m)=1(mab2​)=(ma​),(b,m)=1
> 6. (2m)=(−1m2−18)(\frac{2}{m})=(-1^{\frac{m^2-1}{8}})(m2​)=(−18m2−1​)

# 二次互反律

> **二次互反律勒让德符号**：
>
> 若p,qp,qp,q都是奇素数，(p,q)=1(p,q)=1(p,q)=1，则有(qp)=(−1)p−12∗q−12(pq)(\frac{q}{p})=(-1)^{\frac{p-1}{2}*\frac{q-1}{2}}(\frac{p}{q})(pq​)=(−1)2p−1​∗2q−1​(qp​)
>
> **二次互反律雅可比符号**：
>
> 若m，n都是奇数，则(nm)=(−1)m−12∗n−12(mn)(\frac{n}{m})=(-1)^{\frac{m-1}{2}*\frac{n-1}{2}}(\frac{m}{n})(mn​)=(−1)2m−1​∗2n−1​(nm​)

# 合数模的平方剩余

- 对于合数模的平方剩余讨论的是如下同余式有无解的问题：

x2≡a (mod m),m=2αp1α1p2α2...pkαkx^2\equiv a~(mod~m),m=2^{\alpha}p_1^{\alpha_1}p_2^{\alpha_2}...p_k^{\alpha_k}
x2≡a (mod m),m=2αp1α1​​p2α2​​...pkαk​​

> 注解：设m=2αp1α1p2α2...pkαkm=2^{\alpha}p_1^{\alpha_1}p_2^{\alpha_2}...p_k^{\alpha_k}m=2αp1α1​​p2α2​​...pkαk​​，则上面同余式有解的充分必要条件就是同余式组x2≡a (mod 2α)x^2\equiv a~(mod~2^{\alpha})x2≡a (mod 2α)和x2≡a(mod piαi)x^{2}\equiv a(mod~p_i^{\alpha_i})x2≡a(mod piαi​​)有解，并且其解数为同余式组中各个同余式解的个数的乘积T=T0T1T2...TkT=T_0T_1T_2...T_kT=T0​T1​T2​...Tk​

> **定理1**：
>
> x2≡a (mod pα),α>0,(a,p)=1x^{2}\equiv a~(mod~p^{\alpha}),\alpha>0,(a,p)=1x2≡a (mod pα),α>0,(a,p)=1有解的充分必要条件是(ap)=1(\frac{a}{p})=1(pa​)=1，并且在有解的情况下x2≡a (mod pα)x^{2}\equiv a~(mod~p^{\alpha})x2≡a (mod pα)的解数为2
>
> **定理2**：
>
> 设α>1\alpha>1α>1，则x2≡a (mod 2α),(a,2)=1x^2\equiv a~(mod~2^{\alpha}),(a,2)=1x2≡a (mod 2α),(a,2)=1有解的必要条件是
>
> 1. 当α=2\alpha=2α=2时，a≡1 (mod 4)a\equiv1~(mod~4)a≡1 (mod 4)
> 2. 当α≥3\alpha≥3α≥3时，a≡1 (mod 8)a\equiv1~(mod~8)a≡1 (mod 8)
>
> 若上述条件成立，则x2≡a (mod 2α),(a,2)=1x^{2}\equiv a~(mod~2^{\alpha}),(a,2)=1x2≡a (mod 2α),(a,2)=1有解且当α=2\alpha=2α=2时，有两解，当α≥3\alpha≥3α≥3时有四解。
>
> **定理3**：
>
> 同余式x2≡a (mod m),m=2αp1α1p2α2...pkαk,(a,m)=1x^2 \equiv a~(mod~m),m=2^{\alpha}p_1^{\alpha_1}p_2^{\alpha_2}...p_k^{\alpha_k},(a,m)=1x2≡a (mod m),m=2αp1α1​​p2α2​​...pkαk​​,(a,m)=1有解的必要条件是：当α=2\alpha=2α=2时，a≡1 (mod 4)a\equiv1~(mod~4)a≡1 (mod 4)；当α≥3\alpha≥3α≥3时，a≡1 (mod 8)a\equiv1~(mod~8)a≡1 (mod 8)，并且(api)=1(\frac{a}{p_i})=1(pi​a​)=1，若上述条件成立，则有解，并且有以下情况：
>
> 1. 当α=0、1\alpha=0、1α=0、1时，解数是2k2^{k}2k
> 2. 当α=2\alpha=2α=2时，解数是2k+12^{k+1}2k+1
> 3. 当α≥3\alpha≥3α≥3时，解数是2k+22^{k+2}2k+2
