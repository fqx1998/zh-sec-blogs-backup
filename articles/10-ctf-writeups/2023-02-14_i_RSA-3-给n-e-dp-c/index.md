---
title: RSA {3} 给n,e,dp,c
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2023/02/rsa-3
published_at: '2023-02-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- math
- crypto
summary: dP
license: 版权归原作者所有
content_hash: sha256:c8f1b0e1eae518b8183dbc6b827bbc566dda063d30c8471d3cadcc198e5206ad
---

> **原文标题**：RSA {3} 给n,e,dp,c
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2023/02/rsa-3>
> **发布日期**：2023-02-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

February 14, 2023

[#math](/tags/math/)
[#crypto](/tags/crypto/)

1 min read

目录

## dP

$$ dP \equiv d \pmod{p-1}$$

$\because dP \times e \equiv d \times e \equiv 1 \pmod {p - 1}$
$\therefore dP \times e - 1 \equiv k \times (p - 1)$
$\therefore (dP \times e - 1) \times d \times e \equiv k' \times (p - 1), k' \equiv k \times d \times e$
$\Leftrightarrow$

[#math](/tags/math/)
[#crypto](/tags/crypto/)

### Similar articles:

- [RSA {2} Why RSA must make sure that gcd(e,φ(n))=1](/2023/02/rsa-2/)
- [RSA {1} RSA Keys: What are dQ, dP and InvQ?](/2023/02/rsa-1/)
