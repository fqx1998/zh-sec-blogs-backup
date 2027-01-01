---
title: '[题解] [Mivik Round nurture] Look At The Sky'
author: Mivik
blog_name: Mivik的小窝
blog_url: https://mivik.moe/
source_url: https://mivik.moe/2021/solution/mivik-round-nurture-look-at-the-sky
published_at: '2021-01-10'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- OI
- NTT
- 多项式
- 组合数学
- 题解
- 斯特林数
summary: A strange place where Mivik resides.
license: 版权归原作者所有
content_hash: sha256:94544944369818a3ec7ca02ecdb413b7f645f14c262b610369e9c251d040aa92
---

> **原文标题**：[题解] [Mivik Round nurture] Look At The Sky
> **作者 / 博客**：Mivik（[Mivik的小窝](https://mivik.moe/)）
> **原文链接**：<https://mivik.moe/2021/solution/mivik-round-nurture-look-at-the-sky>
> **发布日期**：2021-01-10 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2021-01-10发表2026-03-26更新[编程](/categories/%E7%BC%96%E7%A8%8B/) / [OI](/categories/%E7%BC%96%E7%A8%8B/OI/) / [题解](/categories/%E7%BC%96%E7%A8%8B/OI/%E9%A2%98%E8%A7%A3/)4 分钟读完 (大约572个字)

> 记一张无向图的连通块集合 $f(G)$ 为这张图所有极大连通块的大小形成的任意顺序的序列，要求对所有 $k\in [0,K]$ 求：
>
> $$
> \sum_{G\in S(n)}\frac{\sum_{i=1}^{|f(G)|}{f(G)_i^k}}{\left(\sum_{i=1}^{|f(G)|}f(G)_i\right)^k}
> $$
>
> $S(n)$ 为所有大小为 $n$ 的无向图形成的集合。答案对 $998244353$ 取模。
>
> $1\le n\le 2\cdot 10^5$，$0\le K\le 5000$

[题目链接](https://www.luogu.com.cn/problem/P7265)

---

## 思路

### Subtask 1

显然输出 $(K+1)$ 行 `1` 即可。

### Subtask 2

发现答案就是 $\frac{1^k+1^k}{2^k}+\frac{2^k}{2^k}=2^{1-k}+1$，直接计算即可。

### Subtask 3

观察到分母恒为 $n^k$，那么就变成了问所有 $n$ 个点的无向图的连通块大小的 $k$ 次方之和。这个是很显然的。首先我们设 $n$ 个点无向图的个数的 EGF 为 $H(x)$，显然有：

$$
H(x)=\sum_{i=0}^\infty\frac{2^\binom i2}{i!}x^i
$$

设 $n$ 个点无向连通图的个数的 EGF 为 $G(x)$。由于无向图是由多个无向连通图形成的连通块组合形成的，那么根据 EGF 的组合意义我们得到：

$$
\begin{aligned}
H(x)&=\sum_{i=0}^\infty \frac{G^i(x)}{i!}\\
&=e^{G(x)}
\end{aligned}
$$

于是有 $G(x)=\ln H(x)$。然后我们来考虑答案。对于一个 $k$ 来讲，我们枚举连通块的大小及其贡献，得到：

$$
ans_k=\frac1{n^k}\sum_{i=1}^ni^k\binom niG_iH_{n-i}
$$

我们设 $G_i H_{n-i}$ 为 $F_i$，那么有：

$$
\begin{aligned}
ans_k&=\frac1{n^k}\sum_{i=1}^ni^k\binom niF_i\\
&=\frac{n!}{n^k}\sum_{i=1}^n\frac{F_i}{i!(n-i)!}i^k\\
&=\frac{n!}{n^k}\sum_{i=1}^n\frac{F_i}{i!(n-i)!}\sum_{j=0}^k\begin{Bmatrix}k\\j\end{Bmatrix}i^{\underline{j}}\\
&=\frac{n!}{n^k}\sum_{j=0}^k\begin{Bmatrix}k\\j\end{Bmatrix}\sum_{i=j}^n\frac{F_i}{(n-i)!(i-j)!}
\end{aligned}
$$

后面那个东西下标反转后很明显可以卷积，那么就 $O(n\log n+k^2)$ 解决了。

此外这道题实际上可以做 $1\le K\le 2\cdot 10^5$。这里是 [加强版](https://www.luogu.com.cn/problem/U148588) 和 [题解](https://mivik.gitee.io/2021/solution/mivik-round-nurture-look-at-the-sky-ex/)。

## 代码

[mivik.h](https://mivik.gitee.io/mivik.h)

[代码](https://paste.ubuntu.com/p/ftMcytXd59/)

[题解] [Mivik Round nurture] Look At The Sky

<https://mivik.moe/2021/solution/mivik-round-nurture-look-at-the-sky/>

###### 作者

Mivik

###### 发布于

2021-01-10

###### 更新于

2026-03-26

###### 许可协议

#[OI](/tags/OI/)[NTT](/tags/NTT/)[多项式](/tags/%E5%A4%9A%E9%A1%B9%E5%BC%8F/)[组合数学](/tags/%E7%BB%84%E5%90%88%E6%95%B0%E5%AD%A6/)[题解](/tags/%E9%A2%98%E8%A7%A3/)[斯特林数](/tags/%E6%96%AF%E7%89%B9%E6%9E%97%E6%95%B0/)
