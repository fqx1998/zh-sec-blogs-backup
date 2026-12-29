---
title: RSA {2} Why RSA must make sure that gcd(e,φ(n))=1
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2023/02/rsa-2
published_at: '2023-02-13'
archived_at: '2026-12-29'
category: 12-cryptography
tags:
- math
- crypto
summary: Why RSA must make sure that $gcd(e,φ(n))=1$ instead of $gcd(e,n)=1$?
license: 版权归原作者所有
content_hash: sha256:ca457101d987177541e333970d2aa61f7a7050380daf4fd3dcd35cb96293b952
---

> **原文标题**：RSA {2} Why RSA must make sure that gcd(e,φ(n))=1
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2023/02/rsa-2>
> **发布日期**：2023-02-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

February 13, 2023

[#math](/tags/math/)
[#crypto](/tags/crypto/)

1 min read

[Why RSA must make sure that $gcd(e,φ(n))=1$ instead of $gcd(e,n)=1$?](https://crypto.stackexchange.com/questions/63214/why-rsa-must-make-sure-that-gcde-varphin-1-instead-of-gcde-n-1)

By Euler’s theorem, if $gcd(e,n)=1$, then $eφ(n)≡1\pmod n$. But why does RSA need to make sure that $gcd(e,φ(n))=1$?

encode:

$$
m^{ed} \equiv m^1 \equiv m\pmod n
$$

But why does this word? Since $ed \equiv 1 \pmod {\varphi(n)}$
if $gcd (e, d)\not= 1$ then $e$ and $d$ are not coprime ,then $ed \not= 1 \pmod {\varphi (n)}$.So $e$ must be coprime with $\varphi(n)$ to have a modular multiplicative inverse.(模反元素)
Also $gcd(e, n) \equiv 1$, since the public key is presented as $(e, n)$. Then you trivially can compute a factor of $n$ if $e$ is not coprime.

[#math](/tags/math/)
[#crypto](/tags/crypto/)

### Similar articles:

- [RSA {1} RSA Keys: What are dQ, dP and InvQ?](/2023/02/rsa-1/)
