---
title: katex bug
author: normalsubgroup
blog_name: 正规子群
blog_url: https://normalsubgroup.cauchy.top/
source_url: https://normalsubgroup.cauchy.top/blog/katex-bug
published_at: '2025-08-10'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- demo
summary: Bug trace
license: 版权归原作者所有
content_hash: sha256:fddfed9657f60d9a2d9730e77223e301b1f743d81005e0b7632da40681e35815
---

> **原文标题**：katex bug
> **作者 / 博客**：normalsubgroup（[正规子群](https://normalsubgroup.cauchy.top/)）
> **原文链接**：<https://normalsubgroup.cauchy.top/blog/katex-bug>
> **发布日期**：2025-08-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Normal SubGroup](https://NormalSubgroup.cauchy.top "Normal SubGroup") - 2025-08-10
- •1 分钟阅读
- •标签:
- [demo](https://NormalSubgroup.cauchy.top/tags/demo/)

Bug trace

> Display exceptions, such as inconsistent trailing commas and local restrictions, being pushed to one line, or not being displayed

```markdown
$$\begin{cases} f(x) \equiv V_1(x)^2 \pmod{U_1(x)} \\ f(x) \equiv V_2(x)^2 \pmod{U_2(x)} \\ f(x) \equiv V_3(x)^2 \pmod{U_3(x)} \end{cases}$$
```

$$\begin{cases} f(x) \equiv V_1(x)^2 \pmod{U_1(x)} \ f(x) \equiv V_2(x)^2 \pmod{U_2(x)} \ f(x) \equiv V_3(x)^2 \pmod{U_3(x)} \end{cases}$$

---

```markdown
$(\text{order\_candidate} / p_i) \cdot G$
```

$(\text{order_candidate} / p_i) \cdot G$

---

```markdown
$$\text{order\_candidate} \leftarrow \frac{\text{order\_candidate}}{p_i}$$
```

$$\text{order_candidate} \leftarrow \frac{\text{order_candidate}}{p_i}$$

---

```markdown
$$
\text{flag\_chocolate}= (a^m+b^m)\bmod p ,
$$
```

$$ \text{flag_chocolate}= (a^m+b^m)\bmod p , $$

---

```markdown
$$
q = p_{\text{crypto}}-1\; / \; 2 = 85\,414\,812\,699\,185\,126\,250\,990\,381\,881\,994\,204\,791 .
$$
```

$$ q = p_{\text{crypto}}-1; / ; 2 = 85,414,812,699,185,126,250,990,381,881,994,204,791 . $$

---

```markdown
$$
B=
\begin{pmatrix}
2 &        &        &        &        & d_{1,6} \\
  & 2      &        &        &        & d_{1,7} \\
  &        & \ddots &        &        & \vdots\\
  &        &        & 2      &        & d_{17,11}\\
  &        &        &        & 1 & -M
\end{pmatrix},
$$
```

$$ B= \begin{pmatrix} 2 & & & & & d_{1,6} \ & 2 & & & & d_{1,7} \ & & \ddots & & & \vdots\ & & & 2 & & d_{17,11}\ & & & & 1 & -M \end{pmatrix}, $$

---

```markdown
$$
S=S_{0}+\sum_{i,k}b_{i,k}\,d_{i,k} - K\,M,
$$
```

$$ S=S_{0}+\sum_{i,k}b_{i,k},d_{i,k} - K,M, $$

---

```markdown
   $$
   \text{idek\{ \ldots \}} .
   $$
```

$$ \text{idek{ \ldots }} . $$

---

```markdown
$$
m_{\text{min}} = \underbrace{0x20\cdots20}_{20\text{ 个空格}}
\qquad
m_{\text{max}} = \underbrace{0x7E\cdots7E}_{20\text{ 个波浪号}}
$$
```

$$ m_{\text{min}} = \underbrace{0x20\cdots20}*{20\text{ 个空格}} \qquad m*{\text{max}} = \underbrace{0x7E\cdots7E}_{20\text{ 个波浪号}} $$
