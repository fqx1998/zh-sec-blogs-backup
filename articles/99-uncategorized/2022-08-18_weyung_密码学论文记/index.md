---
title: 密码学论文记
author: weyung
blog_name: 首页 | weyung's Blog
blog_url: https://blog.weyung.cc/
source_url: https://blog.weyung.cc/posts/81276c1f
published_at: '2022-08-18'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 记录一下读的 Papers
license: 版权归原作者所有
content_hash: sha256:87629d3a6d2258d61906413cade2094b002edbb5541ddc86a586746e749501ce
---

> **原文标题**：密码学论文记
> **作者 / 博客**：weyung（[首页 | weyung's Blog](https://blog.weyung.cc/)）
> **原文链接**：<https://blog.weyung.cc/posts/81276c1f>
> **发布日期**：2022-08-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 常见词汇

devise 发明 permutation 置换 reciprocal 倒数 cardinality 基数 corollary 推论 canonica 规范的 symmetric 对称的 determinant 行列式 regarding 关于 map 映射 projection 投影 coordinate 坐标 denote 标示 rational 有理的 thus 因此 alternatively 或者 optimize 优化 anew 重新 tedious 乏味的 non-trivial 不平凡的 derive 得到 hence 因此 composite number 合数 or else 否则 scenario 方案 implicit 隐式的 analogous 相似的 asymptotical 渐进的 sake 目的 notation 符号

### 文章汇总

#### 1. Cryptanalysis of Unbalanced RSA with Small CRT-Exponent

第一篇正经详细读的论文，作者 Alexander May 挺 nb 的，多元 coppersmith 也是他和另一个人写的，有机会也读一下。 这篇 paper 主要讲  和  不平衡时的 RSA 攻击，还要满足  足够小。具体如下：

#### 2. Modulus Fault Attacks Against RSA-CRT Signatures

#### 3. Merkle-Hellman Revisited: A Cryptanalysis of the Qu-Vanstone Cryptosystem Based on Group Factorizations

#### 4. A Strategy for Finding Roots of Multivariate Polynomials with New Applications in Attacking RSA Variants

### 攻击汇总

之前在 GitHub 上看到的一个很全的攻击汇总，记录下。

#### Approximate Common Divisor

#### CBC

#### CBC + CBC-MAC

#### CTR

#### ECB

#### Elliptic Curve Cryptography

#### ElGamal Encryption

#### ElgGamal Signature

#### Factorization

已知部分 p 和 q 已知部分 p, q 和 d 已知部分 p, q, d, dp 和 dq 已知部分 p 已知 phi 孪生素数（这个稍微有点逊）  且已知部分 p

#### GCM

#### Hidden Number Problem

#### IGE

#### Knapsack Cryptosystems

#### Linear Congruential Generators

#### Learning With Errors

#### Mersenne Twister

#### One-time Pad

#### Pseudoprimes

#### RC4

#### RSA

#### Shamir’s Secret Sharing

标签[数学](/tags/数学/)[抽象代数](/tags/抽象代数/)[Crypto](/tags/crypto/)[论文](/tags/论文/)

日期2022 年 8 月 18 日

分类[Crypto](/categories/crypto/)

文章作者weyung

文章链接<https://blog.weyung.cc/posts/81276c1f/>

许可协议[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
