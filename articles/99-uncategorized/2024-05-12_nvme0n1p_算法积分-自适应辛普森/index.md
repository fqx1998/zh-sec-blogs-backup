---
title: 算法积分——自适应辛普森
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/algo-adaptive-simpson
published_at: '2024-05-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 技术
- 算法
- 题解
summary: 未曾设想的算法相关内容
license: 版权归原作者所有
content_hash: sha256:2fce93085605a1b6b9925fc43cbd8c693b6755c4f5df401d7bcd050704484e2b
---

> **原文标题**：算法积分——自适应辛普森
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/algo-adaptive-simpson>
> **发布日期**：2024-05-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

手算是积分的最好办法。但是电脑不能手算！
对于离散的函数，可以直接累加输出量 * dt来完成。

```c++
double f(double x){
	return //...
}
double dt = 1e-5;
double calc(double l,double r){
	double ans = 0.0;
	for(auto i=l;i<=r;i+=dt){
		ans += f(i)*dt;
	}
	return ans;
}

```

但是对于连续的函数，这种方法显然是不可行的。
于是考虑其他办法：

所以我们现在只需要考虑如何把函数分成多个二次函数即可。
那么怎么拟合呢？

对整段，左半部分和右半部分用二次函数积分公式计算，结果记作，如果则认为这一段是与二次函数相似。

```c++
#define mid ((l+r)/2)
double f(double x){
	return //...
}
double simpson(double l,double r){
	return (r-l)*(f(l)+f(r)+4*mid)/6;
}
double asr(double l,double r,double eps,double A){
	double L = simpson(l,mid),R = simpson(mid,r);
	if(fabs(L+R-A)<=15 * eps) return L + R + (L + R - A )/ 15;
	return asr(l,mid,eps/2,L)+asr(mid,r,eps/2,R)
}
int main(){
	return asr(l,r,1e-15,simpson(l,r));
}
```

例题

- P4525 【模板】自适应辛普森法 1
- P4526 【模板】自适应辛普森法 2

当然除了拟合成二次函数，一次函数/三次函数也是可行的。当然那就是其他的算法了。
