---
title: Crypto数学 | 1. 线性代数
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/math-for-crypto-linear-algebra
published_at: '2026-12-11'
archived_at: '2026-12-29'
category: 12-cryptography
tags:
- Crypto
- 数学
- 线性代数
summary: 线性代数 !TIP 该篇文章旨在帮助新手快速学习Crypto必备的数学基础，内容上可能存在缺漏或错误等情况，请谅解 线性代数是研究向量空间及其线性变换的数学分支。它是现代数学的基础之一，广泛应用于计算机科学、物理学、经济学等领域。
  线性是指一种只涉及到加法和数乘运算。 引入 这里将展示一个方程组，并由此引入线性代数的几
license: 版权归原作者所有
content_hash: sha256:b533757633c738a78bcef57c43ccb8a45ae89a82c69115cc2a8e593d9abd03f1
---

> **原文标题**：Crypto数学 | 1. 线性代数
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/math-for-crypto-linear-algebra>
> **发布日期**：2026-12-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 线性代数

该篇文章旨在帮助新手快速学习Crypto必备的数学基础，内容上可能存在缺漏或错误等情况，请谅解

线性代数是研究向量空间及其线性变换的数学分支。它是现代数学的基础之一，广泛应用于计算机科学、物理学、经济学等领域。

线性是指一种只涉及到加法和数乘运算。

## 引入

这里将展示一个方程组，并由此引入线性代数的几个重要概念

{a11x1+a12x2+⋯+a1nxn=b1a21x1+a22x2+⋯+a2nxn=b2⋯am1x1+am2x2+⋯+amnxn=bm\left\{\begin{matrix}
a_{11}x_1 + a_{12}x_2 + &\cdots& + a_{1n}x_n = b_1 \\
a_{21}x_1 + a_{22}x_2 + &\cdots& + a_{2n}x_n = b_2 \\
&\cdots& \\
a_{m1}x_1 + a_{m2}x_2 + &\cdots& + a_{mn}x_n = b_m \\
\end{matrix}\right.⎩⎨⎧​a11​x1​+a12​x2​+a21​x1​+a22​x2​+am1​x1​+am2​x2​+​⋯⋯⋯⋯​+a1n​xn​=b1​+a2n​xn​=b2​+amn​xn​=bm​​

当bib_ibi​为 0 时，称为齐次线性方程组，否则称为非齐次线性方程组

## 行列式

### 行列式和行列式的值

对于上述线性方程组，可以用行列式的方法来求解。

先定义这样一个行列式

D=∣a11a12⋯a1na21a22⋯a2n⋮⋮⋱⋮am1am2⋯amn∣D=\begin{vmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn} \\
\end{vmatrix}D=​a11​a21​⋮am1​​a12​a22​⋮am2​​⋯⋯⋱⋯​a1n​a2n​⋮amn​​​

使用det(D)det(D)det(D)来表示这个行列式的值

记τ(j1j2⋯jn)\tau(j_1j_2\cdots j_n)τ(j1​j2​⋯jn​)来表示一个排列的逆序

det(D)=∑j1j2⋯jn(−1)τ(j1j2⋯jn)a1j1a2j2⋯amjndet(D)=\sum_{j_1j_2\cdots j_n}(-1)^{\tau(j_1j_2\cdots j_n)}a_{1j_1}a_{2j_2}\cdots a_{mj_n}det(D)=∑j1​j2​⋯jn​​(−1)τ(j1​j2​⋯jn​)a1j1​​a2j2​​⋯amjn​​

于是对于引入的线性方程组，可以类似定义这样的行列式

D1=∣b1a12⋯a1nb2a22⋯a2n⋮⋮⋱⋮bmam2⋯amn∣D_1=\begin{vmatrix}
b_1 & a_{12} & \cdots & a_{1n} \\
b_2 & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
b_m & a_{m2} & \cdots & a_{mn} \\
\end{vmatrix}D1​=​b1​b2​⋮bm​​a12​a22​⋮am2​​⋯⋯⋱⋯​a1n​a2n​⋮amn​​​

易得到这个线性方程组的一个变量的解x1=det(D1)det(D)x_1=\frac{det(D_1)}{det(D)}x1​=det(D)det(D1​)​，其余的变量的解类似

然而公式计算行列式过于复杂，于是有几种简化行列式的变换方法

**换法**：将行列式的某一行或某一列的元素交换，得到一个新的行列式。交换两行或两列会使行列式的值变号。
**倍法**：将行列式的某一行或某一列的元素乘以一个数，得到一个新的行列式。
**消法**：将行列式的某一行或某一列的元素乘以一个数，然后加到另一行或另一列上，得到一个新的行列式。
**分拆**：将行列式分解为两个或多个较小的行列式的乘积。

同时对于一些特殊的行列式也有一些简化的方法，例如：

- 对于上三角行列式，行列式的值等于**对角线元素的乘积**，下三角同理

行列式主要的运用就是计算值，使用 python 或 sage 等工具可以快速求值，这里只需要能明白如何计算，以及粗略估算即可。

## 矩阵

明白了行列式之后，就可以引入矩阵的概念

矩阵在表示上和行列式类似，对于引入的线性方程组取其系数可以构造如下矩阵

A=(a11a12⋯a1na21a22⋯a2n⋮⋮⋱⋮am1am2⋯amn)A=\begin{pmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn} \\
\end{pmatrix}A=​a11​a21​⋮am1​​a12​a22​⋮am2​​⋯⋯⋱⋯​a1n​a2n​⋮amn​​​

但需要辨析的是行列式是一个数，而矩阵是一个数学结构

一般称行列数相等的矩阵为**方阵**，当一个方阵除对角线元素外，其余元素均为 0 时，称为**对角矩阵**，当对角阵的主对角线上元素都为 1 时，称为**单位矩阵**，单位矩阵通常记作InI_nIn​或EnE_nEn​，nnn表示矩阵的阶数

之后可以引入对于矩阵的运算，例如加法、数乘、乘法等

- 矩阵加法：两个矩阵相加，要求两个矩阵的行数和列数相同，结果是一个新的矩阵
- 矩阵数乘：一个矩阵乘以一个数，结果是一个新的矩阵
- 矩阵乘法：两个矩阵相乘，要求第一个矩阵的列数等于第二个矩阵的行数，结果是一个新的矩阵

### 矩阵乘法

前两种运算比较好理解，这里讲一下矩阵的乘法

对于两个矩阵Am×nA_{m\times n}Am×n​和Bp×qB_{p\times q}Bp×q​要求p=np=np=n，则可以进行矩阵乘法（这里计算的是ABABAB，而非BABABA），其乘法结果是一个新的矩阵Cm×qC_{m\times q}Cm×q​，表示为AB=CAB=CAB=C

对于矩阵中每个元素的计算，用CijC_{ij}Cij​表示第iii行第jjj列的元素，则有如下公式

Cij=∑k=1nAikBkjC_{ij}=\sum_{k=1}^nA_{ik}B_{kj}Cij​=k=1∑n​Aik​Bkj​

能显然注意到矩阵的乘法不遵循交换律（注意区别左乘和右乘），但遵循结合律和分配律

### 矩阵的逆

对于引入的线性方程组，依据矩阵乘法可以很容易的写出如下的矩阵表示

(a11a12⋯a1na21a22⋯a2n⋮⋮⋱⋮am1am2⋯amn)(x1x2⋮xn)=(b1b2⋮bm)\begin{pmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn} \\
\end{pmatrix}
\begin{pmatrix}
x_1 \\
x_2 \\
\vdots \\
x_n \\
\end{pmatrix}
=\begin{pmatrix}
b_1 \\
b_2 \\
\vdots \\
b_m \\
\end{pmatrix}​a11​a21​⋮am1​​a12​a22​⋮am2​​⋯⋯⋱⋯​a1n​a2n​⋮amn​​​​x1​x2​⋮xn​​​=​b1​b2​⋮bm​​​

可以写作AX=BAX=BAX=B，其中XXX即为线性方程组要求的解

很容易想到将矩阵AAA除到等式右边而求得XXX，但这里的除法并不是简单的除法，而是矩阵的逆

并非所有的矩阵都有逆矩阵，只有当且仅当矩阵是方阵并且行列式不为 0 时，才存在逆矩阵

在实际计算中，对于AX=BAX=BAX=B，在 SageMath 中可以使用 `A.solve_right(B)`来求解XXX，而不需要手动计算逆矩阵，其返回的结果是该条件下的一个特解或是唯一解

### 矩阵的初等变换

行列式的三种变换方法在矩阵中都可以使用

- 换法：将矩阵的某一行或某一列的元素交换，得到一个新的矩阵。交换两行或两列会使行列式的值变号。
- 倍法：将矩阵的某一行或某一列的元素乘以一个数，得到一个新的矩阵。
- 消法：将矩阵的某一行或某一列的元素乘以一个数，然后加到另一行或另一列上，得到一个新的矩阵。

可以将任意的矩阵通过初等变换化为行最简矩阵，形如

(1000001100000100000100000)\begin{pmatrix}
1 & 0 & 0 & 0 & 0 \\
0 & 1 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 & 0 \\
0 & 0 & 0 & 0 & 1 \\
0 & 0 & 0 & 0 & 0 \\
\end{pmatrix}​10000​01000​01000​00100​00010​​

### 分块矩阵

分块矩阵是指将一个矩阵分成若干个小矩阵的形式。形如

(ABCD)\left(\begin{array}{c|c}
A & B \\
\hline
C & D \\
\end{array}\right)(AC​BD​​)

其中AAA、BBB、CCC、DDD都是矩阵，并要注意其对应规模要一致

### 矩阵的向量表示

对于引入的线性方程组，以及其矩阵表示，能发现之间的乘法计算，和向量的点乘计算是类似的。例如

对于在向量空间中，定义了 m 个基向量a1⃗=(a11,a12,⋯ ,a1n)\vec{a_1}=(a_{11},a_{12},\cdots,a_{1n})a1​​=(a11​,a12​,⋯,a1n​)，a2⃗=(a21,a22,⋯ ,a2n)\vec{a_2}=(a_{21},a_{22},\cdots,a_{2n})a2​​=(a21​,a22​,⋯,a2n​)和a2⃗=(am1,am2,⋯ ,amn)\vec{a_2}=(a_{m1},a_{m2},\cdots,a_{mn})a2​​=(am1​,am2​,⋯,amn​)，那么在这个向量空间中的任意一个向量b⃗\vec{b}b可以表示为b⃗=∑i=1mxiai⃗=(∑i=1mxiai1,∑i=1mxiai2,⋯ ,∑i=1mxiain)\vec{b}=\sum_{i=1}^mx_i\vec{a_i}=(\sum_{i=1}^mx_i a_{i1},\sum_{i=1}^mx_i a_{i2},\cdots,\sum_{i=1}^mx_i a_{in})b=∑i=1m​xi​ai​​=(∑i=1m​xi​ai1​,∑i=1m​xi​ai2​,⋯,∑i=1m​xi​ain​)，将这个类似的点乘计算放到矩阵乘法中，就能得到这样的矩阵表示

(a1⃗a2⃗⋮am⃗)(x1x2⋮xm)=b⃗ T\begin{pmatrix}
\vec{a_1} \\
\vec{a_2} \\
\vdots \\
\vec{a_m} \\
\end{pmatrix}
\begin{pmatrix}
x_1 \\
x_2 \\
\vdots \\
x_m \\
\end{pmatrix}
=\vec{b}^{\ T}​a1​​a2​​⋮am​​​​​x1​x2​⋮xm​​​=b T

也就是最开始的线性方程组的矩阵表示

(a11a12⋯a1na21a22⋯a2n⋮⋮⋱⋮am1am2⋯amn)(x1x2⋮xn)=(b1b2⋮bm)\begin{pmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn} \\
\end{pmatrix}
\begin{pmatrix}
x_1 \\
x_2 \\
\vdots \\
x_n \\
\end{pmatrix}
=\begin{pmatrix}
b_1 \\
b_2 \\
\vdots \\
b_m \\
\end{pmatrix}​a11​a21​⋮am1​​a12​a22​⋮am2​​⋯⋯⋱⋯​a1n​a2n​⋮amn​​​​x1​x2​⋮xn​​​=​b1​b2​⋮bm​​​

通过这两个角度的理解，可以将矩阵更好理解其在向量空间中的作用，一般我们将一个矩阵中的列当作列向量，行当作行向量

⚠ 在数学上我们主要以列向量来探究问题，但在 SageMath 的计算中，是默认把矩阵作为行向量来处理，所以在理论中会以列向量来讨论，而在 SageMath 中会以行向量来讨论

由上述的表述，可以知道矩阵是表示了一个由列向量构成的向量组，或者说是一个向量空间的基底

### 线性无关

这里引入一下线性无关的概念

对于一个向量组a1⃗,a2⃗,⋯ ,an⃗\vec{a_1},\vec{a_2},\cdots,\vec{a_n}a1​​,a2​​,⋯,an​​，如果存在一组不全为 0 的数x1,x2,⋯ ,xnx_1,x_2,\cdots,x_nx1​,x2​,⋯,xn​，使得∑i=1nxiai⃗=0\sum_{i=1}^n x_i \vec{a_i} = 0∑i=1n​xi​ai​​=0，则称这个向量组是线性相关的，否则称为线性无关的

通俗讲就是，线性无关的向量组中任意一个向量都不可以由其他向量线性表示出来

### 矩阵的秩

对于矩阵所示的一个向量组，能找到的线性无关的向量组的最大个数称为这个矩阵的秩，记作rank(A)rank(A)rank(A)

此外，矩阵经过初等变换后，行最简矩阵的非零行数同样也是这个矩阵的秩（初等变换可以看作类似高斯消元，不会破坏向量间的相关性）

除此以外，秩还能看作是这个矩阵的列向量组或行向量组所张成的向量空间的维数

⚠ 空间维数 ≠ 向量维数。空间维数是指空间中线性无关的向量的个数即秩，向量维数是指向量的分量个数

### 正交性

当两个向量点乘的结果为 0 时，称这两个向量是**正交的**

当一个向量组内的任意两个向量都是正交的，则称这个向量组是**正交向量组**，张成的向量空间是**正交空间**

常用**施密特正交化**算法来将一个向量组转化为正交向量组

施密特正交化的计算方式如下

{b1⃗=a1⃗b2⃗=a2⃗−a2⃗⋅b1⃗b1⃗⋅b1⃗b1⃗…bn⃗=an⃗−∑i=1n−1an⃗⋅bi⃗bi⃗⋅bi⃗bi⃗\left\{\begin{align*}
&\vec{b_1} = \vec{a_1} \\
&\vec{b_2} = \vec{a_2} - \frac{\vec{a_2}\cdot\vec{b_1}}{\vec{b_1}\cdot\vec{b_1}}\vec{b_1} \\
&\dots \\
&\vec{b_n} = \vec{a_n} - \sum_{i=1}^{n-1}\frac{\vec{a_n}\cdot\vec{b_i}}{\vec{b_i}\cdot\vec{b_i}}\vec{b_i} \\
\end{align*}\right.⎩⎨⎧​​b1​​=a1​​b2​​=a2​​−b1​​⋅b1​​a2​​⋅b1​​​b1​​…bn​​=an​​−i=1∑n−1​bi​​⋅bi​​an​​⋅bi​​​bi​​​

然后对这组正交向量bi⃗\vec{b_i}bi​​进行单位化处理就能得到单位正交基bi⃗∣∣bi⃗∣∣\frac{\vec{b_i}}{||\vec{b_i}||}∣∣bi​​∣∣bi​​​

### 特征值和特征向量

特征值和特征向量主要用于描述矩阵的性质和行为。

对于一个方阵AAA，如果存在一个非零向量v⃗\vec{v}v和一个标量λ\lambdaλ，使得Av⃗=λv⃗A\vec{v}=\lambda\vec{v}Av=λv，则称λ\lambdaλ是矩阵AAA的**特征值**，v⃗\vec{v}v是对应特征值λ\lambdaλ的**特征向量**

特征值有这几个性质：

- det(A)=∏λdet(A)=\prod\lambdadet(A)=∏λ
- tr(A)=∑λ=∑i=1naiitr(A)=\sum\lambda=\sum_{i=1}^n a_{ii}tr(A)=∑λ=∑i=1n​aii​

由定义可知对于对角阵，特征值就是主对角线上的元素

### 相似矩阵

相似矩阵是指两个矩阵AAA和BBB，如果存在一个可逆矩阵PPP，使得B=P−1APB=P^{-1}APB=P−1AP，则称AAA和BBB是相似矩阵。

若两矩阵相似，则有

- 相同的特征值
- 相同的秩
- 相同的迹

⚠ 特征向量不一样

### 相似对角化

对于一个方阵AAA，如果存在一个可逆矩阵PPP和一个对角阵DDD，使得A=PDP−1A=PDP^{-1}A=PDP−1，则称AAA是可对角化的。

常用的对角化的方法是**特征值分解**，即将矩阵AAA分解为A=PDP−1A=PDP^{-1}A=PDP−1，其中DDD是由特征值构成的对角矩阵，PPP是由对应特征值的特征向量构成的矩阵。

并非所有矩阵都可以对角化，只有当矩阵的特征值都是不同的时，即特征向量线性无关时，才能对角化

对角化可以用来快速求矩阵的幂，例如An=PDP−1PDP−1⋯PDP−1=PDnP−1A^n=PDP^{-1}PDP^{-1}\cdots PDP^{-1}=PD^nP^{-1}An=PDP−1PDP−1⋯PDP−1=PDnP−1。因此可以简化矩阵的幂运算。

### Jordan 标准型

对于不可对角化的矩阵，可以使用**Jordan 形式**来进行近似对角化。A=PJP−1A=PJP^{-1}A=PJP−1，其中JJJ是一个如下图所示的块对角矩阵，每个块是一个 Jordan 块。

J=(Jk1(λ1)0⋯00Jk2(λ2)⋯0⋮⋮⋱⋮00⋯Jkm(λm))J=\begin{pmatrix}
J_{k_1}(\lambda_1) & 0 & \cdots & 0 \\
0 & J_{k_2}(\lambda_2) & \cdots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & J_{k_m}(\lambda_m) \\
\end{pmatrix}J=​Jk1​​(λ1​)0⋮0​0Jk2​​(λ2​)⋮0​⋯⋯⋱⋯​00⋮Jkm​​(λm​)​​

每一个 Jordan 块的形式如下，kkk表示λ\lambdaλ的重数

Jk(λ)=(λ10⋯00λ1⋯000λ⋯0⋮⋮⋮⋱1000⋯λ)k×kJ_k(\lambda)=\begin{pmatrix}
\lambda & 1 & 0 & \cdots & 0 \\
0 & \lambda & 1 & \cdots & 0 \\
0 & 0 & \lambda & \cdots & 0 \\
\vdots & \vdots & \vdots & \ddots & 1 \\
0 & 0 & 0 & \cdots & \lambda \\
\end{pmatrix}_{k\times k}Jk​(λ)=​λ00⋮0​1λ0⋮0​01λ⋮0​⋯⋯⋯⋱⋯​0001λ​​k×k​

于是同样的，在计算矩阵幂的时候就有An=PJnP−1A^n=PJ^nP^{-1}An=PJnP−1

（事实上任何一个 n 阶方阵都有 Jordan 标准型，此处证明从略。而且能注意到对于可相似对角化的矩阵而言，其对角化矩阵就是在一种特殊情况下的 Jordan 标准型）

### 核空间

前面提到过矩阵可以表示成一组由向量张成的向量空间，而矩阵的核空间是指所有被矩阵映射到零向量的向量所构成的空间，记作 N(A)N(A)N(A)

施工中...
