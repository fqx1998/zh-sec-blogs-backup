---
title: Sagemath的小trick
author: Swizzer
blog_name: Swizzer's Sound
blog_url: https://blog.swizzer.cc/
source_url: https://blog.swizzer.cc/diary/2025-11-19
published_at: '2025-11-19'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Sagemath的小trick - 日记
license: 版权归原作者所有
content_hash: sha256:908e2c9dd28e08d8921c36424ac6d3a2e884561c81749336107ed525fb0394dc
---

> **原文标题**：Sagemath的小trick
> **作者 / 博客**：Swizzer（[Swizzer's Sound](https://blog.swizzer.cc/)）
> **原文链接**：<https://blog.swizzer.cc/diary/2025-11-19>
> **发布日期**：2025-11-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Nov 19, 2025

心情：顿悟

天气：阴

地点：宿舍

原来Sagemath的gcd()函数在对模n整数环上的元素使用时，默认会把元素和n取gcd…

for example,

```
a = ...
n = ...
p_ = Zmod(n)(a)
print(gcd([p_]))
```

python

那么得到的其实是`gcd(n,p_)`😮
