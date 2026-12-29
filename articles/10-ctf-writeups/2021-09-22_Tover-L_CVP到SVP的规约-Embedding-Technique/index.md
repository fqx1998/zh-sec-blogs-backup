---
title: CVP到SVP的规约（Embedding Technique）
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/CVP-to-SVP
published_at: '2021-09-22'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
- Math
summary: 用解SVP的方法解CVP问题.
license: 版权归原作者所有
content_hash: sha256:a551506093c6eb6e54cb2f07f4c2e4089369f8ce59d6ecd7ba62c7a060b84e26
---

> **原文标题**：CVP到SVP的规约（Embedding Technique）
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/CVP-to-SVP>
> **发布日期**：2021-09-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

上次在[用格解LWE——笔记](https://tover.xyz/2021/09/14/lattices-LWE/)里讲了一种用"Babai’s Nearest Plane Algorithm"解SVP的方法/代码，这次发现了一种用"Embedding Technique"解的，即构造一个Embedding Lattice，然后解SVP。

这个方法是前几天在[[1]](https://eprint.iacr.org/2011/139.pdf)里看到的，然后里面引的是[[2]](http://shelf2.library.cmu.edu/Tech/13765828.pdf)（但我没看懂这篇。。）

[1] Liu M, Wang X, Xu G, et al. Shortest Lattice Vectors in the Presence of Gaps[J]. IACR Cryptol. ePrint Arch., 2011, 2011: 139.

[2] R.Kannan, Minkowski’s convex body theorem and integer programming. Mathematics of Operations Research,
12(3)(1987), pp.415-440.

# 正文

假设现在要解的问题是：

Ax+e=bAx+e = b
Ax+e=b

AAA是矩阵，x,e,bx, e, bx,e,b是向量，其实跟LWE类似；e是很短的向量，即e中每个元素都很小；现知道A和b，要求x、e，那么可以构造一个块矩阵：

L=[Ab0β]L = \begin{bmatrix} A & b \\ 0 & \beta \\ \end{bmatrix}
L=[A0​bβ​]

其中β\betaβ是参数（个人感觉取个e中元素的平均值应该可以？）；然后CVP的问题就可以转换为：

[Ab0β][−x1]=[b−Axβ]=[eβ]\begin{bmatrix} A & b \\ 0 & \beta \\ \end{bmatrix}
\begin{bmatrix} -x \\ 1 \\ \end{bmatrix}
=
\begin{bmatrix} b-Ax \\ \beta \\ \end{bmatrix}
=
\begin{bmatrix} e \\ \beta \\ \end{bmatrix}
[A0​bβ​][−x1​]=[b−Axβ​]=[eβ​]

所以当(e,β)T(e, \beta)^T(e,β)T很短的话，(e,β)T(e, \beta)^T(e,β)T就大概率是LLL中的一个最短向量；参考代码：

```python
# Sage
DEBUG = False
# 200->30s ; 300->1m ; 500->3m ; 1000->20m
n = 10
p = 3
q = 2^20

def errorV():
  return vector(ZZ, [1 - randrange(3) for _ in range(n)])

def smallV():
  return vector(ZZ, [p//2 - randrange(p) for _ in range(n)])

def largeV():
  return vector(ZZ, [q//2 - randrange(q) for _ in range(n)])

def largeM():
  return matrix(ZZ, [[q//2 - randrange(q) for _ in range(n)] for _ in range(n)])

A = largeM()
e = errorV()
x = smallV()
b = x*A+e

if DEBUG:
  print('A = \n%s' % A)
  print('x = %s' % x)
  print('b = %s' % b)
print('e = %s' % e)

z = matrix(ZZ, [0 for _ in range(n)]).transpose()
beta = matrix(ZZ, [1])
T = block_matrix([[A, z], [matrix(b), beta]])
if DEBUG:
  print('T = \n%s' % T)

print('-----')
L = T.LLL()
print(L[0])
print(L[0][:n] == e)
```

上面是方阵版本的，其实m∗nm*nm∗n的也可以做，改了一下代码：

```python
# Sage
DEBUG = False
m = 44
n = 55
p = 2^5
q = 2^10

def errorV():
  return vector(ZZ, [1 - randrange(3) for _ in range(n)])

def vecM():
  return vector(ZZ, [p//2 - randrange(p) for _ in range(m)])

def vecN():
  return vector(ZZ, [p//2 - randrange(p) for _ in range(n)])

def matrixMn():
  mt = matrix(ZZ, [[q//2 - randrange(q) for _ in range(n)] for _ in range(m)])
  return mt

A = matrixMn()
e = errorV()
x = vecM()
b = x*A+e

if DEBUG:
  print('A = \n%s' % A)
  print('x = %s' % x)
  print('b = %s' % b)
print('e = %s' % e)

z = matrix(ZZ, [0 for _ in range(m)]).transpose()
beta = matrix(ZZ, [1])
T = block_matrix([[A, z], [matrix(b), beta]])
if DEBUG:
  print('T = \n%s' % T)

print('-----')
L = T.LLL()
print(L[0])
print(L[0][:n] == e)
```

# 结语

实测如果AAA是随机的格（mod q）的话，维度nnn是1000能解（没测上限），但是nnn越大的话耗时会越长（1000的话用了20分钟）

但很遗憾NNN很大（100好像就不行了）的话对NTRU的格没啥作用，估计和NTRU格的gap在λ0\lambda_0λ0​到λN\lambda_NλN​很小有关？（PS：NTRU的格维度是2N2N2N）
