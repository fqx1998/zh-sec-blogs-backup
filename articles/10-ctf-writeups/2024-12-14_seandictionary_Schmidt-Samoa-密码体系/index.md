---
title: Schmidt-Samoa 密码体系
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/schmidt-samoa-mi-ma-ti-xi
published_at: '2024-12-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
summary: 原理 随机生成两个素数，$p$ , $q$ 令$N = p^2\cdot q$，$e=N$ 类似RSA 有$Public\ Key= e,N $ 计算$d=N^{ 1}\ mod\ \varphi pq $ 有$Private\
  Key= d,N $ 加密和解密 加密：$c=m^N\ mod\ N$ 解密：$m=c^d
license: 版权归原作者所有
content_hash: sha256:23dec272768b2714852b7e9ac2123296f08803e9ec20578853bece9555eda2eb
---

> **原文标题**：Schmidt-Samoa 密码体系
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/schmidt-samoa-mi-ma-ti-xi>
> **发布日期**：2024-12-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 原理

随机生成两个素数，ppp , qqq

令N=p2⋅qN = p^2\cdot qN=p2⋅q，e=Ne=Ne=N

类似RSA

有Public Key=(e,N)Public\ Key=(e,N)Public Key=(e,N)

计算d=N−1 mod φ(pq)d=N^{-1}\ mod\ \varphi (pq)d=N−1 mod φ(pq)

有Private Key=(d,N)Private\ Key=(d,N)Private Key=(d,N)

### 加密和解密

加密：c=mN mod Nc=m^N\ mod\ Nc=mN mod N

解密：m=cd mod pqm=c^d\ mod\ pqm=cd mod pq

### 计算pqpqpq

依据ddd的产生有n⋅d≡1 mod φ(pq)n\cdot d\equiv 1\ mod\ \varphi(pq)n⋅d≡1 mod φ(pq)

任取一个数如2，有2nd≡2 mod pq2^{nd}\equiv 2\ mod\ pq2nd≡2 mod pq

得到pq=gcd(n,2nd−2)pq=gcd(n,2^{nd}-2)pq=gcd(n,2nd−2)

[实例[2024 国城杯]babyRSA](https://seandictionary.top/%e5%9b%bd%e5%9f%8e%e6%9d%af-2024-crypto/)

```python
from Crypto.Util.number import *
n = ?
d = ?
c = ?
pq = GCD(pow(2,n*d,n)-2,n)
print(long_to_bytes(pow(c,d,pq)))
```
