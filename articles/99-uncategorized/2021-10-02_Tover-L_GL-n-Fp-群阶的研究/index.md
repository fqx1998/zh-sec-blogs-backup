---
title: GL(n,Fp)群阶的研究
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/Order-GLnFp
published_at: '2021-10-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Crypto
- Math
summary: 填一下上一篇文章剩下的坑，讲一下模p矩阵群（其实就是GL(n,Fp)）的阶，当时做题的一些猜想和后来找到的证明.
license: 版权归原作者所有
content_hash: sha256:25aa0b1e6cfabba162dd74daacb763c2b429f6accf136d57f78ad80bddc73304
---

> **原文标题**：GL(n,Fp)群阶的研究
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/Order-GLnFp>
> **发布日期**：2021-10-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2024.12.30更新：[Wiki](https://zh.wikipedia.org/wiki/%E4%B8%80%E8%88%AC%E7%BA%BF%E6%80%A7%E7%BE%A4#%E5%9C%A8%E6%9C%89%E9%99%90%E5%9F%9F%E4%B8%8A)其实也有

![](./images/01.webp)

# 前言

上次在 [模n的Fibonacci的快速计算](https://tover.xyz/p/Fibonacci-series/) 里算出了二维的Fibonacci矩阵除了p=5p=5p=5的情况，阶是p2−1p^2-1p2−1；三维的"3-Fibonacci"矩阵在p=ep=ep=e（这是题目给的参数，不是自然常数）下的阶是e2−1e^2-1e2−1，但ppp是其他值是不一定是p2−1p^2-1p2−1。

赛后尝试了一下，用随机矩阵统计了一下，发现了一个神奇的规律：

| n | 阶（自乘多少次变III） |
| --- | --- |
| 2 | p(p−1)(p+1)p(p-1)(p+1)p(p−1)(p+1) |
| 3 | p(p−1)(p+1)(p2+p+1)p(p-1)(p+1)(p^2+p+1)p(p−1)(p+1)(p2+p+1) |
| 4 | p(p−1)(p+1)(p2+p+1)(p2+1)p(p-1)(p+1)(p^2+p+1)(p^2+1)p(p−1)(p+1)(p2+p+1)(p2+1) |
| 5 | p(p−1)(p+1)(p2+p+1)(p2+1)(p4+p3+p2+p+1)p(p-1)(p+1)(p^2+p+1)(p^2+1)(p^4+p^3+p^2+p+1)p(p−1)(p+1)(p2+p+1)(p2+1)(p4+p3+p2+p+1) |
| 6 | p(p−1)(p+1)(p2+p+1)(p2+1)(p4+p3+p2+p+1)(p2−p+1)p(p-1)(p+1)(p^2+p+1)(p^2+1)(p^4+p^3+p^2+p+1)(p^2-p+1)p(p−1)(p+1)(p2+p+1)(p2+1)(p4+p3+p2+p+1)(p2−p+1) |
| … | ... ......\ ...... ... |

可以看出ni+1n_{i+1}ni+1​项其实就是在nin_ini​项上乘上一个多项式，这些多项式可以组成一个数列，如果把这个数列记为PPP的话，就是：

| PiP_iPi​ | 值 |
| --- | --- |
| P0P_0P0​ | ppp ?? |
| P1P_1P1​ | (p−1)(p-1)(p−1) |
| P2P_2P2​ | (p+1)(p+1)(p+1) |
| P3P_3P3​ | (p2+p+1)(p^2+p+1)(p2+p+1) |
| P4P_4P4​ | (p2+1)(p^2+1)(p2+1) |
| P5P_5P5​ | (p4+p3+p2+p+1)(p^4+p^3+p^2+p+1)(p4+p3+p2+p+1) |
| P6P_6P6​ | (p2−p+1)(p^2-p+1)(p2−p+1) |
| … | ... ......\ ...... ... |

总结一下性质，以及这个数列是怎么生成的：

- P0=pP_0=pP0​=p 且 P1=p−1P_1=p-1P1​=p−1 ;
- 如果qqq是素数的话，有Pq=∑i=0q−1piP_q=\sum_{i=0}^{q-1}p^iPq​=∑i=0q−1​pi ;
- Pa2=pa∗b−1P1∗PaP_{a^2}=\frac{p^{a*b}-1}{P_1*P_a}Pa2​=P1​∗Pa​pa∗b−1​ ;
- Pa∗b=pa∗b−1P1∗Pa∗PbP_{a*b}=\frac{p^{a*b}-1}{P_1*P_a*P_b}Pa∗b​=P1​∗Pa​∗Pb​pa∗b−1​ , a≠ba \ne ba=b

所以如果MMM是一个n∗nn*nn∗n的非奇异矩阵（即行列式不为0）、ppp是奇素数的话，就（可能）会有：

Mn∗n∏i=0nPi=In∗n (mod p)M_{n*n}^{\prod_{i=0}^{n}P_i} = I_{n*n} \ (mod\ p)
Mn∗n∏i=0n​Pi​​=In∗n​ (mod p)

这个是当时的**猜想1**，附上一段验证的代码（其实猜的大部分是对的，但还是有些代码里没考虑到的小细节错了）：

```python
# Sage
var('x')
def getOrderX(n):
  P = [x, x-1]
  for i in range(2, n+1):
    if is_prime(i):
      P.append(sum([x^j for j in range(i)]))
    else:
      for j in range(2, i):  # brute
        if i%j==0:
          if j^2==i:
            P.append((x^i-1)/(P[1]*P[j]))
          else:
            P.append((x^i-1)/(P[1]*P[j]*P[i//j]))
          break
  return P

def getOrder(p, n):
  return int(product(getOrderX(n)).expand()(x=p))

def randMp(p, n):
  while True:
    mt = matrix(IntegerModRing(p), [[randrange(p) for _ in range(n)] for _ in range(n)])
    if mt.det()!=0:
      return mt

if __name__ == '__main__':
  fail = 0
  for i in range(10):
    n = randint(2, 100)
    while True:
      p = random_prime(100000)
      if p > 1: break
    I = identity_matrix(IntegerModRing(p), n)
    order = getOrder(p, n)
    yes = True
    for _ in range(10):
      m = randMp(p, n)
      if pow(m, order)==I:
        continue
      else:
        print('%s\t%s\tfail' % (p, n))
        print(pow(m, order))
        fail += 1
        yes = False
        break
    if yes:
      print('%s\t%s\tyes' % (p, n))
  print('------')
  print('done!')
  print('fail: %s' % fail)  # 0
```

捣鼓一下，其实还有另一个猜想：当时统计了一下，发现其实∏i=0nPi\prod_{i=0}^{n}P_i∏i=0n​Pi​是一个很松的界，实际测试（枚举小nnn和小ppp下的全部非奇异矩阵）的话是没有试过能到达这个阶的，而实际能达到的最大阶是：

∏d∣nϕd(p)=pn−1\prod_{d|n}\phi_d(p) = p^n-1
d∣n∏​ϕd​(p)=pn−1

记这个作**猜想2**吧（名字好像不重要：）

# 正文

上面说的其实是一个星期前的内容了，根据这几天搜集到的资料，发现其实有更多可以完善的地方，比如：

1. 上面说的“模p非奇异矩阵的群”其实就是在Fp\mathbb{F}_pFp​上的一般线性群（[general linear group](https://en.wikipedia.org/wiki/General_linear_group) over Fp\mathbb{F}_pFp​），通常记作GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)，其中nnn是方阵的维度，Fp\mathbb{F}_pFp​是指矩阵元素在域Fp\mathbb{F}_pFp​上（当然也可以在其他域上，不过就是另外的内容了）；
2. 上面说的数列PPP除了第0项其实是叫分圆多项式（[cyclotomic polynomial](https://en.wikipedia.org/wiki/Cyclotomic_polynomial)），通常把它的第iii项写作ϕi(p)\phi_i(p)ϕi​(p)，但那四点性质还是适用的；

网上拿“GL(n,p)”作关键字搜了一堆后，最终在[这里](https://mathoverflow.net/questions/109483/maximal-order-of-elements-in-gln-p)找到“简单”的证明，还有一篇论文[1]，然后有以下结论：

1. 猜想2是对的，而且论坛的回复里一句话就证了：

   ![](./images/02.webp)

   大概意思是，计算AAA的特征值时，∣A−λI∣|A-\lambda I|∣A−λI∣计算出来的多项式最多有nnn项，除去全零项的话即最多pn−1p^n-1pn−1种（然后后面怎么扯上GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)的还没搞懂，）
2. 根据[1]的Theorem1，

   ![](./images/03.webp)

   在Fp\mathbb{F}_pFp​上，其实就是m=1m=1m=1，即有：

   qn=LCM(p−1,p2−1,...,pn−1)q_n=LCM(p-1, p^2-1, ..., p^n-1)
   qn​=LCM(p−1,p2−1,...,pn−1)

   实际上可以把分圆多项式代进去化简，即：

   qn=LCM(∏d∣1ϕd(p),∏d∣2ϕd(p),...,∏d∣nϕd(p))=∏i=1nϕi(p)q_n = LCM(\prod_{d|1}\phi_d(p), \prod_{d|2}\phi_d(p), ...,\prod_{d|n}\phi_d(p) ) = \prod_{i=1}^{n}\phi_i(p)
   qn​=LCM(d∣1∏​ϕd​(p),d∣2∏​ϕd​(p),...,d∣n∏​ϕd​(p))=i=1∏n​ϕi​(p)

   在猜想1中，这一半是没问题的，有一个小细节问题是prp^rpr，论文的要求是pr≥n>pr−1p^r \ge n > p^{r-1}pr≥n>pr−1，而我的nnn是在`randint(2, 100)`中选的，ppp是在`random_prime(100000)`中选的，即大概率是p1≥n>p0p^1 \ge n > p^0p1≥n>p0，也即rrr大概率会是111

   另外扩展一下，符合GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)的元素个数，即元素在Fp\mathbb{F}_pFp​上的nnn维非奇异矩阵的个数是：

   ∏i=0n−1(pn−pi)=∏i=0n−1pi(pn−i−1)\prod_{i=0}^{n-1}(p^n-p^i) = \prod_{i=0}^{n-1}p^i(p^{n-i}-1)
   i=0∏n−1​(pn−pi)=i=0∏n−1​pi(pn−i−1)

   即其实上面的prqnp^rq_nprqn​包含了这个式子的所有因子

总结以上，**最后的结论是**：

设 ϕi\phi_iϕi​ 为分圆多项式的第iii项、GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)是域 Fp\mathbb{F}_pFp​上的一般线性群、A∈GLn(Fp)A \in GL_n(\mathbb{F}_p)A∈GLn​(Fp​)、III是GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)单位元，则有:

Apr∏i=1nϕi(p)≡I  (in GLn(Zp))A^{p^r\prod_{i=1}^{n}\phi_i(p)} \equiv I \ \ (in\ GL_n(\mathbb{Z}_p))
Apr∏i=1n​ϕi​(p)≡I  (in GLn​(Zp​))

其中pr≥n>pr−1p^r \ge n > p^{r-1}pr≥n>pr−1；实际上，GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)中元素的最大阶只能到：

∏d∣nϕd(p)=pn−1\prod_{d|n}\phi_d(p) = p^n-1
d∣n∏​ϕd​(p)=pn−1

# 总结

在翻资料的时候“好像”瞄到了有求GL(n,Fp)GL(n, \mathbb{F}_p)GL(n,Fp​)特征值然后分解的，看看能不能再水一篇（逃

当初线性代数没学好啊… …

当初抽象代数也没学好啊… …

# 参考

[1] Ivan Niven, Fermat theorem for matrices, Duke Math. J. 15 (1948), 823-826
