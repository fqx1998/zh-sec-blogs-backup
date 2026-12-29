---
title: mod n -> mod p
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2025/09/mod-n-greater-mod-p
published_at: '2025-09-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '设 $\mathbb{Z}$ 为整数集。 前提: $c, m, e, n, p, q, r \in \mathbb{Z}$ $n = pqr$ $c \equiv m^e \pmod n$ 推导: 由前提 3 及同余的定义可知：
  $n | (c - m^e)$ 这意味着存在某个整数 $k$，使得： $c - m^e =...'
license: 版权归原作者所有
content_hash: sha256:05f68b1ab851defb0d46b3775bc301029cea9bcbfe75b5cb7d14b60e430a2ada
---

> **原文标题**：mod n -> mod p
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2025/09/mod-n-greater-mod-p>
> **发布日期**：2025-09-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

September 5, 2025

1 min read

设 $\mathbb{Z}$ 为整数集。

**前提**:

1. $c, m, e, n, p, q, r \in \mathbb{Z}$
2. $n = pqr$
3. $c \equiv m^e \pmod n$

**推导**:

- 由前提 3 及同余的定义可知：
  $n | (c - m^e)$
- 这意味着存在某个整数 $k$，使得：
  $c - m^e = k \cdot n$
- 将前提 2 代入上式：
  $c - m^e = k \cdot (pqr)$
- 重新组合等式右边：
  $c - m^e = (kqr) \cdot p$
- 令 $k' = kqr$。因为 $k, q, r \in \mathbb{Z}$，所以 $k' \in \mathbb{Z}$。
  $c - m^e = k' \cdot p$
- 根据整除的定义，上式意味着：
  $p | (c - m^e)$
- 再次根据同余的定义，可得：
  $c \equiv m^e \pmod p$

**结论**:
$c \equiv m^e \pmod n \implies c \equiv m^e \pmod p$
