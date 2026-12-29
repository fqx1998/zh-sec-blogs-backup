---
title: GL(n,p)矩阵的对角化 & Jordan Canonical Form
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/jordan-diagonalizing
published_at: '2021-10-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Crypto
- Math
summary: 上上次说了一个模n矩阵的快速计算的两种方法，其实如果能把矩阵“对角化”的话，还可以进一步减少运算复杂度（不过这种方法在模n/模p下比较看运气）；另外，上次在说GL(n,p)的群阶时说了两个简略的证明，如果用Jordan Canonical
  Form来解释的话好像会更清晰.
license: 版权归原作者所有
content_hash: sha256:cd4aaf5a70c2c1596a8bc515e9e91797ae2f0ca4df34e9c9ed51c9120d1eb104
---

> **原文标题**：GL(n,p)矩阵的对角化 & Jordan Canonical Form
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/jordan-diagonalizing>
> **发布日期**：2021-10-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[上上次](https://tover.xyz/p/Fibonacci-series/)说了一个模n矩阵的快速计算的两种方法，其实如果能把矩阵“对角化”的话，还可以进一步减少运算复杂度（不过这种方法在模n/模p下比较看运气）；另外，[上次](https://tover.xyz/p/Order-GLnFp/)在说GL(n,p)的群阶时说了两个简略的证明，如果用Jordan Canonical Form来解释的话好像会更清晰.

# 普通矩阵的对角化

这里说的“普通矩阵”，其实是指线性代数里学的R\mathbb{R}R上的矩阵，它的对角化方法在[GSLA]的6.2节有说到；给定一个n∗nn*nn∗n的非奇异矩阵AAA，要求它的对角矩阵Λ\LambdaΛ和对角化变化矩阵XXX的话：

1. 先求出AAA的[特征多项式](https://en.wikipedia.org/wiki/Characteristic_polynomial)pA(x)p_A(x)pA​(x)，根据[Cayley–Hamilton定理](https://en.wikipedia.org/wiki/Cayley%E2%80%93Hamilton_theorem)：

   pA(λ)=det(A−λIn∗n)p_A(\lambda) = det(A-\lambda I_{n*n})
   pA​(λ)=det(A−λIn∗n​)
2. 通过解pA(λ)=0p_A(\lambda)=0pA​(λ)=0可以解出AAA的nnn个特征值λ1,...,λn\lambda_1,...,\lambda_nλ1​,...,λn​，如果这nnn个特征值各不相同的话，就直接有：

   Λ=(λ10⋯00λ2⋯0⋮⋮⋱⋮00⋯λn)\Lambda =
   \begin{pmatrix}
   \lambda_1 & 0 & \cdots & 0 \\
   0 & \lambda_2 & \cdots & 0 \\
   \vdots & \vdots & \ddots & \vdots \\
   0 & 0 & \cdots & \lambda_n \\
   \end{pmatrix}
   Λ=⎝⎛​λ1​0⋮0​0λ2​⋮0​⋯⋯⋱⋯​00⋮λn​​⎠⎞​
3. 接着解出nnn个特征值对应的nnn个特征向量x1,...,xnx_1,...,x_nx1​,...,xn​，通过解方程：

   (A−λiI)xi=0(A-\lambda_iI)x_i = 0
   (A−λi​I)xi​=0

   可以解出各xix_ixi​，然后就有：

   X=[x1,x2,...,xn]X = [x_1, x_2, ..., x_n]
   X=[x1​,x2​,...,xn​]

   可以简单验算一下有：

   AX=XΛ=[λ1x1,λ2x2,...,λnxn]AX = X\Lambda =
   [\lambda_1x_1, \lambda_2x_2, ..., \lambda_nx_n]
   AX=XΛ=[λ1​x1​,λ2​x2​,...,λn​xn​]

   最后对角化其实就是：

   A=XΛX−1A = X \Lambda X^{-1}
   A=XΛX−1

矩阵对角化的经典应用就是用来加快求幂：

Ak=XΛkX−1A^k = X \Lambda^k X^{-1}
Ak=XΛkX−1

简要证明一下：原本AkA^kAk的话需要做kkk次（优化后log(k)log(k)log(k)次）n∗nn*nn∗n的矩阵乘法，每次复杂度是O(n3)O(n^3)O(n3)，（优化后是O(n2+α)O(n^{2+\alpha})O(n2+α)）；对角化后的Λk\Lambda^kΛk需要做kkk次（优化后log(k)log(k)log(k)次）n∗nn*nn∗n**对角矩阵**的乘法，每次复杂度O(n)O(n)O(n)，另外加两次矩阵乘法；所以在kkk很大的情况下是可以大大提高运算速度的：

O(log(k))∗O(n)+2∗O(n2+α)≈O(n∗log(k))O(log(k))*O(n)+2*O(n^{2+\alpha}) \approx O(n*log(k))
O(log(k))∗O(n)+2∗O(n2+α)≈O(n∗log(k))

但是，在普通矩阵对角化的时候还有一些问题，比如：

1. 特征多项式pA(x)=0p_A(x)=0pA​(x)=0无实数解的时候怎么办？
2. 解出的特征值有重解（λi=λj\lambda_i=\lambda_jλi​=λj​）的话怎么办？

## 域扩张（field extensions）

对于第一个问题，可以用[域扩张](https://en.wikipedia.org/wiki/Field_extension)的方法，把实数域R\mathbb{R}R扩张到复数域C\mathbb{C}C，即原来AAA是在R\mathbb{R}R上做运算的，现在改成在C\mathbb{C}C上运算，那么pA(x)=0p_A(x)=0pA​(x)=0就总会有解，只不过有的可能是复数解（有iii），Λ\LambdaΛ和XXX上也会有复数。

## 若尔当型（Jordan Form）

对于第二个问题，可以用[Jordan Form](https://en.wikipedia.org/wiki/Jordan_normal_form)来解决；Jordan Form（Jordan Matrix）就是kkk 个块（Jordan Block）组成的块对角矩阵，如：

(J10⋯00J2⋯0⋮⋮⋱⋮00⋯Jk)\begin{pmatrix}
J_1 & 0 & \cdots & 0 \\
0 & J_2 & \cdots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & J_k \\
\end{pmatrix}
⎝⎛​J1​0⋮0​0J2​⋮0​⋯⋯⋱⋯​00⋮Jk​​⎠⎞​

其中，kkk等于AAA的所有特征值的[几何重数](https://en.wikipedia.org/wiki/Eigenvalues_and_eigenvectors#Eigenspaces,_geometric_multiplicity,_and_the_eigenbasis_for_matrices)之和，也有说是独立的特征向量（independent eigenvectors）个数；一般情况下是pA(λ)p_A(\lambda)pA​(λ)的不同根的个数，但也有相同的根λi\lambda_iλi​对应多个Jordan Block的情况（，好像还需要看(A−λiI)(A-\lambda_iI)(A−λi​I)对应零空间的维度？），可以参考下[这里](https://zhuanlan.zhihu.com/p/46087288)的一个例子；

![](./images/01.webp)

Jordan Matrix中，λi\lambda_iλi​对应的一个JiJ_iJi​长这样子：

(λi10λi1⋱⋱λi10λi)\begin{pmatrix}
\lambda_i & 1 & & & 0 \\
& \lambda_i & 1 & & \\
& & \ddots & \ddots \\
& & & \lambda_i & 1 \\
0 & & & & \lambda_i \\
\end{pmatrix}
⎝⎛​λi​0​1λi​​1⋱​⋱λi​​01λi​​⎠⎞​

即对角线上是λi\lambda_iλi​，对角线上一个（叫上对角线？）是111；其中每一个JiJ_iJi​的大小可以通过下面方式计算：

![](./images/02.webp)

任何的非奇异方阵AAA都会相似于一个Jordan矩阵JJJ，即可以找到一个BBB，使得：

A=BJB−1A = BJB^{-1}
A=BJB−1

（顺便贴一下[GSLA] 8.3的说法，感觉比我说的简洁）

![](./images/03.webp)

所以如果可以搞出JJJ的话，也可以用类似对角化的方法加快幂运算：

Ak=BJkB−1A^k = B J^k B^{-1}
Ak=BJkB−1

其中JJJ做了kkk次方后仍然是只有“两条对角线”的的矩阵，即也是kkk次（优化后log(k)log(k)log(k)次）O(n)O(n)O(n)的矩阵乘法；

JJJ的求法可以参考[知乎的一个专栏](https://zhuanlan.zhihu.com/p/337122096)；BBB的求法可以参考[维基百科](https://zh.wikipedia.org/wiki/%E8%8B%A5%E5%B0%94%E5%BD%93%E6%A0%87%E5%87%86%E5%9E%8B)；大概就是：

1. 求pA(λ)p_A(\lambda)pA​(λ)和各λi\lambda_iλi​；
2. 求λi\lambda_iλi​对应的Jordan块的阶数，根据阶数构造Jordan块，然后拼接Jordan矩阵；
3. 如果JiJ_iJi​的阶数为111的话，BBB中对应那一列就是λi\lambda_iλi​对应的特征向量，即计算

   (A−λiI)bi=0(A-\lambda_iI)b_i = 0
   (A−λi​I)bi​=0
4. 如果JiJ_iJi​阶数为l>1l>1l>1的话，即可以算出BBB中的lll个向量，其中第一个可以是λi\lambda_iλi​的特征向量：

   (A−λiI)bi,1=0(A-\lambda_iI)b_{i, 1} = 0
   (A−λi​I)bi,1​=0

   然后其他剩余的l−1l-1l−1个向量可以通过解：

   (A−λiI)bi,j=bi,j−1(A-\lambda_iI)b_{i, j} = b_{i, j-1}
   (A−λi​I)bi,j​=bi,j−1​

   得出（~~不过写代码时好像见到有无解的情况。。。~~）

# GL(n, p)上的对角化

GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)上的对角化其实跟R\mathbb{R}R上的**差不多**，只不过有一些需要注意的问题。

## 求特征值

按上面的说法，给定一个矩阵AAA，首先需要求它的特征多项式pA(λ)p_A(\lambda)pA​(λ)，求的方法是一样的，即解：

pA(λ)=det(A−λI),  in Fpp_A(\lambda) = det(A-\lambda I),\ \ in\ \mathbb{F}_p
pA​(λ)=det(A−λI),  in Fp​

只不过运算是在域Fp\mathbb{F}_pFp​上进行的；解特征值的方法也是一样的，即解：

pA(λ)=0,  in Fpp_A(\lambda)=0, \ \ in\ \mathbb{F}_p
pA​(λ)=0,  in Fp​

然后这里就有了第一个问题：**Fp\mathbb{F}_pFp​上的方程怎么解**？

1. 首先可以对pA(λ)p_A(\lambda)pA​(λ)进行分解，比如用[[Ber70](https://www.ams.org/journals/mcom/1970-24-111/S0025-5718-1970-0276200-X/)]的[方法](https://en.wikipedia.org/wiki/Berlekamp%E2%80%93Rabin_algorithm)，但后来发现其实用Sage就可以直接分解，只不过要把域定义好：

   ```python
   # Sage
   def factorFp(f, p):
     F.<a> = GF(p)
     R.<x> = PolynomialRing(F)
     return R(f).factor()
   ```
2. 如果pA(λ)p_A(\lambda)pA​(λ)可以被分解为若干个度（degree）为111的多项式（即最高次数项是λ\lambdaλ）的乘积，那么方程就可以直接被解了；比如在F3\mathbb{F}_3F3​上有：

   pA(λ)=λ3+λ2−λ−1=0,  in F3p_A(\lambda)=\lambda^3+\lambda^2-\lambda-1=0, \ \ in\ \mathbb{F}_3
   pA​(λ)=λ3+λ2−λ−1=0,  in F3​

   可以被分解为：

   (λ+2)∗(λ+1)2=0,  in F3(\lambda+2) * (\lambda+1)^2 = 0, \ \ in\ \mathbb{F}_3
   (λ+2)∗(λ+1)2=0,  in F3​

   就可以解出：

   λ=1,2,2 ;  in F3\lambda = 1, 2, 2\ ; \ \ in\ \mathbb{F}_3
   λ=1,2,2 ;  in F3​
3. 如果pA(λ)p_A(\lambda)pA​(λ)不能完全被分解为degree为111的多项式（或者直接不能被分解）的话，则需要使用域扩张的方法，扩展到更大的域上；比如在F3\mathbb{F}_3F3​上有：

   pA(λ)=λ3+λ2−λ+1=0,  in F3p_A(\lambda)=\lambda^3+\lambda^2-\lambda+1=0, \ \ in\ \mathbb{F}_3
   pA​(λ)=λ3+λ2−λ+1=0,  in F3​

   在F3\mathbb{F}_3F3​上pA(λ)p_A(\lambda)pA​(λ)是不可约的，于是可以把F3\mathbb{F}_3F3​扩张到：

   F33=F3[λ]/(λ3+λ2−λ+1)\mathbb{F}_{3^3}=\mathbb{F}_3[\lambda]/(\lambda^3+\lambda^2-\lambda+1)
   F33​=F3​[λ]/(λ3+λ2−λ+1)

   F33\mathbb{F}_{3^3}F33​即模pA(λ)p_A(\lambda)pA​(λ)的多项式环，其中系数的运算是在F3\mathbb{F}_3F3​上的，记F33\mathbb{F}_{3^3}F33​上的变量是xxx（只是个符号而已）；扩张后可以得到pA(λ)p_A(\lambda)pA​(λ)的三个不同解（原理未知，咕）：

   λ=x30,x31,x32;  in F33\lambda=x^{3^0}, x^{3^1}, x^{3^2} ;\ \ in\ \mathbb{F}_{3^3}
   λ=x30,x31,x32;  in F33​

   化简一下就是：

   λ=x,2x2+x+2,x2+x;  in F33\lambda = x, 2x^2+x+2, x^2+x ;\ \ in\ \mathbb{F}_{3^3}
   λ=x,2x2+x+2,x2+x;  in F33​
4. 如果pA(λ)p_A(\lambda)pA​(λ)被分解成多个degree大于1的不可约多项式的话，λ\lambdaλ**好像**就会分布在多个不同的域上；比如在F3\mathbb{F}_3F3​上有：

   pA(λ)=λ4+1=0,  in F3p_A(\lambda)=\lambda^4+1=0, \ \ in\ \mathbb{F}_3
   pA​(λ)=λ4+1=0,  in F3​

   pA(λ)p_A(\lambda)pA​(λ)可以被分解为：

   pA(λ)=(λ2+λ+2)∗(λ2+2∗λ+2),  in F3p_A(\lambda) = (\lambda^2+\lambda+2) * (\lambda^2+2*\lambda+2), \ \ in\ \mathbb{F}_3
   pA​(λ)=(λ2+λ+2)∗(λ2+2∗λ+2),  in F3​

   λ\lambdaλ就会分布在两个域上：F3[λ]/(λ2+λ+2)\mathbb{F}_3[\lambda]/(\lambda^2+\lambda+2)F3​[λ]/(λ2+λ+2)和F3[λ]/(λ2+2∗λ+2)\mathbb{F}_3[\lambda]/(\lambda^2+2*\lambda+2)F3​[λ]/(λ2+2∗λ+2)；

   感觉上应该会有方法扩张到同一个更大的域上（咕

## 对角化

对角化的方法基本上是一样的，特征值λi\lambda_iλi​各不相同的话就可以生成对角矩阵Λ\LambdaΛ，有重根的话就可以生成Jordan矩阵JJJ；但像上面第4点说的，如果λ\lambdaλ分布在不同的域上的话会有问题（咕

Demo Code：

```python
# Sage
# 函数可以复制文章最下面的Demo Code

if __name__ == '__main__':
  p = 33285073849485750791903437807279991921
  m = matrix(IntegerModRing(p), [
    [1, 1, 1],
    [1, 0, 0],
    [0, 1, 0]])
  print(factorFp(m.charpoly(), p))
  B, J, Bi = jordanDiagon(m, p)
  print(p)
  print(J)
  print('--- ---')

  q = 38845988283830087557982578789883120419
  m = matrix(IntegerModRing(q), [
    [1, 1, 1],
    [1, 0, 0],
    [0, 1, 0]])
  print(factorFp(m.charpoly(), q))
  B, J, Bi = jordanDiagon(m, q)
  print(p)
  print(J)
```

之所以是Demo Code是因为上面问题是没有解决的，即不是每个矩阵都能分解，但维度n≤3n \le 3n≤3的话是都适用的；用了一个[series](https://tover.xyz/p/Fibonacci-series/)中的矩阵和eee分解的两个素数做例子，其中若p=33285073849485750791903437807279991921p=33285073849485750791903437807279991921p=33285073849485750791903437807279991921的话，可以解出：

λ1=13232791622035946436448165355007395754,  in Fpλ2=x,  in Fp2λ3=33285073849485750791903437807279991920∗y+20052282227449804355455272452272596168,  in Fp2\lambda_1 = 13232791622035946436448165355007395754, \ \ in\ \mathbb{F}_p \\
\lambda_2 = x, \ \ in\ \mathbb{F}_{p^2} \\
\lambda_3 = 33285073849485750791903437807279991920*y + 20052282227449804355455272452272596168, \ \ in\ \mathbb{F}_{p^2} \\
λ1​=13232791622035946436448165355007395754,  in Fp​λ2​=x,  in Fp2​λ3​=33285073849485750791903437807279991920∗y+20052282227449804355455272452272596168,  in Fp2​

然后就可以构造出对角矩阵：

Λ=(λ1000λ2000λ3)\Lambda=
\begin{pmatrix}
\lambda_1 & 0 & 0 \\
0 & \lambda_2 & 0 \\
0 & 0 & \lambda_3 \\
\end{pmatrix}
Λ=⎝⎛​λ1​00​0λ2​0​00λ3​​⎠⎞​

看上去同样是可以用这种方法，再求出BBB，然后用BΛkB−1B \Lambda^k B^{-1}BΛkB−1加快求幂，但是要注意扩展域后是在Fp2\mathbb{F}_{p^2}Fp2​上做的乘法运算；在最坏的情况下，是在Fpn\mathbb{F}_{p^n}Fpn​上（即pA(λ)p_A(\lambda)pA​(λ)是不可约的情况）做(n∗log(k))(n*log(k))(n∗log(k))次乘法运算，一般的多项式乘法的复杂度是O(n2)O(n^2)O(n2)，使用[FFT](https://en.wikipedia.org/wiki/Fast_Fourier_transform)可优化到O(n∗log(n))O(n*log(n))O(n∗log(n))；即求AAA的kkk次幂可从原来的O(n2+α∗log(k))O(n^{2+\alpha}*log(k))O(n2+α∗log(k))优化到：

O(n2∗log(n)∗log(k))O(n^2*log(n)*log(k))
O(n2∗log(n)∗log(k))

所以其实这种优化是比较“看脸”的，而且据说已经有矩阵乘法的方法可以做到O(n2∗log(n))O(n^2*log(n))O(n2∗log(n))了[Wied14]，不过如果pA(λ)p_A(\lambda)pA​(λ)是可约的话还是可以优化一下的（

# 扩展

既然现在知道GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)的对角化方法了，那么就进一步解释[上次](https://tover.xyz/p/Order-GLnFp/)计算GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)的阶的证明了（大概讲一下成因，详细的证明不会写，咕）；另外这里也提供一种生成GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)的“最大阶”（pn−1p^n-1pn−1）的方法：

## 证明的进一步解释

**首先**说一下“最大阶”的证明，当时的说法是：对于A∈GL(n,Fp)A \in GL(n, \mathbb{F}_p)A∈GL(n,Fp​)的话，最大的AAA的阶是pn−1p^n-1pn−1，原因是pA(λ)p_A(\lambda)pA​(λ)最多nnn项，减去全000项的话最多就有pn−1p^n-1pn−1种特征多项式；当时[论坛](https://mathoverflow.net/questions/109483/maximal-order-of-elements-in-gln-p)的那段回复后面还有一段：

![](./images/04.webp)

大概意思就是pA(λ)p_A(\lambda)pA​(λ)的解（在阶最大的情况？）是在扩张后的域Fpn\mathbb{F}_{p^n}Fpn​上的，那么对角矩阵/Jordan矩阵的运算是在Fpn\mathbb{F}_{p^n}Fpn​上的，先看一下比较简单的对角矩阵的情况：由于Fpn\mathbb{F}_{p^n}Fpn​的阶就是pn−1p^n-1pn−1，所以Λ\LambdaΛ在做pn−1p^n-1pn−1次自乘后对角线上所有元素就会变为111，即：

Λpn−1=I ,    in Fpn\Lambda^{p^n-1} = I\ , \ \ \ \ in\ \mathbb{F}_{p^n}
Λpn−1=I ,    in Fpn​

Jordan矩阵的情况会比较复杂，经实验（懒得证了-），JJJ的上对角线上有111的话，阶上就会产生因子ppp，在奇素数的情况下应该可以证到阶会比pn−1p^n-1pn−1小的？（注意如果pA(λ)p_A(\lambda)pA​(λ)不可约的话特征值是nnn个Fpn\mathbb{F}_{p^n}Fpn​上的**不同**值）， 咕

**再**说一下阶的证明，当时的说法是：

Apr∏i=1nϕi(p)≡I  (in GLn(Zp))A^{p^r\prod_{i=1}^{n}\phi_i(p)} \equiv I \ \ (in\ GL_n(\mathbb{Z}_p))
Apr∏i=1n​ϕi​(p)≡I  (in GLn​(Zp​))

先看ϕi(p)\phi_i(p)ϕi​(p)的那nnn个因子，假设pA(λ)p_A(\lambda)pA​(λ)可以被分解为(n−i)(n-i)(n−i)个degree为111的多项式和剩余的111个不可约多项式，那么AAA的特征值就有(n−i)(n-i)(n−i)个在Fp\mathbb{F}_{p}Fp​上和iii个在Fpi\mathbb{F}_{p^i}Fpi​上，于是如果是特征值互不相等的情况的话，就有：

Λpi−1=I ,    in Fpi\Lambda^{p^i-1} = I\ , \ \ \ \ in\ \mathbb{F}_{p^i}
Λpi−1=I ,    in Fpi​

（注意pi−1p^i-1pi−1含因子p−1p-1p−1，也可看成Fp\mathbb{F}_{p}Fp​可以被扩张到Fpi\mathbb{F}_{p^i}Fpi​）；而ϕi(p)\phi_i(p)ϕi​(p)其实是pip^ipi的因子，所以就会有∏i=1nϕi(p)\prod_{i=1}^{n}\phi_i(p)∏i=1n​ϕi​(p)这一块；

如果AAA的特征值互不相等的话，就是大概对角化到一个Jordan矩阵，会产生若干的ppp的因子，至于为什么是prp^rpr可以看下[MW97]的第三章。。。

## 最大阶的生成元

A∈GL(n,Fp)A \in GL(n, \mathbb{F}_p)A∈GL(n,Fp​)的阶其实是和它的对角矩阵/Jordan矩阵的阶是一样的，按上面的说法，如果想达到最大阶的话，可以构造一个对角矩阵Λ\LambdaΛ，其元素都是Fpn\mathbb{F}_{p^n}Fpn​上的，而且至少一个是Fpn\mathbb{F}_{p^n}Fpn​的原根，那么Λ\LambdaΛ的阶就是pn−1p^n-1pn−1，即AAA的阶也是pn−1p^n-1pn−1；

根据上面的说法，pA(λ)p_A(\lambda)pA​(λ)应该是一个Fp\mathbb{F}_pFp​上不可约的多项式（而且pA(λ)=0p_A(\lambda)=0pA​(λ)=0至少有一个解是Fpn\mathbb{F}_{p^n}Fpn​的原根），在假设能找到这样的pA(λ)p_A(\lambda)pA​(λ)的前提下，可以通过以下方法找到GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)中一个阶为pn−1p^n-1pn−1的元素：

1. 构造pA(λ)p_A(\lambda)pA​(λ)的[伴随矩阵](https://en.wikipedia.org/wiki/Companion_matrix)，记为CCC：

   ![](./images/05.webp)
2. 选取随机R∈GL(n,Fp)R \in GL(n, \mathbb{F}_p)R∈GL(n,Fp​)，即可构造：

   A=RCR−1A = RCR^{-1}
   A=RCR−1
3. 根据伴随矩阵的性质，CCC的nnn个特征值就是pA(λ)p_A(\lambda)pA​(λ)对应的nnn个解；根据上面说法，CCC的阶是pn−1p^n-1pn−1；A≌CA≌CA≌C即AAA的阶和CCC相同，也为pn−1p^n-1pn−1

# Demo Code

贴一个不太完善的参考代码：

```python
# Sage
from collections import Counter

var('x')
def factorFp(f, p):
  F.<a> = GF(p)
  R.<x> = PolynomialRing(F)
  return R(f).factor()

def isIrreducible(f, p):
  ft = factorFp(f, p)
  return len(ft)==1 and ft[0][1]==1

# Actually, m.charpoly()
def getCharPoly(m):
  mm = m.change_ring(ZZ).change_ring(SR)  # Fp -> SR
  I = identity_matrix(mm.ncols())
  return (mm-x*I).det().expand()

def getLambdas(m, p):
  #cpm = getCharPoly(m)
  cpm = m.charpoly()
  fs = factorFp(cpm, p)
  F.<a> = GF(p)
  R.<x> = PolynomialRing(F)

  #lambdas = {}
  lambdas = {F: []}  # always F first ?
  try:
    for f in fs:
      for i in range(f[1]):
        deg = f[0].degree()
        if deg == 1:
          lam = F(-(f[0](x=0)))
          try:
            lambdas[F].append(lam)
          except:
            lambdas[F] = [lam]
        else:
          S = R.quotient(f[0], 'y')
          lambdas[S] = []
          lam = S(x)
          for d in range(deg):
            if d != 0:
              lam = power(lam, p)
            #lam = S(x^(p^d))
            lambdas[S].append(lam)
    return lambdas
  except Exception as e:
    # the right cpm will never get here ?
    print('???')
    print(e)
    exit(0)

# https://zhuanlan.zhihu.com/p/337122096
def jordanDiagon(m, p):  # default:right
  n = m.ncols()
  lambdas = getLambdas(m, p)

  if len(lambdas) > 2:
    raise NotImplementError("I don't know how to do that now ...")

  S = list(lambdas.keys())[-1]
  lams = []
  for Si in lambdas:
    lams += [S(x) for x in lambdas[Si]]
  lambdas = lams
  lambdas.sort()
  lams = Counter(lambdas)

  I = identity_matrix(S, n)
  Js = []
  evs = []  # eigenvectors
  for lam in lams.keys():
    numLam = lams[lam]
    m1 = m-lam*I
    numBlock = n - m1.rank()

    # get ri (rank is n for I)
    rs = [n]
    i = 1
    while True:
      ri = (m1^i).rank()
      if ri == rs[-1]:
        rs.append(ri)
        break
      rs.append(ri)
      i += 1

    # get orders
    jb = {}
    for i in range(len(rs))[1:-1]:
      tmp = rs[i-1] + rs[i+1] - 2*rs[i]
      if tmp != 0:
        jb[i] = tmp

    # there are k blocks with order d
    for di in range(len(jb.keys())):
      d = list(jb.keys())[di]
      for k in range(jb[d]):
        # for B
        ns = m1.right_kernel(basis='pivot')  # not work for reducible S ...
        if d==1:
          nb = ns.basis()
          evs.append(nb[di])
        else:  # TODO: no solution ???
          v0 = vector([0 for _ in range(n)])
          while True:
            ev0 = ns.random_element()
            if ev0==v0 or ev0 in evs:
              continue
            tmp = [ev0]
            try:
              for i in range(1, d):
                tmp.append(m1 \ vector(tmp[-1]))
                #print(tmp)
            except:
              continue
            break
          evs += tmp

        # for J
        Ji = diagonal_matrix(S, [lam for _ in range(d)])
        jpos = 0
        for j in range(d):
          if j != d-1:
            Ji[jpos+j, jpos+j+1] = 1
        Js.append(Ji)
        jpos += d

  # Jordan block -> Jordan matrix
  #J = block_diagonal_matrix(S, Js)  # TypeError: Not a scalar type.
  J = zero_matrix(S, n)
  pos = 0
  for Ji in Js:
    ni = Ji.ncols()
    for ri in range(ni):
      for ci in range(ni):
        tmp = Ji[ri, ci]
        if tmp != 0:
          J[pos+ri, pos+ci] = tmp
    pos += ni

  B = matrix(S, evs).transpose()
  Binv = B.inverse()

  return B, J, Binv

def randMp(p, n):
  while True:
    m = matrix(IntegerModRing(p), [[randrange(p) for _ in range(n)] for _ in range(n)])
    if m.det()!=0:
      return m

# MA p194
# companion matrix of a polynomial (eigen values == roots of cp)
def companMp(cp, p):
  F.<a> = GF(p)
  R.<x> = PolynomialRing(F)
  f = R(cp)
  n = f.degree()
  m = zero_matrix(F, n)
  for i in range(1, n):
    m[i, i-1] = 1
  for i in range(n):
    m[i, n-1] = -f[i]
  return m
```

# 参考

1. [GSLA] Introduction to Linear Algebra, Fifth Edition (2016), http://math.mit.edu/~gs/linearalgebra/
2. [Ber70] Berlekamp E R. Factoring polynomials over large finite fields[J]. Mathematics of computation, 1970, 24(111): 713-735.
3. [MW97] Menezes A J, Wu Y H. The discrete logarithm problem in GL (n, q)[J]. Ars Combinatoria, 1997, 47: 23-32.
4. [Wied14] Wiedermann J. Fast nondeterministic matrix multiplication via derandomization of Freivalds’ algorithm[C]//IFIP International Conference on Theoretical Computer Science. Springer, Berlin, Heidelberg, 2014: 123-135.
5. [MA] Horn R A, Johnson C R. Matrix analysis[M]. Cambridge university press, 2012.
