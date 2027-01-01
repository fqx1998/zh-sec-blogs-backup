---
title: 抽象代数学习笔记
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2025/02/abstract-algebra
published_at: '2025-02-03'
archived_at: '2027-01-01'
category: 12-cryptography
tags:
- 抽象代数
summary: 群论(Group Theory) 群的定义 设 GGG 为非空集合，其上有二元运算⋅:G×G→G\cdot :G \times G \to G⋅:G×G→G，如果它们满足以下性质，则称 (G,⋅)(G,\cdot )(G,⋅)是一个群(group)，简称群
  GGG： 结合律：∀a,b,c∈G,a⋅(b⋅c)=(a⋅b)...
license: 版权归原作者所有
content_hash: sha256:156fa00a5a7aec09bf0fb7359bc76eea17414807a0b17e83f56e3e2c8f50adec
---

> **原文标题**：抽象代数学习笔记
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2025/02/abstract-algebra>
> **发布日期**：2025-02-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 群论(Group Theory)

## 群的定义

设 GGG 为非空集合，其上有二元运算⋅:G×G→G\cdot :G \times G \to G⋅:G×G→G，如果它们满足以下性质，则称 (G,⋅)(G,\cdot )(G,⋅)是一个**群(group)**，简称群 GGG：

1. 结合律：∀a,b,c∈G,a⋅(b⋅c)=(a⋅b)⋅c\forall a,b,c \in G,a \cdot (b \cdot c) = (a \cdot b) \cdot c∀a,b,c∈G,a⋅(b⋅c)=(a⋅b)⋅c.
2. 有单位元：∃e∈G,∀a∈G,a⋅e=e⋅a=a\exists e \in G,\forall a \in G,a \cdot e = e \cdot a = a∃e∈G,∀a∈G,a⋅e=e⋅a=a.这里eee被称为群GGG的**单位元**，也可称作**幺元**.
3. 有逆元：∀a∈G,∃b∈G,a⋅b=b⋅a=e\forall a \in G,\exists b \in G,a \cdot b=b \cdot a=e∀a∈G,∃b∈G,a⋅b=b⋅a=e.这里bbb被称为aaa的**逆元**，也可以记作a−1a^{-1}a−1.

额外地：
任何一个群还应满足封闭性条件：∀a,b∈G,a⋅b∈G\forall a,b \in G,a \cdot b \in G∀a,b∈G,a⋅b∈G.上面定义的二元运算⋅\cdot⋅已经隐含了封闭性条件.
4. 若群GGG满足交换律：∀a,b∈G,a⋅b=b⋅a\forall a,b \in G,a\cdot b=b\cdot a∀a,b∈G,a⋅b=b⋅a，则称群GGG为**交换群**或**Abel 群**.
若群GGG仅满足 1，则称 (G,⋅)(G,\cdot )(G,⋅) 为**半群**.
若群GGG仅满足 1,2，则称 (G,⋅)(G,\cdot )(G,⋅) 为**幺半群**.
若群GGG仅满足 1,2,4，则称 (G,⋅)(G,\cdot )(G,⋅) 为**交换幺半群**或**Abel 幺半群**.

## 群的基本性质

对于群(G,⋅)(G,\cdot)(G,⋅)，以下性质总是成立：

1. 对于任何有限长的列 {gi}i=1k⊆G\{g_i\}^{k}_{i=1} \subseteq G{gi​}i=1k​⊆G，积 ∏i=1kgi=g1⋅g2⋅⋯⋅gk\prod_{i=1}^{k}g_i = g_1 \cdot g_2 \cdot \cdots \cdot g_k∏i=1k​gi​=g1​⋅g2​⋅⋯⋅gk​ 的运算结果与加括号的方式无关.
2. ∃!e∈G\exists!e\in G∃!e∈G.
3. ∀a∈G,∃!a−1\forall a \in G,\exists!a^{-1}∀a∈G,∃!a−1.
4. 消去律：∀a,b,c∈G,\forall a,b,c\in G,∀a,b,c∈G,若a⋅c=b⋅ca \cdot c=b \cdot ca⋅c=b⋅c或c⋅a=c⋅bc \cdot a=c \cdot bc⋅a=c⋅b，则a=ba=ba=b.一个可消去的元素是可逆的.

## 群的例子

- 整数集Z\mathbb{Z}Z在加法+++运算下构成 Abel 群(Z,+)(\mathbb{Z},+)(Z,+)，单位元为000，对于Z\mathbb{Z}Z中的任意元素，其逆元为它的相反数.
- 对于任意正三角形的可重合旋转操作，可以构成空间对称群.对于任意几何图形，能够使其与自身重合的变换全体也在映射的复合下构成群.

想要验证以上群的例子，只要根据群的定义进行验证即可.
再给出两个数集中的反例：

- 整数在乘法下并不构成群，因为其中不属于{−1,0,1}\{-1,0,1\}{−1,0,1}的元素在整数范围内没有乘法逆元.
- 正整数在加法下不构成群，因为正整数没有加法单位元.

## 子群

### 子群的定义

对于群 (G,⋅)(G,\cdot)(G,⋅) 和它的一个子集 H⊆GH\subseteq GH⊆G，如果 (H,⋅)(H,\cdot)(H,⋅) 也是一个群，则称子集 HHH 是 GGG 的一个**子群**.可记为H≤GH\le GH≤G.

### 子群的验证

要判断给定子集 H⊆GH\subseteq GH⊆G 是不是 GGG的子群，并不需要逐一验证群的定义：结合律一定成立，只要保证它对二元运算封闭、有单位元且对取逆封闭即可.即满足以下条件：

∀g,h∈H,g−1⋅h∈H\forall g,h\in H,g^{-1}\cdot h\in H
∀g,h∈H,g−1⋅h∈H

### 由子集生成的子群

一般地，对于群 (G,⋅)(G,\cdot)(G,⋅)，给定子集 S∈GS\in GS∈G ，从 SSS 中的元素出发，重复进行乘法和取逆运算有限次得到的所有结果组成的集合成为 群(G,⋅)(G,\cdot)(G,⋅) 的一个子群，称为由子集 SSS 生成的子群.

对于群 (G,⋅)(G,\cdot)(G,⋅) 和 GGG 的非空子集 S⊆GS\subseteq GS⊆G，若 HHH 是包含 SSS 的 GGG 的子群中按包含关系最小的，则子群 HHH 为由子集 SSS 生成的子群，并记作 ⟨S⟩\langle S\rangle⟨S⟩.

特别地，若 card(S)=1card(S)=1card(S)=1，则 ⟨S⟩\langle S\rangle⟨S⟩ 也记作 ⟨x⟩\langle x\rangle⟨x⟩，称为 xxx 的幂的循环子群.

## 循环群

对于群 GGG ，若 ∃x∈G,G=⟨x⟩\exists x\in G,G=\langle x\rangle∃x∈G,G=⟨x⟩，则称群GGG是一个**循环群**.如果群 (G,⋅)(G,\cdot)(G,⋅) 的子集 S⊆GS\subseteq GS⊆G 满足 ⟨S⟩=G\langle S\rangle=G⟨S⟩=G，则称 SSS 是 GGG 的 **生成子集**.生成子集 SSS 中的元素称为**生成元**.

所有的循环群都是 Abel 群.但即使群的所有非平凡子群都是循环群，群本身也可能不是 Abel 群.

## 对称群

### 置换

若S={1,2,...,n}S=\{1,2,...,n\}S={1,2,...,n}，则从SSS到自身的双射σ:S→S\sigma:S\to Sσ:S→S被称为SSS的一个置换.该映射是可逆的.

若card(S)=ncard(S)=ncard(S)=n，那么，SSS上的全体置换的数量就是 n!n!n!.

特别地，0!=10!=10!=1，即空集合上有且仅有一个置换，即空置换.置换讨论的是元素间的对应关系，而并不关心元素具体是什么.当讨论大小为nnn的集合时，通常假定讨论的集合就是{1,2,...,n}\{1,2,...,n\}{1,2,...,n}.

### 对称群的定义

集合 SSS 上的全体置换在映射的复合运算下构成群，称为 SSS 的**对称群**，记作 Sym(S)\mathrm{Sym}(S)Sym(S).

当 S={1,2,...,n}S=\{1,2,...,n\}S={1,2,...,n} 时，对称群 Sym(S)\mathrm{Sym}(S)Sym(S) 也记作 SnS_nSn​，称为 nnn 次对称群.

对称群 SnS_nSn​ 的阶为 n!n!n!.

### 置换的表示

置换通常有两种表示方法：

1. **双行表示法**：将置换 σ\sigmaσ 表示为 (12⋯nσ(1)σ(2)⋯σ(n))\begin{pmatrix} 1 & 2 & \cdots & n \\ \sigma(1) & \sigma(2) & \cdots & \sigma(n) \end{pmatrix}(1σ(1)​2σ(2)​⋯⋯​nσ(n)​)
2. **轮换表示法**：将置换表示为若干个不相交轮换的乘积.例如，(1 3 2)(1\ 3\ 2)(1 3 2) 表示 1↦3↦2↦11 \mapsto 3 \mapsto 2 \mapsto 11↦3↦2↦1 的轮换.

### 轮换和对换

一个长度为 kkk 的**轮换**是指将 kkk 个元素按环状排列的置换.长度为 222 的轮换称为**对换**.

任何置换都可以表示为若干个不相交轮换的乘积，也可以表示为对换的乘积.

## 阶

### 群的阶

群 GGG 中元素的个数称为群 GGG 的**阶**，记作 ∣G∣|G|∣G∣ 或 ord(G)\mathrm{ord}(G)ord(G).

若群 GGG 中元素个数有限，则称 GGG 为**有限群**；否则称为**无限群**.

### 元素的阶

对于群 GGG 中的元素 ggg，使得 gk=eg^k = egk=e（其中 eee 是单位元）成立的最小正整数 kkk 称为元素 ggg 的**阶**，记作 ord(g)\mathrm{ord}(g)ord(g).

若不存在这样的正整数 kkk，则称元素 ggg 的阶为无穷.

### 拉格朗日定理

**拉格朗日定理**：设 GGG 是有限群，HHH 是 GGG 的子群，则 ∣H∣|H|∣H∣ 整除 ∣G∣|G|∣G∣.

**推论**：有限群中任意元素的阶整除群的阶.

## 群上离散对数

在循环群 G=⟨g⟩G = \langle g \rangleG=⟨g⟩ 中，对于任意元素 h∈Gh \in Gh∈G，存在整数 xxx 使得 gx=hg^x = hgx=h.

这个整数 xxx 称为以 ggg 为底的 hhh 的**离散对数**，记作 x=log⁡ghx = \log_g hx=logg​h.

### 离散对数的性质

1. log⁡g(h1h2)=log⁡gh1+log⁡gh2\log_g(h_1 h_2) = \log_g h_1 + \log_g h_2logg​(h1​h2​)=logg​h1​+logg​h2​
2. log⁡g(hk)=klog⁡gh\log_g(h^k) = k \log_g hlogg​(hk)=klogg​h
3. 在有限循环群中，离散对数在模群的阶意义下是唯一的

### 离散对数问题

**离散对数问题(DLP)**：给定循环群 GGG、生成元 ggg 和元素 h∈Gh \in Gh∈G，求解整数 xxx 使得 gx=hg^x = hgx=h.

这个问题在某些群中被认为是困难的，是现代密码学的基础之一.

# 环论(Ring Theory)

## 环的定义

设 RRR 为非空集合，其上有两个二元运算：加法 +:R×R→R+: R \times R \to R+:R×R→R 和乘法 ⋅:R×R→R\cdot: R \times R \to R⋅:R×R→R，如果它们满足以下性质，则称 (R,+,⋅)(R,+,\cdot)(R,+,⋅) 是一个**环(ring)**：

1. (R,+)(R,+)(R,+) 是 Abel 群
2. 乘法满足结合律：∀a,b,c∈R,a⋅(b⋅c)=(a⋅b)⋅c\forall a,b,c \in R, a \cdot (b \cdot c) = (a \cdot b) \cdot c∀a,b,c∈R,a⋅(b⋅c)=(a⋅b)⋅c
3. 分配律：∀a,b,c∈R\forall a,b,c \in R∀a,b,c∈R，有
   - 左分配律：a⋅(b+c)=a⋅b+a⋅ca \cdot (b + c) = a \cdot b + a \cdot ca⋅(b+c)=a⋅b+a⋅c
   - 右分配律：(a+b)⋅c=a⋅c+b⋅c(a + b) \cdot c = a \cdot c + b \cdot c(a+b)⋅c=a⋅c+b⋅c

如果环 RRR 的乘法运算还满足交换律，则称 RRR 为**交换环**.

如果环 RRR 有乘法单位元 111（即 ∀a∈R,1⋅a=a⋅1=a\forall a \in R, 1 \cdot a = a \cdot 1 = a∀a∈R,1⋅a=a⋅1=a），则称 RRR 为**有单位元的环**或**幺环**.

## 环的例子

- 整数集 Z\mathbb{Z}Z 在通常的加法和乘法下构成交换幺环
- 有理数集 Q\mathbb{Q}Q、实数集 R\mathbb{R}R、复数集 C\mathbb{C}C 都是交换幺环
- 模 nnn 整数环 Z/nZ\mathbb{Z}/n\mathbb{Z}Z/nZ 是有限交换幺环
- 对于环 RRR，n×nn \times nn×n 矩阵环 Mn(R)M_n(R)Mn​(R) 是有单位元但不交换的环（当 n>1n > 1n>1 时）
- 多项式环 R[x]R[x]R[x]：若 RRR 是环，则以 RRR 为系数的多项式在通常的加法和乘法下构成环

## 理想

### 理想的定义

设 RRR 是环，III 是 RRR 的非空子集.如果 III 满足：

1. ∀a,b∈I,a−b∈I\forall a,b \in I, a - b \in I∀a,b∈I,a−b∈I（对减法封闭）
2. ∀r∈R,a∈I,ra∈I\forall r \in R, a \in I, ra \in I∀r∈R,a∈I,ra∈I 且 ar∈Iar \in Iar∈I（吸收性质）

则称 III 是 RRR 的一个**理想**.

### 理想的类型

- **主理想**：由单个元素 aaa 生成的理想，记作 (a)={ra:r∈R}(a) = \{ra : r \in R\}(a)={ra:r∈R}
- **极大理想**：不等于 RRR 的理想中按包含关系最大的理想
- **素理想**：理想 PPP 满足：若 ab∈Pab \in Pab∈P，则 a∈Pa \in Pa∈P 或 b∈Pb \in Pb∈P

### 商环

设 III 是环 RRR 的理想，则商集 R/I={r+I:r∈R}R/I = \{r + I : r \in R\}R/I={r+I:r∈R} 在运算
(r+I)+(s+I)=(r+s)+I(r + I) + (s + I) = (r + s) + I(r+I)+(s+I)=(r+s)+I 和 (r+I)(s+I)=rs+I(r + I)(s + I) = rs + I(r+I)(s+I)=rs+I
下构成环，称为**商环**.

## 零因子和整环

### 零因子

在环 RRR 中，非零元素 aaa 称为**左零因子**，如果存在非零元素 bbb 使得 ab=0ab = 0ab=0.

类似地，非零元素 aaa 称为**右零因子**，如果存在非零元素 bbb 使得 ba=0ba = 0ba=0.

如果 aaa 既是左零因子又是右零因子，则称 aaa 为**零因子**.

### 整环

没有零因子的交换幺环称为**整环**或**整数环**.

整环的等价定义：交换幺环 RRR 是整环当且仅当对于 a,b∈Ra,b \in Ra,b∈R，若 ab=0ab = 0ab=0，则 a=0a = 0a=0 或 b=0b = 0b=0.

### 整环的性质

1. 整环满足消去律：若 ac=bcac = bcac=bc 且 c≠0c \neq 0c=0，则 a=ba = ba=b
2. 有限整环是域
3. 整环可以嵌入到它的分式域中

## 多项式环

### 多项式环的定义

设 RRR 是环，xxx 是一个符号（不定元），则**多项式环** R[x]R[x]R[x] 是所有形如

f(x)=a0+a1x+a2x2+⋯+anxnf(x) = a_0 + a_1 x + a_2 x^2 + \cdots + a_n x^n
f(x)=a0​+a1​x+a2​x2+⋯+an​xn

的表达式的集合，其中 ai∈Ra_i \in Rai​∈R，在通常的多项式加法和乘法下构成环.

### 多项式的次数

非零多项式 f(x)=anxn+⋯+a1x+a0f(x) = a_n x^n + \cdots + a_1 x + a_0f(x)=an​xn+⋯+a1​x+a0​（其中 an≠0a_n \neq 0an​=0）的**次数** deg⁡f=n\deg f = ndegf=n.

零多项式的次数定义为 −∞-\infty−∞ 或不定义.

### 多项式环的性质

1. 若 RRR 是整环，则 R[x]R[x]R[x] 也是整环
2. 若 RRR 是唯一分解整环，则 R[x]R[x]R[x] 也是唯一分解整环
3. 若 FFF 是域，则 F[x]F[x]F[x] 是主理想整环

### 多项式的根

设 f(x)∈R[x]f(x) \in R[x]f(x)∈R[x]，a∈Ra \in Ra∈R.如果 f(a)=0f(a) = 0f(a)=0，则称 aaa 是多项式 f(x)f(x)f(x) 在 RRR 中的一个**根**.

**因式分解定理**：(x−a)(x - a)(x−a) 整除 f(x)f(x)f(x) 当且仅当 aaa 是 f(x)f(x)f(x) 的根.

## 中国剩余定理

### 经典形式

设 m1,m2,…,mkm_1, m_2, \ldots, m_km1​,m2​,…,mk​ 是两两互质的正整数，a1,a2,…,aka_1, a_2, \ldots, a_ka1​,a2​,…,ak​ 是任意整数.则同余方程组

{x≡a1(modm1)x≡a2(modm2)⋮x≡ak(modmk)\begin{cases}
x \equiv a_1 \pmod{m_1} \\
x \equiv a_2 \pmod{m_2} \\
\vdots \\
x \equiv a_k \pmod{m_k}
\end{cases}
⎩⎨⎧​x≡a1​(modm1​)x≡a2​(modm2​)⋮x≡ak​(modmk​)​

在模 M=m1m2⋯mkM = m_1 m_2 \cdots m_kM=m1​m2​⋯mk​ 意义下有唯一解.

### 环论形式

设 RRR 是交换幺环，I1,I2,…,IkI_1, I_2, \ldots, I_kI1​,I2​,…,Ik​ 是 RRR 的理想.如果这些理想两两互质（即 Ii+Ij=RI_i + I_j = RIi​+Ij​=R 当 i≠ji \neq ji=j），则存在环同构

R/(I1∩I2∩⋯∩Ik)≅R/I1×R/I2×⋯×R/IkR/(I_1 \cap I_2 \cap \cdots \cap I_k) \cong R/I_1 \times R/I_2 \times \cdots \times R/I_k
R/(I1​∩I2​∩⋯∩Ik​)≅R/I1​×R/I2​×⋯×R/Ik​

# 域论(Field Theory)

## 域的定义

**域(field)** 是一个交换幺环，其中每个非零元素都有乘法逆元.

等价地，域 FFF 是满足以下条件的集合：

1. (F,+)(F,+)(F,+) 是 Abel 群，单位元记作 000
2. (F∖{0},⋅)(F \setminus \{0\}, \cdot)(F∖{0},⋅) 是 Abel 群，单位元记作 111
3. 分配律：∀a,b,c∈F,a⋅(b+c)=a⋅b+a⋅c\forall a,b,c \in F, a \cdot (b + c) = a \cdot b + a \cdot c∀a,b,c∈F,a⋅(b+c)=a⋅b+a⋅c

### 域的基本性质

1. 域没有零因子
2. 域是整环
3. 域的唯一理想是 (0)(0)(0) 和域本身
4. 每个有限整环都是域

## 域的例子

- **有理数域** Q\mathbb{Q}Q：最小的特征为 000 的域
- **实数域** R\mathbb{R}R：实数集在通常的加法和乘法下构成域
- **复数域** C\mathbb{C}C：复数集是代数闭域
- **有限域** Fp\mathbb{F}_pFp​：当 ppp 是素数时，Z/pZ\mathbb{Z}/p\mathbb{Z}Z/pZ 构成有 ppp 个元素的域
- **函数域**：有理函数域 F(x)F(x)F(x)，其中 FFF 是域

### 域的特征

域 FFF 的**特征** char(F)\mathrm{char}(F)char(F) 定义为最小的正整数 ppp 使得 p⋅1F=0Fp \cdot 1_F = 0_Fp⋅1F​=0F​.

如果不存在这样的正整数，则 char(F)=0\mathrm{char}(F) = 0char(F)=0.

**性质**：域的特征要么是 000，要么是素数.

## 域的扩张

### 扩张的定义

设 FFF 和 KKK 是域，如果 F⊆KF \subseteq KF⊆K，则称 KKK 是 FFF 的**扩域**或**扩张**，记作 K/FK/FK/F.

### 扩张的度数

域扩张 K/FK/FK/F 的**度数** [K:F][K:F][K:F] 定义为 KKK 作为 FFF-向量空间的维数.

若 [K:F]<∞[K:F] < \infty[K:F]<∞，则称 K/FK/FK/F 是**有限扩张**；否则称为**无限扩张**.

### 塔定理

若 L/KL/KL/K 和 K/FK/FK/F 都是有限扩张，则 L/FL/FL/F 也是有限扩张，且

[L:F]=[L:K]⋅[K:F][L:F] = [L:K] \cdot [K:F]
[L:F]=[L:K]⋅[K:F]

### 代数元和超越元

设 K/FK/FK/F 是域扩张，α∈K\alpha \in Kα∈K.

- 如果存在非零多项式 f(x)∈F[x]f(x) \in F[x]f(x)∈F[x] 使得 f(α)=0f(\alpha) = 0f(α)=0，则称 α\alphaα 是 FFF 的**代数元**
- 否则称 α\alphaα 是 FFF 的**超越元**

### 代数扩张

如果域扩张 K/FK/FK/F 中的每个元素都是 FFF 的代数元，则称 K/FK/FK/F 是**代数扩张**.

**定理**：有限扩张都是代数扩张.

## 有限域

### 有限域的存在性和唯一性

**定理**：对于素数 ppp 和正整数 nnn，存在唯一的（在同构意义下）有 pnp^npn 个元素的有限域，记作 Fpn\mathbb{F}_{p^n}Fpn​ 或 GF(pn)\mathrm{GF}(p^n)GF(pn).

### 有限域的构造

1. **素域**：Fp=Z/pZ\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}Fp​=Z/pZ，其中 ppp 是素数
2. **扩域**：Fpn≅Fp[x]/(f(x))\mathbb{F}_{p^n} \cong \mathbb{F}_p[x]/(f(x))Fpn​≅Fp​[x]/(f(x))，其中 f(x)f(x)f(x) 是 Fp\mathbb{F}_pFp​ 上的 nnn 次不可约多项式

### 有限域的性质

1. Fpn\mathbb{F}_{p^n}Fpn​ 的特征是 ppp
2. Fpn\mathbb{F}_{p^n}Fpn​ 的乘法群 Fpn∗\mathbb{F}_{p^n}^*Fpn∗​ 是循环群，阶为 pn−1p^n - 1pn−1
3. Frobenius 自同态：ϕ:x↦xp\phi: x \mapsto x^pϕ:x↦xp 是 Fpn\mathbb{F}_{p^n}Fpn​ 的自同态
4. Fpn\mathbb{F}_{p^n}Fpn​ 中每个元素都满足 xpn=xx^{p^n} = xxpn=x

## 伽罗瓦域

### 伽罗瓦理论

**伽罗瓦理论**研究域扩张的自同构群与中间域之间的对应关系.

设 K/FK/FK/F 是一个域扩张，其中 FFF 称为基域，KKK 称为扩张域.若存在域 EEE 满足

F⊆E⊆K,F \subseteq E \subseteq K,
F⊆E⊆K,

则称 EEE 为扩张 K/FK/FK/F 的一个**中间域**.

伽罗瓦理论的基本思想是：通过研究扩张域 KKK 中固定基域 FFF 的自同构，可以得到关于中间域结构的信息.也就是说，域扩张中的“对称性”可以用群来刻画，而中间域则与这些群的子群相对应.

### 伽罗瓦扩张

域扩张 K/FK/FK/F 称为**伽罗瓦扩张**，如果它是有限的、正规的且可分的.

具体来说：

1. **有限性**指 KKK 作为 FFF 上的向量空间维数有限，即

   [K:F]<∞.[K:F] < \infty.
   [K:F]<∞.
2. **正规性**指任意 FFF 上不可约多项式若在 KKK 中有一个根，则它在 KKK 中完全分裂.
3. **可分性**指 KKK 中任意元素在 FFF 上的最小多项式都是可分多项式，即没有重根.

因此，伽罗瓦扩张是一类性质较好的有限域扩张.对于这类扩张，扩张次数与其自同构群的阶数相等，即

∣Gal(K/F)∣=[K:F].|\mathrm{Gal}(K/F)| = [K:F].
∣Gal(K/F)∣=[K:F].

### 伽罗瓦群

设 K/FK/FK/F 是伽罗瓦扩张.K/FK/FK/F 的**伽罗瓦群**记作

Gal(K/F),\mathrm{Gal}(K/F),
Gal(K/F),

它由 KKK 的所有固定 FFF 中元素的自同构组成，即

Gal(K/F)σ∈Aut(K)∣σ(a)=a, ∀a∈F.\mathrm{Gal}(K/F)
{\sigma \in \mathrm{Aut}(K) \mid \sigma(a)=a,\ \forall a\in F}.
Gal(K/F)σ∈Aut(K)∣σ(a)=a, ∀a∈F.

其中 Aut(K)\mathrm{Aut}(K)Aut(K) 表示域 KKK 的所有自同构构成的群.

换言之，Gal(K/F)\mathrm{Gal}(K/F)Gal(K/F) 中的元素是从 KKK 到自身的域同构，并且它们在 FFF 上保持恒等.也就是说，对于任意 σ∈Gal(K/F)\sigma \in \mathrm{Gal}(K/F)σ∈Gal(K/F)，都有

σ∣F=idF.\sigma|_F = \mathrm{id}_F.
σ∣F​=idF​.

伽罗瓦群的运算是映射的复合.若 σ,τ∈Gal(K/F)\sigma,\tau \in \mathrm{Gal}(K/F)σ,τ∈Gal(K/F)，则

σ∘τ∈Gal(K/F).\sigma \circ \tau \in \mathrm{Gal}(K/F).
σ∘τ∈Gal(K/F).

因此 Gal(K/F)\mathrm{Gal}(K/F)Gal(K/F) 构成一个群.它反映了扩张 K/FK/FK/F 的对称结构.

### 伽罗瓦基本定理

设 K/FK/FK/F 是伽罗瓦扩张，且

G=Gal(K/F).G=\mathrm{Gal}(K/F).
G=Gal(K/F).

则 K/FK/FK/F 的中间域与 GGG 的子群之间存在一一对应：

中间域 E:F⊆E⊆K⟷子群 H≤G.{\text{中间域 } E: F \subseteq E \subseteq K}
\longleftrightarrow
{\text{子群 } H \leq G}.
中间域 E:F⊆E⊆K⟷子群 H≤G.

这个对应由

E↦Gal(K/E)E \mapsto \mathrm{Gal}(K/E)
E↦Gal(K/E)

和

H↦KHH \mapsto K^H
H↦KH

给出.其中

KH=x∈K∣σ(x)=x, ∀σ∈HK^H={x\in K \mid \sigma(x)=x,\ \forall \sigma\in H}
KH=x∈K∣σ(x)=x, ∀σ∈H

称为子群 HHH 的**不动域**.

需要注意的是，这个对应是**反序对应**.也就是说，若

E1⊆E2,E_1 \subseteq E_2,
E1​⊆E2​,

则有

Gal(K/E2)⊆Gal(K/E1).\mathrm{Gal}(K/E_2) \subseteq \mathrm{Gal}(K/E_1).
Gal(K/E2​)⊆Gal(K/E1​).

因此，中间域越大，对应的子群越小；中间域越小，对应的子群越大.

此外，若 EEE 是 K/FK/FK/F 的中间域，则有

[K:E]=∣Gal(K/E)∣.[K:E]=|\mathrm{Gal}(K/E)|.
[K:E]=∣Gal(K/E)∣.

若对应的子群 H=Gal(K/E)H=\mathrm{Gal}(K/E)H=Gal(K/E) 是 GGG 的正规子群，则 E/FE/FE/F 也是伽罗瓦扩张，并且有群同构

Gal(E/F)≅G/H.\mathrm{Gal}(E/F)\cong G/H.
Gal(E/F)≅G/H.
