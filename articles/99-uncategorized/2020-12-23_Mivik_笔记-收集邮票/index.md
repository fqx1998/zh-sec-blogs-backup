---
title: '[笔记] 收集邮票'
author: Mivik
blog_name: Mivik的小窝
blog_url: https://mivik.moe/
source_url: https://mivik.moe/2020/note/collecting-stamps
published_at: '2020-12-23'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- OI
- 生成函数
- 概率
- 期望
summary: A strange place where Mivik resides.
license: 版权归原作者所有
content_hash: sha256:04ba44098a4a0812e841b4116fe1f02c9eabc17f3d810a6209274b1386560204
---

> **原文标题**：[笔记] 收集邮票
> **作者 / 博客**：Mivik（[Mivik的小窝](https://mivik.moe/)）
> **原文链接**：<https://mivik.moe/2020/note/collecting-stamps>
> **发布日期**：2020-12-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2020-12-23发表2026-03-26更新[编程](/categories/%E7%BC%96%E7%A8%8B/) / [OI](/categories/%E7%BC%96%E7%A8%8B/OI/) / [笔记](/categories/%E7%BC%96%E7%A8%8B/OI/%E7%AC%94%E8%AE%B0/)3 分钟读完 (大约417个字)

> 有 $n$ 种邮票，第 $i$ 轮会花费 $i$ 的代价随机得到一种，问收集完全部邮票的期望代价。
>
> $1\le n\le 10000$

[题目链接](https://www.luogu.com.cn/problem/P4550)

---

## 思路

弱鸡概率蓝题我都要推好一会儿，干

首先你考虑你已经有 $i$ 种邮票，收集到一种新的邮票花费的代价：

$$
w_i=\frac{(g_i+1+g_i+s)s}2
$$

$g_i$ 是指你在此之前买了多少邮票，这个很好算；$s$ 是你收集到这种新邮票买了多少次。然后我们有：

$$
\begin{aligned}
E(w_i)&=E\left(\frac{(2g_i+s+1)s}2\right)\\
&=\frac{2E(g_i)+1}2E(s)+\frac{E(s^2)}2
\end{aligned}
$$

注意期望的平方不等于平方的期望。注意到这个 $s$ 遵从 $p=\frac{n-i}n$ 的几何分布，于是我们现在就是要求几何分布的期望和平方的期望。期望众所周知是 $\frac1p$，那平方的期望是？

我们写出几何分布的概率生成函数：

$$
\begin{aligned}
F(x)&=\sum_{i=1}^\infty(1-p)^{i-1}px^i\\
&=\frac{px}{px-x+1}
\end{aligned}
$$

然后验算一下是对的，因为 $F(1)=1$。然后我们知道平方的期望就等于：

$$
\begin{aligned}
&\left((F'(x)\cdot x)'\cdot x\right)(1)\\
=&\left(\left(\frac{px}{(px-x+1)^2}\right)'\cdot x\right)(1)\\
=&\left(\frac{px(px-2x(p-1)-x+1)}{(px-x+1)^3}\right)(1)\\
=&\frac{2-p}{p^2}
\end{aligned}
$$

（草）

然后直接爆算，完事。

## 代码

```cpp
// Mivik 2020.12.23
#include <mivik.h>

#include <iomanip>

MI cin;

int n;
int main() {
	cin > n;
	double f = 0, g = 0;
	for (int i = 0; i < n; ++i) {
		const double p((double)(n - i) / n);
		f += ((g * 2 + 1) / p + (2 - p) / (p * p)) / 2;
		g += 1. / p;
	}
	cout < std::fixed < std::setprecision(2) < f < endl;
}
```

[笔记] 收集邮票

<https://mivik.moe/2020/note/collecting-stamps/>

###### 作者

Mivik

###### 发布于

2020-12-23

###### 更新于

2026-03-26

###### 许可协议

#[OI](/tags/OI/)[生成函数](/tags/%E7%94%9F%E6%88%90%E5%87%BD%E6%95%B0/)[概率](/tags/%E6%A6%82%E7%8E%87/)[期望](/tags/%E6%9C%9F%E6%9C%9B/)
