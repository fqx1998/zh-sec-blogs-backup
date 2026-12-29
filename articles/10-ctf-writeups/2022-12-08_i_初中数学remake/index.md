---
title: 初中数学remake
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2022/12/%E5%88%9D%E4%B8%AD%E6%95%B0%E5%AD%A6remake
published_at: '2022-12-08'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 数学 Crypto
summary: $$ax^2+bx+c = 0 \quad(a!=0) \quad\delta>0$$韦达定理 $$Vieta’s \left\{\begin{matrix} x_1 + x_2 = \frac{-b}{a} \\ x_1x_2
  = \frac{c}{a} \end{matrix}\right.$$用法 1 $$ x_...
license: 版权归原作者所有
content_hash: sha256:2e35efc0df3673f9eecb8e34a533065678fc2d23528b5bdbf11e1edf639e5b98
---

> **原文标题**：初中数学remake
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2022/12/%E5%88%9D%E4%B8%AD%E6%95%B0%E5%AD%A6remake>
> **发布日期**：2022-12-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

December 8, 2022

[#数学 Crypto](/tags/%E6%95%B0%E5%AD%A6-Crypto/)

1 min read

目录

$$ax^2+bx+c = 0 \quad(a!=0) \quad\delta>0$$

## 韦达定理

$$Vieta’s \left\{\begin{matrix}
x_1 + x_2 = \frac{-b}{a} \\ x_1x_2 = \frac{c}{a}
\end{matrix}\right.$$

#### 用法

##### 1

$$
x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2
$$

##### 2

$$ \|x1 - x2\| = \sqrt{(x_1 - x_2)^2} \quad\color{green}=\frac{\sqrt\delta}{\|a\|}$$$$ =\sqrt{(x_1-x_2)^2-4x_1x_2} $$$$ =\sqrt{\frac{b^2}{a^2}-\frac{4c}{a}} $$$$ =\sqrt{\frac{b^2-4ac}{a^2}} $$

[#数学 Crypto](/tags/%E6%95%B0%E5%AD%A6-Crypto/)

### Similar articles:

- [2022_重庆市赛WP_cry1](/2022/12/2022-%E9%87%8D%E5%BA%86%E5%B8%82%E8%B5%9BWP-cry1/)
- [RSA基础公式&正确性证明](/2022/12/RSA%E5%9F%BA%E7%A1%80%E5%85%AC%E5%BC%8F-%E6%AD%A3%E7%A1%AE%E6%80%A7%E8%AF%81%E6%98%8E/)
