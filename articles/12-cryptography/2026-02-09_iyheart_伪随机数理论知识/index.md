---
title: 伪随机数理论知识
author: iyheart
blog_name: iyheart的博客
blog_url: https://iyheart.github.io/
source_url: https://iyheart.github.io/2026/02/09/CTFblog/CRYPTO%E7%B3%BB%E5%88%97blog/2%E5%AF%B9%E7%A7%B0%E5%8A%A0%E5%AF%86/%E6%B5%81%E5%AF%86%E7%A0%81/%E4%BC%AA%E9%9A%8F%E6%9C%BA%E6%95%B0%E7%94%9F%E6%88%90%E5%99%A8/%E4%BC%AA%E9%9A%8F%E6%9C%BA%E6%95%B0%E7%90%86%E8%AE%BA%E7%9F%A5%E8%AF%86
published_at: '2026-02-09'
archived_at: '2027-01-02'
category: 12-cryptography
tags:
- 博客
- 笔记
summary: 前言：补充伪随机数相关知识
license: 版权归原作者所有
content_hash: sha256:544e2e9c8ab4dd2722e31237fa13e0f88c6dcdd7bcccd599df37a61c642f6235
---

> **原文标题**：伪随机数理论知识
> **作者 / 博客**：iyheart（[iyheart的博客](https://iyheart.github.io/)）
> **原文链接**：<https://iyheart.github.io/2026/02/09/CTFblog/CRYPTO%E7%B3%BB%E5%88%97blog/2%E5%AF%B9%E7%A7%B0%E5%8A%A0%E5%AF%86/%E6%B5%81%E5%AF%86%E7%A0%81/%E4%BC%AA%E9%9A%8F%E6%9C%BA%E6%95%B0%E7%94%9F%E6%88%90%E5%99%A8/%E4%BC%AA%E9%9A%8F%E6%9C%BA%E6%95%B0%E7%90%86%E8%AE%BA%E7%9F%A5%E8%AF%86>
> **发布日期**：2026-02-09 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

- 第一部分：复习上一节课的知识。
- 第二部分
- 第三部分

# 前言

- 在密码学中，生成随机二进制比特流（通常称为随机数生成器或者伪随机数生成器）是一个重要的密码函数。
- 大量基于密码学的网络安全算法和协议都需要使用随机数，这些协议通常通过随机数来实现密钥分发、互相认证、生成会话密钥等。
- 本篇文章是对伪随机数生成器做一个简单的介绍，对一些伪随机数生成器的算法不做介绍。
- 介绍几个概念和几个误区：
  - 伪随机数生成器本身不一定是流密码，但是很多流密码的密钥生成都是基于伪随机数生成器实现的
  - **伪随机数生成器**简称为**PRNG**，全称为**Pseudo-Random Number Generator**，也被称为**确定性随机位生成器**，即**DRBG**`(Deterministic Random bit Generator)`
  - **真随机数生成器**简称为**TRNG**，全称位**True Random Number Generator**，也被称为**非确定性随机位生成器**，即**NRBG**`(Non-deterministic Random bit Generator)`
  - 如果是在密码学中强调安全，其中文名就是**密码学安全的伪随机数生成器**简称为**CSPRNG**，全称为**Cryptographically Secure Pseudo-Random Number Generator**

> 以下摘自维基百科：
>
> ​ 伪随机数生成器，是一种用于生成数字序列的[算法](https://en.wikipedia.org/wiki/Algorithm)，其属性近似于[随机数](https://en.wikipedia.org/wiki/Random_number_generation)序列的属性。PRNG 生成的序列不是真正的[随机](https://en.wikipedia.org/wiki/Random)序列，因为它完全由一个初始值决定，称为 PRNG 的*[种子](https://en.wikipedia.org/wiki/Random_seed)*（可能包括真正的随机值）。尽管可以使用[硬件随机数生成器](https://en.wikipedia.org/wiki/Hardware_random_number_generator)生成更接近真正随机的序列，但伪随机数生成器在实践中因其数字生成速度和可重复性而很重要。
>
> ​ PRNG 在[模拟](https://en.wikipedia.org/wiki/Simulation)（例如用于蒙特[卡洛方法](https://en.wikipedia.org/wiki/Monte_Carlo_method)）、[电子游戏](https://en.wikipedia.org/wiki/Electronic_game)（例如用于[程序生成](https://en.wikipedia.org/wiki/Procedural_generation)）和[密码学](https://en.wikipedia.org/wiki/Cryptography)等应用中发挥着核心作用。加密应用程序要求输出不能从早期输出中预测，并且需要[更复杂的算法](https://en.wikipedia.org/wiki/Cryptographically-secure_pseudorandom_number_generator)，这些算法不会继承更简单的 PRNG 的线性度。
>
> ​ 良好的统计属性是 PRNG 输出的核心要求。一般来说，需要仔细的数学分析才能确信 PRNG 生成的数字足够接近随机，以适应预期用途。

- 对随机数生成器的两个要求：
  - **随机性**：在某种明确定义的统计意义下，数序列是随机的。比如分布均匀，序列中的位分布应该是均匀的，也就是`0和1`出现的概率应该相等。还比如独立性，序列中任何子序列都不能由其他子序列推导出来。
  - **不可预测性**：序列后续成员不可预测。
