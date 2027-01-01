---
title: '[笔记] 黎明前的巧克力'
author: Mivik
blog_name: Mivik的小窝
blog_url: https://mivik.moe/
source_url: https://mivik.moe/2020/note/chocolate-before-dawn
published_at: '2020-12-24'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- OI
- 位运算
- FWT
summary: A strange place where Mivik resides.
license: 版权归原作者所有
content_hash: sha256:42c067be763b232155a5e820e24e90b4840250fd1187641f47b10d7e8433d6f9
---

> **原文标题**：[笔记] 黎明前的巧克力
> **作者 / 博客**：Mivik（[Mivik的小窝](https://mivik.moe/)）
> **原文链接**：<https://mivik.moe/2020/note/chocolate-before-dawn>
> **发布日期**：2020-12-24 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2020-12-24发表2026-03-26更新[编程](/categories/%E7%BC%96%E7%A8%8B/) / [OI](/categories/%E7%BC%96%E7%A8%8B/OI/) / [笔记](/categories/%E7%BC%96%E7%A8%8B/OI/%E7%AC%94%E8%AE%B0/)4 分钟读完 (大约639个字)

> 给定 $n$ 个数 $a_i$，求把 $n$ 个数分为三个集合，且前两个集合异或值相同的方案数。集合可区分而集合内的元素不可区分。
>
> $1\le a_i,n\le 10^6$

[题目链接](https://uoj.ac/problem/310)

---

## 思路

首先可以 dp，$f_{i,j}$ 为考虑了前 $i$ 个数，且前两个集合异或值为 $j$ 的方案数：
$$
f_{i,j}=f_{i-1,j}+2f_{i-1,j\otimes a_i}
$$
貌似没法优化了？我们把它写成 FWT 的形式：

$$
\begin{aligned}
c_i&=1+2x^{a_i}\\
F_i&=F_{i-1}\otimes c_i
\end{aligned}
$$

中间那个 $\otimes$ 是异或 FWT。注意到我们 $c_i$ 的项数很少，我们把 $c_i$ 的 FWT 拆开。首先异或 FWT 的意义是：

$$
\operatorname{FWT}(a)_i=\sum_j a_j\cdot (-1)^{|i\&j|}
$$

我们发现由于 0 与任何数位与都是 0，所以 $\operatorname{FWT}(c_i)$ 首先每一项都有个 1，然后 2 的符号就是任意了。所以我们知道 $\operatorname{FWT}(c_i)$ 仅由 -1 和 3 组成。那么也就是说我们现在在算很多个这样数组的点积，于是考虑统计 -1 和 3 的个数。我们现在考虑 $i$ 这一位的 -1 和 3 的个数（$\operatorname{FWT}(a_{?,i})$）。记这一位所有数和为 $sum_i$，我们注意到，$3cnt_{i,3}-cnt_{i,-1}=sum$，$cnt_{i,-1}=n-cnt_{i,3}$，所以只要知道 $sum_i$ 就可以算 $cnt_{i,3}$ 和 $cnt_{i,-1}$。于是有：

$$
\begin{aligned}
sum_i&=\sum_j\operatorname{FWT}(c_j)_i\\
&=\sum_j1+2\cdot (-1)^{|i\&a_j|}
\end{aligned}
$$

欸我们一看！右边那个东西可以统一用一遍 FWT 弄出来。没了。

## 代码

```cpp
// Mivik 2020.12.24
#include <mivik.h>

MI cin;

const int nmax = 1048576;
const int mod = 998244353;

int n, p3[nmax], c[nmax];
inline int pro(int x) { return x >= mod? x - mod: x; }
inline int per(int x) { return x < 0? x + mod: x; }
inline int n1(int v, int p) { return (p & 1)? per(-v): v; }
inline int div2(int x) { return ((x & 1)? x + mod: x) >> 1; }
inline int round_up(int x) { return 1 << (32 - __builtin_clz(x)); }
template<bool rev>
inline void fwt(int *v, int len) {
	for (int i = 1, q = 2; i < len; q = (i = q) << 1)
	for (int j = 0; j < len; j += q)
	for (int k = 0; k < i; ++k) {
		const int x(v[j | k]), y(v[i | j | k]);
		v[j | k] = pro(x + y);
		v[i | j | k] = per(x - y);
		if (rev) {
			v[j | k] = div2(v[j | k]);
			v[i | j | k] = div2(v[i | j | k]);
		}
	}
}
int main() {
	cin > n; int lim = 0;
	for (int i = p3[0] = 1; i <= n; ++i) {
		p3[i] = pro(p3[i - 1] + pro(p3[i - 1] << 1));
		const int x(R); c[x] += 2;
		if (x > lim) lim = x;
	}
	lim = round_up(lim);
	fwt<0>(c, lim);
	for (int i = 0; i < lim; ++i) {
		const int sum(pro(n + c[i]));
		const int c3(pro(sum + n) >> 2), cn1(n - c3);
		c[i] = n1(p3[c3], cn1);
	}
	fwt<1>(c, lim);
	cout < per(c[0] - 1) < endl;
}
```

[笔记] 黎明前的巧克力

<https://mivik.moe/2020/note/chocolate-before-dawn/>

###### 作者

Mivik

###### 发布于

2020-12-24

###### 更新于

2026-03-26

###### 许可协议

#[OI](/tags/OI/)[位运算](/tags/%E4%BD%8D%E8%BF%90%E7%AE%97/)[FWT](/tags/FWT/)
