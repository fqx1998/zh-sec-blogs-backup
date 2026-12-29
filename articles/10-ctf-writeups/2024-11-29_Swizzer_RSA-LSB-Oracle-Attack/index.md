---
title: RSA LSB Oracle Attack
author: Swizzer
blog_name: Swizzer's Sound
blog_url: https://blog.swizzer.cc/
source_url: https://blog.swizzer.cc/blog/rsa-lsb-oracle
published_at: '2024-11-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 翻看 https://github.com/jvdsn/crypto-attacks 时发现的一种攻击，稍微研究了下。
license: 版权归原作者所有
content_hash: sha256:a2b777797c54f0c5ace36ba61347da899845b25f20dee797ae96d134b284765b
---

> **原文标题**：RSA LSB Oracle Attack
> **作者 / 博客**：Swizzer（[Swizzer's Sound](https://blog.swizzer.cc/)）
> **原文链接**：<https://blog.swizzer.cc/blog/rsa-lsb-oracle>
> **发布日期**：2024-11-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Nov 29, 2024

2 min read

[crypto](/tags/crypto)  /

[rsa](/tags/rsa)

> "翻看 https://github.com/jvdsn/crypto-attacks 时发现的一种攻击，稍微研究了下。"

原版脚本只支持模2情况下的oracle，这里我们考虑一个模k的oracle。

给定一份密文c，允许我们每次选取密文oracle，返回的值是这个密文用同样的密钥解密后模k的结果——

Input:c′Input:c'Input:c′

Output:oracle(c′)=c′d%k,d is private keyOutput:oracle(c')=c'^{d}\%k,d\ \text{is private key}Output:oracle(c′)=c′d%k,d is private key

我们把明文mmm写成k进制展开的形式：

m=a0+a1k+a2k2+⋯+anknm=a_0+a_1k+a_2k^2+\cdots+a_nk^nm=a0​+a1​k+a2​k2+⋯+an​kn

首先我们直接把c送回去可以拿到a0a_0a0​。因为返回的结果是模k的，所以下一步应该考虑如何拿a1a_1a1​，这样在k进制下一步步oracle出来所有位。
想拿到a1a_1a1​需要保证送进去的c′c'c′解密后a1a_1a1​从一次项挪到常数项里，基本的思路就是在c上乘个什么让c′dc'^dc′d里出现个k−1k^{-1}k−1的项，把a1a_1a1​上的k给消去。设乘的这个数字为x，那么最理想的情况下，我们希望它满足：
(x∗c)d=xd∗m≡k−1∗m(x*c)^d=x^d*m\equiv k^{-1}*m(x∗c)d=xd∗m≡k−1∗m
而ked≡k mod φ(n)⇒k−1≡k−ed mod φ(n)k^{ed}\equiv{k}\bmod{\varphi(n)}\Rightarrow k^{-1}\equiv k^{-ed}\bmod{\varphi(n)}ked≡kmodφ(n)⇒k−1≡k−edmodφ(n)，所以取x为k−ek^{-e}k−e即可满足要求。
这样拿到的oracle结果在Zmod(k)\mathbb{Z}mod(k)Zmod(k)上减去a0∗k−ea_0*k^{-e}a0​∗k−e之后即是a1a_1a1​，后面的各项同理，不再赘述。

> 一份简要的poc：

```
c =
n =
e =
counter = 0
plaintext = 0
i = 0
while True:
    inv = inverse(NUM_MOD,n) # pow(NUM_MOD,-1)
    c_ = (c * pow(inv,e*i,n)) % n
    p = Oracle(c_) # the Oracle function implemented in the problem
    print(p)
    a_ = (p - (a*inv) % n) % NUM_MOD
    print(a_)
    if a_ == 0:
        counter += 1
        if counter == 32: # reach the end
            break
    a = a*inv + a_
    plaintext = NUM_MOD**i*a_ + plaintext
print(long_to_bytes(plaintext))
```

python
