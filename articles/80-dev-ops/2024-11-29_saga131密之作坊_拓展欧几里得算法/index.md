---
title: 拓展欧几里得算法
author: saga131密之作坊
blog_name: saga131密之作坊
blog_url: https://saga131.github.io/
source_url: https://saga131.github.io/2024/11/29/%E6%8B%93%E5%B1%95%E6%AC%A7%E5%87%A0%E9%87%8C%E5%BE%97%E7%AE%97%E6%B3%95
published_at: '2024-11-29'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 密码中的数学系列——拓展欧几里得算法 题外话：前提摘要，“鸽了两个月左右，最近忙于各种比赛的爆零，实力还是太菜了，真的需要沉下心来学习了。先从复现新生赛开始，这篇就是复盘basectf2024得来的笔记”，和前一篇一起记下的笔记
license: 版权归原作者所有
content_hash: sha256:a7f990d2d6b1d15ee2e7f01f3eb6522261a2bca34802cd81bc209ad146f3ff0b
---

> **原文标题**：拓展欧几里得算法
> **作者 / 博客**：saga131密之作坊（[saga131密之作坊](https://saga131.github.io/)）
> **原文链接**：<https://saga131.github.io/2024/11/29/%E6%8B%93%E5%B1%95%E6%AC%A7%E5%87%A0%E9%87%8C%E5%BE%97%E7%AE%97%E6%B3%95>
> **发布日期**：2024-11-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

密码中的数学系列——拓展欧几里得算法

题外话：前提摘要，“鸽了两个月左右，最近忙于各种比赛的爆零，实力还是太菜了，真的需要沉下心来学习了。先从复现新生赛开始，这篇就是复盘basectf2024得来的笔记”，和前一篇一起记下的笔记

> 上接[欧几里得算法](https://saga131.github.io/2024/11/29/欧几里得算法/#more)

现在我们来看一下拓展欧几里得算法

续上

有$g=r_n$ ，$r_{n-1}>r_n$

且$r_{i+2}$%$r_{i+1}=r_i$

$\Bigg\lceil{r_{n-1}=r_{n-3}\%r_{n-2}}\\r_{n-2}=r_{n-4}\%r_{n-3}$

则有

且有

则

代码实现为

```python
def exgcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = exgcd(b, a%b)
    return g, y, x - (a//b)*y
```

（代码来自[Crypto系列——RSA（三） | NSSCTF](https://www.nssctf.cn/problem/sheet/10095)）

推算稿纸

![40c9a8e3756091d0c368dd7ff055c55f](./images/01.webp)
