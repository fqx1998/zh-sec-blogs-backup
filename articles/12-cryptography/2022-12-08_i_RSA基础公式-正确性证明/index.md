---
title: RSA基础公式&正确性证明
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2022/12/RSA%E5%9F%BA%E7%A1%80%E5%85%AC%E5%BC%8F-%E6%AD%A3%E7%A1%AE%E6%80%A7%E8%AF%81%E6%98%8E
published_at: '2022-12-08'
archived_at: '2026-12-29'
category: 12-cryptography
tags:
- 数学 Crypto
summary: 基本原理 公钥与私钥的产生 随机选择两个不同大质数 $p$ 和 $q$，计算 $N=p\times q$ 根据欧拉函数，求得 $\phi(N)=\phi(p)\phi(q)=(p-1)(q-1)$ 选择一个小于 $\phi(N)$
  的整数 $e$，使 $e$ 和 $\phi(N)$ 互质。并求得 $e$ 关于 $\ph...
license: 版权归原作者所有
content_hash: sha256:fb3a92936bad4dfd59de4eda2056eb90109d5c5bd1b3043500679476fcb294e2
---

> **原文标题**：RSA基础公式&正确性证明
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2022/12/RSA%E5%9F%BA%E7%A1%80%E5%85%AC%E5%BC%8F-%E6%AD%A3%E7%A1%AE%E6%80%A7%E8%AF%81%E6%98%8E>
> **发布日期**：2022-12-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

December 8, 2022

[#数学 Crypto](/tags/%E6%95%B0%E5%AD%A6-Crypto/)

1 min read

目录

## 基本原理

### 公钥与私钥的产生

1. 随机选择两个不同大质数 $p$ 和 $q$，计算  $N=p\times q$
2. 根据欧拉函数，求得 $\phi(N)=\phi(p)\phi(q)=(p-1)(q-1)$
3. 选择一个小于 $\phi(N)$ 的整数 $e$，使 $e$ 和 $\phi(N)$ 互质。并求得 $e$ 关于 $\phi(N)$ 的模反元素，命名为 $d$，有 $ed \equiv 1 \pmod{\phi(N)}$
4. 将 $p$ 和 $q$ 的记录销毁

此时，$(N,e)$ 是公钥，$(N,d)$ 是私钥。

### 消息加密

首先需要将消息 以一个双方约定好的格式转化为一个小于 $N$，且与 $N$ 互质的整数 $m$ 。如果消息太长，可以将消息分为几段，这也就是我们所说的块加密，后对于每一部分利用如下公式加密：

$$
m^{e} \equiv c \pmod N
$$

### 消息解密

利用密钥 $d$ 进行解密。

$$
c^{d} \equiv m \pmod N
$$

## 共模攻击

### 攻击条件

当两个用户使用相同的模数 N、不同的私钥时，加密同一明文消息时即存在共模攻击。
#题目链接 [BUU-SameMod](https://buuoj.cn/challenges#SameMod)

$$
\begin{cases}
c_1 \equiv m^{e_1} \pmod N \\
c_2 \equiv m^{e_2} \pmod N
\end{cases}
$$

当攻击者截获 $c_1$ 和 $c_2$ 后，就可以恢复出明文。用扩展欧几里得算法求出 $r e_1 + s e_2 = 1$ 的两个整数 $r$ 和 $s$，由此可得：

$$
\begin{align}
c_1^{r}c_2^{s} \equiv& m^{r e_1} m^{s e_2} \pmod N \\
\equiv& m^{r e_1 + s e_2} \pmod N \\
\equiv& m \pmod N
\end{align}
$$

[python技巧](obsidian://open?vault=Obsidian%20Vault&file=RSA%E8%A7%A3%E5%AF%86%E6%8A%80%E5%B7%A7)
[[RSA解密技巧]]
[[z3库解方程 & mpz()超高精度]]
[CTFwiki_RSA](https://ctf-wiki.org/crypto/asymmetric/rsa/rsa_theory/)

[#数学 Crypto](/tags/%E6%95%B0%E5%AD%A6-Crypto/)

### Similar articles:

- [2022_重庆市赛WP_cry1](/2022/12/2022-%E9%87%8D%E5%BA%86%E5%B8%82%E8%B5%9BWP-cry1/)
- [初中数学remake](/2022/12/%E5%88%9D%E4%B8%AD%E6%95%B0%E5%AD%A6remake/)
