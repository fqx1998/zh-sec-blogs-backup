---
title: 蒙日圆定理及其扩展
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2018/a8b803bd
published_at: '2018-11-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习
- 数学
summary: 蒙日圆定理 法国数学家加斯帕尔·蒙日发现：与椭圆x2a2+y2b2=1{\frac{x^{2}}{a^{2}}}+{\frac{y^{2}}{b^{2}}}=1a2x2​+b2y2​=1相切的两条垂直切线的交点的轨迹方程是x2+y2=a2+b2x^{2}+y^{2}=a^{2}+b^{2}x2+y2=a2+b2。这一结...
license: 版权归原作者所有
content_hash: sha256:4ff2d76d8f64fc0e9630d83e5846d7d4072b68256abfb0a4e63bcebd426b57e1
---

> **原文标题**：蒙日圆定理及其扩展
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2018/a8b803bd>
> **发布日期**：2018-11-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 蒙日圆定理

法国数学家加斯帕尔·蒙日发现：与椭圆x2a2+y2b2=1{\frac{x^{2}}{a^{2}}}+{\frac{y^{2}}{b^{2}}}=1a2x2​+b2y2​=1相切的两条垂直切线的交点的轨迹方程是x2+y2=a2+b2x^{2}+y^{2}=a^{2}+b^{2}x2+y2=a2+b2。这一结论被称为蒙日圆。

## 蒙日圆定理的证明

设F1,F2{F_{1},F_{2}}F1​,F2​分别为椭圆的左右焦点，焦距为c{c}c。

设点M,N{M,N}M,N分别为点F1{F_{1}}F1​关于PA{PA}PA,F2{F_{2}}F2​关于PB{PB}PB的对称点。

由椭圆的光学性质知F2{F_{2}}F2​，A{A}A，M{M}M及F1{F_{1}}F1​，B{B}B，N{N}N分别三点共线，由椭圆定义有MF2=NF1=2a{MF_{2}=NF_{1}=2a}MF2​=NF1​=2a。

设F1M{F_{1}M}F1​M交直线PA{PA}PA于点Q{Q}Q，F2N{F_{2}N}F2​N交直线PB{PB}PB于点S{S}S，分别延长MF1{MF_{1}}MF1​，NF2{NF_{2}}NF2​交于点R{R}R，则OQ=12MF2=12NF1=OS=a{OQ={\frac {1}{2}}MF_{2}={\frac {1}{2}}NF_{1}=OS=a}OQ=21​MF2​=21​NF1​=OS=a，OR=12F1F2=c{OR={\frac {1}{2}}F_{1}F_{2}=c}OR=21​F1​F2​=c。

在矩形PQRS{PQRS}PQRS中，由平面几何知识易知OP2+OR2=OQ2+OS2{OP^{2}+OR^{2}=OQ^{2}+OS^{2}}OP2+OR2=OQ2+OS2，

于是OP2=OQ2+OS2−OR2=a2+b2{OP^{2}=OQ^{2}+OS^{2}-OR^{2}=a^{2}+b^{2}}OP2=OQ2+OS2−OR2=a2+b2。

如下图。

![](./images/01.svg)

## 蒙日圆定理的扩展

### 双曲线中的蒙日圆

与椭圆x2a2−y2b2=1{\frac{x^{2}}{a^{2}}}-{\frac{y^{2}}{b^{2}}}=1a2x2​−b2y2​=1相切的两条垂直切线的交点的轨迹方程是x2+y2=a2−b2x^{2}+y^{2}=a^{2}-b^{2}x2+y2=a2−b2。

证明略。

### 抛物线中的蒙日圆

与抛物线y2=2px(p>0){y^{2}=2px(p>0)}y2=2px(p>0)相切的两条垂直切线的交点的轨迹方程是x=−p2{x=-{\frac {p}{2}}}x=−2p​(可以看成是半径无穷大的圆)。

![](./images/02.svg)

**这一性质有另一个相关结论：**

#### 阿基米德三角形

过任意抛物线焦点FFF作抛物线的弦，与抛物线交于A,BA,BA,B两点，分别过A,BA,BA,B两点做抛物线的切线l1,l2l_1,l_2l1​,l2​相交于PPP点。那么△PAB△PAB△PAB称作阿基米德三角形。

该三角形满足以下特性：

1. PPP点必在抛物线的准线上
2. △PAB△PAB△PAB为直角三角形，且∠P∠P∠P为直角
3. PF⊥ABPF⊥ABPF⊥AB(即符合射影定理)

#### 阿基米德三角形对圆锥曲线的扩展

1. 过某一焦点FFF做弦与圆锥曲线交于A,BA,BA,B两点，分别过A,BA,BA,B两点做圆锥曲线的切线l1,l2l_1,l_2l1​,l2​相交于PPP点。那么，PPP必在该焦点所对应的准线x=±a2cx=\pm\frac{a^2}{c}x=±ca2​上。
2. 过某准线与xxx轴的交点QQQ做弦与曲线交于A,BA,BA,B两点，分别过A,BA,BA,B两点做圆锥曲线的切线l1,l2l_1,l_2l1​,l2​相交于PPP点。那么，PPP必在一条垂直于xxx轴的直线上，且该直线过对应的焦点F=(c,0)F=(c,0)F=(c,0)。
