---
title: 狄利克雷卷积
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/1eda20dd
published_at: '2021-09-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 数论
summary: '狄利克雷卷积 定义 定义在数论函数$\mathbb Z_+\rightarrow\mathbb C$间的一种二元运算，可这样定义: $$ \begin{align*} (fg)(n)=\sum_{xy=n}f(x)g(y)
  \end{align} $$ 也可写作 $$ \begin{align*} (fg)(n)=\s...'
license: 版权归原作者所有
content_hash: sha256:290a79bfadd5322576e34362ac13ea523fe07f0bc27c9b9e54c02eb4afbad8cd
---

> **原文标题**：狄利克雷卷积
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/1eda20dd>
> **发布日期**：2021-09-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

狄利克雷卷积

## 定义

定义在数论函数间的一种二元运算，可这样定义:
$$
\begin{align*}
(f*g)(n)=\sum_{xy=n}f(x)g(y)**
**\end{align*}
$$
也可写作
$$
\begin{align*}
(f*g)(n)=\sum_{d|n}f(d)g(\frac n d);**
**\end{align*}
$$

## 补充

这里定义一些数论函数的符号

单位函数

幂函数,当时为恒等函数，当时为常数函数

除数函数,当 时为因数和函数,时为因数个数函数

数函数

[欧拉函数](https://blog.stevelbr.top/Algorithms/59.html)

如上的函数都是积性函数，即满足,且若互质，则有,其中前两个还是完全积性函数，即不需满足互质的条件也符合等式。

## 性质1

积性函数的狄利克雷卷积有一个重要的性质。

> 若是积性函数，则也是积性函数。

## 数论函数之间的关系

### 1.除数函数和幂函数

由定义，可以得到

所以，

即$$

### 2.欧拉函数和恒等函数

由上文的结论，可得到

，当时（为质数），有：

所以$$。

现在令，它可以分成,根据前文关于积性函数的定义，必然有$$。即：

## 其他性质

这时狄利克雷卷积的**交换律**.

> 证明:

同理，交换u,x,y，可得
$$
\begin{align*}
&=\sum_{xy=n}\sum_{uv=y}f(x)g(u)h(v)
&=\sum_{xy=n}f(x)\cdot(g*h)(y)**
**&=(f*(g*h))*n**
**\end{align*}
$$

得证.

这是狄利克雷卷积的**分配律**
