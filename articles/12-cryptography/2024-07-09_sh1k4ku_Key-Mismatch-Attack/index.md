---
title: Key Mismatch Attack
author: sh1k4ku
blog_name: sh1k4ku's blog
blog_url: https://sh1k4ku.github.io/
source_url: https://sh1k4ku.github.io/key-mismatch-attack
published_at: '2024-07-09'
archived_at: '2027-01-01'
category: 12-cryptography
tags:
- PQC
- attack
summary: '[toc] Key mismatch attack 前几天打DownUnderCTF碰到了一个针对Kyber的key mismathc attack。题目只给了一个若干次的解密oracle，最后还能恢复密钥，遂感觉很牛逼，于是研究一下:D'
license: 版权归原作者所有
content_hash: sha256:c39908390dd94ac67ea4ab840d9272c161f0d636852c65a44a5d2f8fc07d4686
---

> **原文标题**：Key Mismatch Attack
> **作者 / 博客**：sh1k4ku（[sh1k4ku's blog](https://sh1k4ku.github.io/)）
> **原文链接**：<https://sh1k4ku.github.io/key-mismatch-attack>
> **发布日期**：2024-07-09 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[toc]

# Key mismatch attack

前几天打DownUnderCTF碰到了一个针对Kyber的key mismathc
attack。题目只给了一个若干次的解密oracle，最后还能恢复密钥，遂感觉很牛逼，于是研究一下:D

## related papers

- Misuse attacks on post-quantum cryptosystems. 2019
- Assessment of the key-reuse resilience of NewHope. 2019
- Complete attack on RLWE key exchange with reused keys, without
  signal leakage. 2018
- Do not bound to a single position: Near-Optimal multipositional
  mismatch attacks against Kyber and Saber. 2022
- Lattice reduction meets key-mismatch: New misuse attack on
  Lattice-based NIST candidate KEMs. 2022
- Improving key mismatch attack on NewHope with fewer queries.
  2020
- A complete and optimized key mismatch attack on NIST candidate
  NewHope. 2019
- An efficient key mismatch attack on the NIST second round candidate
  Kyber. 2019
- A systematic approach and analysis of key mismatch attacks on
  lattice-based NIST candidate KEMs. 2021
