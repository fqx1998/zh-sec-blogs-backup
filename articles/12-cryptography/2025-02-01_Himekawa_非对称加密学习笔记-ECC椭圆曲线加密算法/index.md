---
title: 【非对称加密学习笔记】ECC椭圆曲线加密算法
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2025/02/ecc
published_at: '2025-02-01'
archived_at: '2027-01-02'
category: 12-cryptography
tags:
- 非对称加密
summary: 离散对数
license: 版权归原作者所有
content_hash: sha256:7f5e14490ca356e9550daa5dc36eb8a86440bb63ac2a410b3c4f77d6891fcf54
---

> **原文标题**：【非对称加密学习笔记】ECC椭圆曲线加密算法
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2025/02/ecc>
> **发布日期**：2025-02-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 离散对数

[非对称加密](/tags/%E9%9D%9E%E5%AF%B9%E7%A7%B0%E5%8A%A0%E5%AF%86/)

[上一篇

【非对称加密学习笔记】Lattice格密码与LLL格基规约算法](/2025/02/lattice/ "【非对称加密学习笔记】Lattice格密码与LLL格基规约算法")[下一篇

【非对称加密学习笔记】Merkle-Hellman加密算法

从背包问题入手 如果你曾经学习过一些算法竞赛知识，你一定不会对“背包”感到陌生。无论是利用贪心算法来解决分数背包问题，还是利用 DP 来求解 0-1 背包问题，这些问题里都涉及了“背包”。 背包问题，即假定一个容量为WWW的背包，对于给定的nnn个物品，每个物品的重量依次为a1,a2,...ana_1,a_2,...a_na1​,a2​,...an​，求背包正好可以装入哪些物品。 事实上，我们是在求解下面的方程： ∑i=1nxiai=W\sum_{i=1}^{n}x_ia_i=W i=1∑n​xi​ai​=W 显然xix_ixi​的值只能是 0 或 1，即放入或未放入。那么求解这一方程的时间复杂度也是显而易见的 O(2n)\mathcal{O}(2^n)O(2n)。 我们假设所有的xix_ixi​构成一个nnn维的向量 X=(x1,x2,...,xn),xi∈{0,1}X=(x_1,x_2,...,x_n),x_i \in \{0,1\}X=(x1​,x2​,...,xn​),xi​∈{0,1}。这样，我们就得到了一个二进制向量 X。同样地还能得到一个向量 A=(a1,a2,.....](/2025/02/merkle-hellman/ "【非对称加密学习笔记】Merkle-Hellman加密算法")

相关推荐

[2025-02-01

【非对称加密学习笔记】Merkle-Hellman加密算法

从背包问题入手 如果你曾经学习过一些算法竞赛知识，你一定不会对“背包”感到陌生。无论是利用贪心算法来解决分数背包问题，还是利用 DP 来求解 0-1 背包问题，这些问题里都涉及了“背包”。 背包问题，即假定一个容量为WWW的背包，对于给定的nnn个物品，每个物品的重量依次为a1,a2,...ana_1,a_2,...a_na1​,a2​,...an​，求背包正好可以装入哪些物品。 事实上，我们是在求解下面的方程： ∑i=1nxiai=W\sum_{i=1}^{n}x_ia_i=W i=1∑n​xi​ai​=W 显然xix_ixi​的值只能是 0 或 1，即放入或未放入。那么求解这一方程的时间复杂度也是显而易见的 O(2n)\mathcal{O}(2^n)O(2n)。 我们假设所有的xix_ixi​构成一个nnn维的向量 X=(x1,x2,...,xn),xi∈{0,1}X=(x_1,x_2,...,x_n),x_i \in \{0,1\}X=(x1​,x2​,...,xn​),xi​∈{0,1}。这样，我们就得到了一个二进制向量 X。同样地还能得到一个向量 A=(a1,a2,.....](/2025/02/merkle-hellman/ "【非对称加密学习笔记】Merkle-Hellman加密算法")[2025-02-01

【非对称加密学习笔记】Lattice格密码与LLL格基规约算法](/2025/02/lattice/ "【非对称加密学习笔记】Lattice格密码与LLL格基规约算法")

---

评论

![avatar](./images/01.webp)

Himekawa

Himekawaの小屋

[文章

41](/archives/)[标签

33](/tags/)[分类

9](/categories/)

公告

添加友链请发送至邮箱

目录

最新文章

[2026年终总结](/2026/12/summary-2026/ "2026年终总结")2026-12-31

[计算机网络期末复习笔记](/2026/07/computer-network-review/ "计算机网络期末复习笔记")2026-07-13

[OnePlus Ace3v 刷类原生](/2026/05/oneplus-ace3v-flashing/ "OnePlus Ace3v 刷类原生")2026-05-23

[Kimi Claw 使用尝鲜](/2026/02/kimi-claw/ "Kimi Claw 使用尝鲜")2026-02-18

[VNCTF2026 HuntingAgent WP](/2026/02/vnctf2026-huntingagent/ "VNCTF2026 HuntingAgent WP")2026-02-02
