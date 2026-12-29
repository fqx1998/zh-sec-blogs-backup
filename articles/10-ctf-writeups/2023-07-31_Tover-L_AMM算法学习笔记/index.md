---
title: AMM算法学习笔记
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/AMM-note
published_at: '2023-07-31'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Crypto
- Math
summary: 可以求有限域中的一个n次方根，补坑.
license: 版权归原作者所有
content_hash: sha256:875f6242da49433c04d5ee26e57787219e1e0af567b70eadb0a80a62962d4415
---

> **原文标题**：AMM算法学习笔记
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/AMM-note>
> **发布日期**：2023-07-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

可以求域中的一个n次方根，[补坑](https://tover.xyz/p/n-root-in-F/)。

本篇内容主要参考以下论文：

- [CSF12] Cao Z, Sha Q, Fan X. Adleman-Manders-Miller root extraction method revisited[C]//Information Security and Cryptology: 7th International Conference, Inscrypt 2011, Beijing, China, November 30–December 3, 2011. Revised Selected Papers 7. Springer Berlin Heidelberg, 2012: 77-85.

如果想要读懂以下内容，可能需要：

- 一定的数论基础，特别是二次剩余的知识，这里推荐阅读[@Bintou](https://lbwang.github.io/)的[CINTA](https://github.com/lbwang/CINTA-cn/blob/master/CINTA-cn.pdf)的第11章。
- SageMath/Python代码阅读/编写能力。

另，这里只考虑有限域域F=GF(pm)\mathbb{F} = \text{GF}(p^m)F=GF(pm)的情况。

# 前置知识

## 二次剩余
