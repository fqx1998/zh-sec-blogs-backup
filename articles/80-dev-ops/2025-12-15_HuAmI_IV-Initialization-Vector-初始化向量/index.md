---
title: IV（Initialization Vector）——初始化向量
author: HuAmI
blog_name: HuAmI
blog_url: https://hua-m1.github.io/
source_url: https://hua-m1.github.io/2025/12/15/IV%E5%88%9D%E5%A7%8B%E5%8C%96%E5%90%91%E9%87%8F
published_at: '2025-12-15'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Hexo Theme Redefine
- Basics
summary: Hexo Theme Redefine, Redefine Your Hexo Journey.
license: 版权归原作者所有
content_hash: sha256:c25c1ac9c3ef7cff8b0688dc08d2f474b1e044996a608956ba92dacc1bf4741b
---

> **原文标题**：IV（Initialization Vector）——初始化向量
> **作者 / 博客**：HuAmI（[HuAmI](https://hua-m1.github.io/)）
> **原文链接**：<https://hua-m1.github.io/2025/12/15/IV%E5%88%9D%E5%A7%8B%E5%8C%96%E5%90%91%E9%87%8F>
> **发布日期**：2025-12-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文简单阐述IV初始化向量的意义。

###### 什么是IV？

顾名思义，初始化：一开始就需要被使用的。

定义：
IV是在密码学中为增强安全性而引入的一个随机或伪随机数据块，通常与分组密码的某些工作模式（如 CBC、CFB、OFB、CTR 等）配合使用。#具体应用可以看看mode加密模式那一篇。

###### 干什么的？

作用（存在意义）：

IV 是在加密算法开始时使用的 初始输入值，其主要作用是保证即使相同的密钥和相同的明文重复出现，最终产生的密文也不会一样，从而防止攻击者通过分析重复模式推测信息。

*Personal opinion*：我们在mode加密模式那章见过IV，以及可能在CTF比赛中对于AES解密过程中可能需要我们发现IV并填充以正确解密。

![img](./images/01.webp)

<https://pica.zhimg.com/80/v2-01a89d098bf3daf5a1e41cdea573708a_1440w.webp?source=1def8aca>

总的来说，IV可以在分组密码mode模式下，与明文块1或加密后的密文块1进行异或等操作后再进行之后一系列的分组加密操作，以保证随机性和唯一性。（可以类比加盐这一操作的意义）

（关于加盐和IV的区别会在另一文章中阐述，以便更好的理解各自的实际意义和作用，工作原理）
