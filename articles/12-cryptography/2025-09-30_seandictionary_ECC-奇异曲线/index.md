---
title: ECC-奇异曲线
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/ecc-qi-yi-qu-xian
published_at: '2025-09-30'
archived_at: '2026-12-29'
category: 12-cryptography
tags:
- Crypto
- ECC
summary: 在几何中，对于一条曲线如果他是奇异的，那么该曲线 至少 有一个 奇异点 满足该点处的 偏导数同时为零 （该点处切线不定）。若一个曲线存在奇异点那么这个曲线一定是奇异曲线。 在ECC中对于常见的 Weierstrass 曲线可以用判别式判定该曲线是否奇异
  $$ \Delta= 16 4a^3+27b^2 $$ 当判别式为
license: 版权归原作者所有
content_hash: sha256:68700f04fed8d507e52b02ebee0f88ba15539e2fb42a87cb1cda070ece2578c6
---

> **原文标题**：ECC-奇异曲线
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/ecc-qi-yi-qu-xian>
> **发布日期**：2025-09-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在几何中，对于一条曲线如果他是奇异的，那么该曲线**至少**有一个**奇异点**满足该点处的**偏导数同时为零**（该点处切线不定）。若一个曲线存在奇异点那么这个曲线一定是奇异曲线。

在ECC中对于常见的 Weierstrass 曲线可以用判别式判定该曲线是否奇异

Δ=−16(4a3+27b2)\Delta=-16(4a^3+27b^2)Δ=−16(4a3+27b2)

当判别式为0时，该曲线为奇异曲线。当判别式不为0时，该曲线为非奇异曲线。奇异曲线在ECC中是应该绝对不允许使用的。下属奇异曲线均指椭圆曲线中的奇异曲线。

对于奇异曲线，有两种类型分别是**尖点曲线**和**自交点曲线**。有这样的判断方式

对 x3+ax+bx^3+ax+bx3+ax+b 进行因式分解，若有一个三重根则为尖点曲线，若有一个二重根则为自交点曲线。

## 尖点曲线

y2=x3y^2=x^3y2=x3

该曲线就是尖点曲线，可以注意到这个曲线在原点处有一个奇异点，也可以称之为**尖点***cusp*

![](./images/01.webp)

将原式转化为参数方程，并令P=(t12,t13),Q=(t22,t23)P=(t_1^2,t_1^3),Q=(t_2^2,t_2^3)P=(t12​,t13​),Q=(t22​,t23​)利用椭圆曲线上的加法原理得到(P+Q).x=k2−t12−t22(P+Q).x=k^2-t_1^2-t_2^2(P+Q).x=k2−t12​−t22​带入曲线方程化简得到(P+Q).x=t12t22t1+t22(P+Q).x=\frac{t_1^2t_2^2}{{t_1+t_2}^2}(P+Q).x=t1​+t2​2t12​t22​​，于是就能得到点加运算后的值P+Q=R=(t1t2t1+t22,t1t2t1+t23)P+Q=R=(\frac{t_1t_2}{t_1+t_2}^2,\frac{t_1t_2}{t_1+t_2}^3)P+Q=R=(t1​+t2​t1​t2​​2,t1​+t2​t1​t2​​3)，于是就可以构造处这样的映射关系f(x,y)→xyf(x,y)\to \frac{x}{y}f(x,y)→yx​将原曲线上的加法运算同构映射到整数上的加法运算，有如下的特性

f(P+Q)=f(P)+f(Q)f(xP)=xf(P)\begin{aligned} &f(P+Q)=f(P)+f(Q)\\ &f(xP)=xf(P) \end{aligned}​f(P+Q)=f(P)+f(Q)f(xP)=xf(P)​

于是就可以将困难的ECDLP问题转化到有限域上的乘法问题，就能快速解决了。

## 自交点曲线

y2=x3−3x+2y^2=x^3-3x+2y2=x3−3x+2

该曲线就是自交点曲线，可以注意到这个曲线在(1,0)处有一个奇异点，也可以称之为**自交点***node*

![](./images/02.webp)

和尖点曲线一样，我们试图对自交点曲线进行类似的同构映射以便将ECDLP转化。

首先可以通过图像的平移，将曲线y2=x3+ax+b=(x+m)2(x+n)y^2=x^3+ax+b=(x+m)^2(x+n)y2=x3+ax+b=(x+m)2(x+n)平移到自交点为原点处，同时受限于自交点自身的性质，所以此时的曲线方程一定是形如y2=x3+Ax2y^2=x^3+Ax^2y2=x3+Ax2，容易得到A=n−mA=n-mA=n−m，然后考虑一条过奇异点的直线y=kxy=kxy=kx，于是就可以利用k写出曲线的参数方程

{y=kxy2=x3+Ax2⇒x=A−k2\left\{\begin{aligned} &y=kx\\ &y^2=x^3+Ax^2 \end{aligned}\right. \Rightarrow x=A-k^2{​y=kxy2=x3+Ax2​⇒x=A−k2

得到奇异点处的两条切线斜率为±A\pm \sqrt{A}±A​，然后构造这样的映射关系，将椭圆曲线上的加法运算同构映射到整数上的幂运算。

f(x,y)→y−A(x+m)y+A(x+m)f(x,y)\to \frac{y-\sqrt{A}(x+m)}{y+\sqrt{A}(x+m)}f(x,y)→y+A​(x+m)y−A​(x+m)​

该映射满足以下关系

f(P+Q)=f(P)⋅f(Q)f(xP)=f(P)x\begin{aligned} &f(P+Q)=f(P)\cdot f(Q)\\ &f(xP)={f(P)}^x \end{aligned}​f(P+Q)=f(P)⋅f(Q)f(xP)=f(P)x​

最终将ECDLP问题转化为DLP问题
