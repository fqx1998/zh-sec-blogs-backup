---
title: RSA的数学背景
author: saga131密之作坊
blog_name: saga131密之作坊
blog_url: https://saga131.github.io/
source_url: https://saga131.github.io/2024/12/02/RSA%E7%9A%84%E6%95%B0%E5%AD%A6%E8%83%8C%E6%99%AF
published_at: '2024-12-02'
archived_at: '2027-01-01'
category: 12-cryptography
tags: []
summary: 数学与密码的结合——RSA的数学背景 未完结
license: 版权归原作者所有
content_hash: sha256:48b386801e97b080e1419c801fd22830e8f9b99324f3fe2b2ae101f56b2f37f8
---

> **原文标题**：RSA的数学背景
> **作者 / 博客**：saga131密之作坊（[saga131密之作坊](https://saga131.github.io/)）
> **原文链接**：<https://saga131.github.io/2024/12/02/RSA%E7%9A%84%E6%95%B0%E5%AD%A6%E8%83%8C%E6%99%AF>
> **发布日期**：2024-12-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

数学与密码的结合——RSA的数学背景

未完结

## 参数要求

1. p和q是质数
2. m<n
3. e<$\phi(n)$ （暂时没找到数学知识）
4. e与$\phi(n)$互质

### 数学支撑

答1：公钥中的n是公开的，RSA基于的数学困难问题是分解大整数，如果p和q是合数，那么有算法可以快速分解，并计算$\phi(n)$从而计算出私钥d

答2：在RSA解密中

通过拓展欧拉函数( 或者说是费马小定理 )得到m的过程中

如果$m\geq n$，那么最后一步计算就会得到模去n的m，被抹去部分信息，无法正常解密。

答4：

由裴蜀定理得

特别地，若$\gcd(a,b) =1$，则存在x，y，使得$a\cdot x+b\cdot y=1$

也就是说

只有当a和b互为素数时，$a\cdot x\equiv1 \pmod b$

应用到RSA中

带入a=e，b=$\phi(n)$

有

两边同时模上$\phi(n)$，得

当e与$\phi(n)$互素时，才会有一个整数解 d

> 由这可知，我们可以用拓展欧几里得算法来求一个数的逆元

## 解密原理

具体见上答2，其中运用的数学原理是拓展欧拉函数。
