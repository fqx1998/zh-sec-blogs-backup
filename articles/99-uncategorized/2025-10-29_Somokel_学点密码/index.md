---
title: 学点密码
author: Somokel
blog_name: 温婳霂
blog_url: https://somokel.github.io/
source_url: https://somokel.github.io/2025/10/29/%E5%AD%A6%E7%82%B9%E5%AF%86%E7%A0%81
published_at: '2025-10-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Fermat 分解法 目标： 在仅知 $hint=p⋅q\text{hint} = p \cdot q $的情况下，分解出 pp 和 qq。 适用条件： 当两个因子接近时（本题中 $q≈p+2400q \approx p +
  2^{400}$，相对 $hint\text{hint} $的量级仍算接近），Fermat 分...
license: 版权归原作者所有
content_hash: sha256:e3945cf357715e5f8b5cacf0991562c592845d7014654b795c92b2d168d29817
---

> **原文标题**：学点密码
> **作者 / 博客**：Somokel（[温婳霂](https://somokel.github.io/)）
> **原文链接**：<https://somokel.github.io/2025/10/29/%E5%AD%A6%E7%82%B9%E5%AF%86%E7%A0%81>
> **发布日期**：2025-10-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Fermat 分解法

- **目标：** 在仅知 $hint=p⋅q\text{hint} = p \cdot q $的情况下，分解出 pp 和 qq。
- **适用条件：** 当两个因子接近时（本题中 $q≈p+2400q \approx p + 2^{400}$，相对 $hint\text{hint} $的量级仍算接近），Fermat 分解法很有效。
- **思想：** 设

$p=a−b,q=a+b$

则

$\text{hint} = p \cdot q = (a - b)(a + b) = a^2 - b^2$

只要找到最小的整数 $a≥[\sqrt{hint}]$，使得 $$a^2 - \text{hint}$$是完全平方数，即 $b^2$。这时 $b = \sqrt{a^2 - \text{hint}}$，得到 $p, q$。

- **实现要点：**
  - **起点选择：** 从 $a = \lceil\sqrt{\text{hint}}\rceil $开始。
  - **迭代检查：** 每次计算 $b^2 = a^2 - \text{hint}$，判断是否为完全平方数。若是，则返回 $p = a - b、q = a + b$。
  - **素性验证：** 用素数判定确认p, q 均为素数。如果初次返回的两个数中不是按素性期望排列，则交换保证 p, q 的语义一致。
- **意义：** 在不需要枚举巨大偏移量的情况下，快速从 hint 恢复 p,q。

```
def fermat_factor(N):
    a = isqrt(N)
    if a * a < N:
        a += 1
    while True:
        b2 = a * a - N
        b = isqrt(b2)
        if b * b == b2:
            return int(a - b), int(a + b)
        a += 1
```
