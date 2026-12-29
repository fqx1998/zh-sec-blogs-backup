---
title: LFSR Note 1 基础知识
author: Swizzer
blog_name: Swizzer's Sound
blog_url: https://blog.swizzer.cc/
source_url: https://blog.swizzer.cc/blog/lfsr-note1-%E5%9F%BA%E7%A1%80%E7%9F%A5%E8%AF%86
published_at: '2025-04-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Apr 10, 2025 13 min read crypto / 流密码 自迭代结构一直很吸引我。线性系统的递推性质天然给了我们计算上的便利；而非线性系统也有不动点或混沌之类的美妙现象，更不必说动力系统与数论等等领域还有着千丝万缕的联系，一直是过去几十年的一大热门数学领域…
  你说得对，但是为什么LFSR的相关资料总是...
license: 版权归原作者所有
content_hash: sha256:ac17a8aef23eb9a54da31dbca9d1cdb4db39eabf8bf34859aa9324106059f7a9
---

> **原文标题**：LFSR Note 1 基础知识
> **作者 / 博客**：Swizzer（[Swizzer's Sound](https://blog.swizzer.cc/)）
> **原文链接**：<https://blog.swizzer.cc/blog/lfsr-note1-%E5%9F%BA%E7%A1%80%E7%9F%A5%E8%AF%86>
> **发布日期**：2025-04-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Apr 10, 2025

13 min read

[crypto](/tags/crypto)  /

[流密码](/tags/流密码)

> ""

自迭代结构一直很吸引我。线性系统的递推性质天然给了我们计算上的便利；而非线性系统也有不动点或混沌之类的美妙现象，更不必说动力系统与数论等等领域还有着千丝万缕的联系，一直是过去几十年的一大热门数学领域…

~~你说得对，但是为什么LFSR的相关资料总是自相矛盾~~

## LFSR

Linear feedback shift register，流密码里最经典的结构之一。为了讨论方便，我们默认下文中的LFSR都是定义在GF(2)GF(2)GF(2)上的，并且使用XOR作为线性函数。

![示意图大概长这样，可以看作一个队列](./images/01.webp)

其实可以把一个LFSR看成一个初始的state向量和一个状态转移矩阵A，每次状态转移取向量中的最后一个分量(或者第一个分量，总之是”边界上的”分量就对了)作为1bit的输出，然后A∗state⃗A*\vec{state}A∗state更新内部状态。(XOR是GF(2)GF(2)GF(2)上的加法，这确实很线性)

比如，我们定义一个LFSR反馈函数如下：

ai+n=∑j=1ncjai+n−ja_{i+n}=\sum_{j=1}^n c_j a_{i+n-j}ai+n​=j=1∑n​cj​ai+n−j​

写成矩阵形式

[ai+1,ai+2,ai+3,…,ai+n]=[ai,ai+1,ai+2,…,ai+n−1][00⋯0cn10⋯0cn−101⋯0cn−2⋮⋮⋱⋮00⋯1c1]=[a1,a2,a3,…,an][00⋯0cn10⋯0cn−101⋯0cn−2⋮⋮⋱⋮00⋯1c1]i\begin{aligned}
& {\left[a_{i+1}, a_{i+2}, a_{i+3}, \ldots, a_{i+n}\right] } \\
= & {\left[a_i, a_{i+1}, a_{i+2}, \ldots, a_{i+n-1}\right]\left[\begin{array}{ccccc}
0 & 0 & \cdots & 0 & c_n \\
1 & 0 & \cdots & 0 & c_{n-1} \\
0 & 1 & \cdots & 0 & c_{n-2} \\
\vdots & \vdots & \ddots & \vdots & \\
0 & 0 & \cdots & 1 & c_1
\end{array}\right] } \\
= & {\left[a_1, a_2, a_3, \ldots, a_{n}\right]\left[\begin{array}{cccccc}
0 & 0 & \cdots & 0 & c_n \\
1 & 0 & \cdots & 0 & c_{n-1} \\
0 & 1 & \cdots & 0 & c_{n-2} \\
\vdots & \vdots & \ddots & \vdots & \\
0 & 0 & \cdots & 1 & c_1
\end{array}\right]^{i} }
\end{aligned}==​[ai+1​,ai+2​,ai+3​,…,ai+n​][ai​,ai+1​,ai+2​,…,ai+n−1​]​010⋮0​001⋮0​⋯⋯⋯⋱⋯​000⋮1​cn​cn−1​cn−2​c1​​​[a1​,a2​,a3​,…,an​]​010⋮0​001⋮0​⋯⋯⋯⋱⋯​000⋮1​cn​cn−1​cn−2​c1​​​i​

### LFSR的联结多项式

有了矩阵就可以用一些代数方法去研究反馈函数的性质，比如我们很轻易地就可以求得这个矩阵的特征多项式为f(x)=xn−∑i=1ncixn−if(x)=x^n-\sum_{i=1}^n c_i x^{n-i}f(x)=xn−∑i=1n​ci​xn−i

这个矩阵的特征多项式称为这个LFSR的联结多项式 **(connection polynomial)**。反过来说，这个矩阵称为多项式的 **Frobenius companion matrix**，下文简称为companion matrix。

容易知道一个companion matrix AAA的特征多项式就是其极小多项式。

### 周期

有限状态机想做到无限次的状态转移肯定是需要环路的存在的，所以很容易明白一个有限长度的LFSR也是有周期性的。如果一个LFSR的”长度”(状态向量的维数)为n，那么LFSR最大周期不超过2n−12^n-12n−1。

当然，至少我们得要求LFSR不能进入全0的trivial状态。很容易知道，状态转移矩阵A必须要是满秩的才能保证这一点(可逆方阵乘上非零向量能变到0才有鬼了)——而这只需要把将要出队列的元素加入抽头就能保证。(可以自行计算A的行列式验证一下)

但是具体什么时候LFSR才能取得最大周期呢？一个最简单的想法是让A乘方运算后等于单位阵。我们知道GF(n,GF(2))GF(n,GF(2))GF(n,GF(2))的order为N=(2n−1)(2n−2)(2n−22)⋯(2n−2n−1)N=\left(2^n-1\right)\left(2^n-2\right)\left(2^n-2^2\right) \cdots\left(2^n-2^{n-1}\right)N=(2n−1)(2n−2)(2n−22)⋯(2n−2n−1)，所以AN=IA^N=IAN=I。但是N>2n−1N>2^n-1N>2n−1，直觉上来说这并不是很精细的估计。我们希望的是对于一个周期为k′k'k′的LFSR，其状态转移矩阵真的满足Ak′=IA^{k'}=IAk′=I，而这并不是周期性能直接说明的。((Ak′−I)x⃗=O⇏Ak′=I(A^{k'}-I)\vec{x}=O\nRightarrow A^{k'}=I(Ak′−I)x=O⇏Ak′=I)

#### 我们的希望是真的

> 引理 设 P(x)=a0+a1x+⋯+xnP(x)=a_0+a_1 x+\cdots+x^nP(x)=a0​+a1​x+⋯+xn 是系数在 Fp\mathbb{F}_pFp​（ppp 为素数）中的多项式，且 a0≠0a_0 \neq 0a0​=0。则存在某个 k<pnk<p^nk<pn，使得 P(x)P(x)P(x) 是 xk−1x^k-1xk−1 的因子。

**证明** 环 R=Fp[x]/(P(x))R=\mathbb{F}_p[x]/(P(x))R=Fp​[x]/(P(x)) 由系数在 Fp\mathbb{F}_pFp​ 中的多项式的同余类组成，其中两个多项式属于同一个同余类当且仅当它们相差 P(x)P(x)P(x) 的某个倍式。通过带余除法可知，每个多项式都唯一等价于某个次数小于 nnn 的多项式，因此 RRR 中恰好有 pn−1p^n-1pn−1 个非零等价类。由于集合 {xi:0≤i<pn}\left\{x^i: 0 \leq i<p^n\right\}{xi:0≤i<pn} 中有 pnp^npn 个单项式，故必存在 0≤i<j<pn0 \leq i<j<p^n0≤i<j<pn 使得 xi≡xj mod P(x)x^i \equiv x^j \bmod P(x)xi≡xjmodP(x)。于是 P(x)P(x)P(x) 整除 xj−xi=xi(xj−i−1)x^j-x^i=x^i\left(x^{j-i}-1\right)xj−xi=xi(xj−i−1)。由于 P(0)≠0P(0) \neq 0P(0)=0，可知 P(x)P(x)P(x) 必然整除 xj−i−1x^{j-i}-1xj−i−1。

由线性代数里的Caylay-Hamilton定理可以知道，对LFSR的状态转移矩阵A和联结多项式C(x)C(x)C(x)，有

C(A)=An−c1An−1−c2An−2−⋯−cnI=OC(A)=A^n-c_1 A^{n-1}-c_2A^{n-2}-\cdots-c_n I=OC(A)=An−c1​An−1−c2​An−2−⋯−cn​I=O

自然，所有含有C(x)C(x)C(x)为因式的多项式P(x)P(x)P(x)也满足P(A)=OP(A)=OP(A)=O，由引理可知∃k,k<2n→C(x)∣xk−1⇒Ak−I=O\exists k,k<2^n \rightarrow C(x)|x^k-1\Rightarrow A^k-I=O∃k,k<2n→C(x)∣xk−1⇒Ak−I=O，即Ak=IA^k=IAk=I

这说明了当A满秩时，LFSR的周期k′k'k′必然是kkk的因子。

#### 更进一步

考虑一个有n个状态的LFSR，记其所有非零状态组成的集合为HHH，其中的任一元素a∈Ha\in Ha∈H视作GF(2)GF(2)GF(2)上的向量a⃗:(a1,a2,⋯ ,an)\vec{a}:(a_1,a_2,\cdots,a_n)a:(a1​,a2​,⋯,an​)。那么映射
ϕ:H→GF(2n),(a1,a2,⋯ ,an)↦a1xn−1+a2xn−2+⋯+an\phi:H\rightarrow GF(2^n), (a_1,a_2,\cdots,a_n)\mapsto a_1x^{n-1}+a_2x^{n-2}+\cdots+a_nϕ:H→GF(2n),(a1​,a2​,⋯,an​)↦a1​xn−1+a2​xn−2+⋯+an​将每个状态唯一映射到一个多项式。不严谨地说，HHH和GF(2n)GF(2^n)GF(2n)是同构的。

回忆我们上面提及的LFSR的联结多项式C(x)C(x)C(x)。如果C(x)C(x)C(x)是不可约多项式，那么GF(2)/C(x)GF(2)/C(x)GF(2)/C(x)生成的恰是有限域GF(2n)GF(2^n)GF(2n)。同时，因为C(x)C(x)C(x)的companion matrix AAA满足C(A)=OC(A)=OC(A)=O，所以我们把AAA看作C(x)C(x)C(x)的根后通过添根操作得到的扩域FFF也是同构于GF(2n)GF(2^n)GF(2n)的。也就是说，我们完全可以把LFSR的状态也看作矩阵，那么LFSR的状态和状态转移矩阵AAA都是FFF上的元素而已。而F\0F\backslash{0}F\0是乘法循环群，所以如果AAA是这个群的生成元，那么LFSR就能达到最大周期。

> 其实这一部分完全包含了上一个部分的结论，只不过需要更多代数学知识ww

> 这里的添根操作，一个不严谨的理解是把以多项式商环构造的GF(2n)GF(2^n)GF(2n)中原本的未定元X直接换作A。这其实类似于通过添加代数元进行代数扩张的操作。

#### 什么时候A是生成元？

A是生成元意味着A是2n−12^n-12n−1次本原单位根。容易知道A的极小多项式的所有根为A,A2,A22,⋯ ,A2n−1A,A^{2}, A^{2^2},\cdots, A^{2^{n-1}}A,A2,A22,⋯,A2n−1(直接代入极小多项式然后用Frobenius自同构就能看出来)，并且可以证明它们都是2n−12^n-12n−1次本原单位根且两两不同。也就是说，A的极小多项式是分圆多项式ϕ2n−1(x)\phi_{2^n-1}(x)ϕ2n−1​(x)的不可约因式。上面我们提到A的极小多项式就是其特征多项式，也即LFSR的联结多项式。所以如果A是生成元，就意味着联结多项式是分圆多项式ϕ2n−1(x)\phi_{2^n-1}(x)ϕ2n−1​(x)的不可约因式。

接下来我们引入一些定义并证明一个定理，来为最终的结论着手准备：

`定义` 设 f(x)f(x)f(x) 是 FpF_pFp​ 上的多项式，称满足 f(x)∣xl−1f(x) \mid x^l-1f(x)∣xl−1 的最小正整数 lll（若存在）为 f(x)f(x)f(x) 的周期。

容易知道 f(x)f(x)f(x) 的周期存在当且仅当 f(0)≠0f(0) \neq 0f(0)=0 ．若 lll 为 nnn 次不可约多项式的周期，则有 l∣pn−1l \mid p^n-1l∣pn−1 ．

`定义` 设 f(x)f(x)f(x) 是 FpF_pFp​ 上的 nnn 次不可约多项式，若它的周期是 pn−1p^n-1pn−1 ，称之为本原多项式。

> **定理** 设 f(x)f(x)f(x) 是 FpF_pFp​ 上的不可约多项式，f(0)≠0f(0) \neq 0f(0)=0 ，设 α\alphaα 为 f(x)f(x)f(x) 在 FpnF_{p^n}Fpn​ 中的根，则 f(x)f(x)f(x) 的周期lll等于 α\alphaα 的阶 ddd

**证明** f(x)∣xl−1⇒αl−1=0⇒d∣l,αd−1=0⇒f(x)∣xd−1⇒l∣df(x)\left|x^l-1 \Rightarrow \alpha^l-1=0 \Rightarrow d\right| l, \alpha^d-1=0 \Rightarrow f(x)\left|x^d-1 \Rightarrow l\right| df(x)​xl−1⇒αl−1=0⇒d​l,αd−1=0⇒f(x)​xd−1⇒l​d ，故 d=ld=ld=l。

所以，如果联结多项式是本原多项式时，A的阶就等于2n−12^n-12n−1，并且此时联结多项式是分圆多项式ϕ2n−1(x)\phi_{2^n-1}(x)ϕ2n−1​(x)的不可约因式。此时，A为乘法循环群的生成元，LFSR达到最大周期。这就为我们设计LFSR提供了严格的数学依据。

**至此，我们得到了LFSR达到最大周期的充要条件，即LFSR的联结多项式必须是本原多项式。**

## After story

如果A不是生成元呢？至少，A会生成阶数更小的子群，那么得到的LFSR的所有可能状态组成的群无非是类似陪集分解的对象，其阶数也小于2n−12^n-12n−1。

我所查阅到的中文资料几乎全都没有证明为什么当联结多项式是本原多项式时LFSR达到最大周期，有些资料甚至还错记了联结多项式的指数顺序——联结多项式里，越是即将出队列的抽头对应的指数越小。而有些资料里认为此时抽头对应的指数应该越大，并且认为这样得到的联结多项式(它们称之为LFSR的特征多项式或反馈多项式)是本原多项式时LFSR才达到最大周期——这种定义下，得到的结论是对的吗？我没有继续研究，但是至少，这样得到的多项式，在次数上首先就有可能不对，从而以商环构造有限域的操作就未必能成立。后续的结论，可信度几何呢？

文中将LFSR处理到有限域上的部分，本来是想构造性地处理的。但是不论是把矩阵A处理为多项式还是把多项式处理到矩阵，我都没有想到特别好的构造方法。尤其是把矩阵A处理为多项式，虽然RLWE中用矩阵计算商环上的多项式乘法已是常识，并且直觉上A作用于向量应该就等价于单项式x作用于多项式，但是具体推算时，系数的对应总是差了一次转置，不能很爽快地得到想要的形式。所以最终还是用存在式的手段，利用一个必定存在但我尚未构造出的同构，演示了利用矩阵研究LFSR的可能性。如果读者有更构造性的手法，还请不吝赐教。

> 当然直接映到companion matrix然后证明一下这一堆matrix同构于有限域似乎也不是不行

本来是想在写针对LFSR的代数免疫攻击之前补充点LFSR的基础知识的，为了一份严格证明不知不觉就写成了单独的一篇blog。那么代数免疫就留待下一篇blog吧，顺便补一补Fast Correlation Attack的知识。
