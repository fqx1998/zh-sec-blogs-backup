---
title: 构造&贪心题单练习
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2022/12/%E6%9E%84%E9%80%A0-%E8%B4%AA%E5%BF%83%E9%A2%98%E5%8D%95%E7%BB%83%E4%B9%A0
published_at: '2022-12-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Algorithm
summary: '构造+贪心(R1000) 剩余24h A. Find Amir 1 2 3 4 5 6 7 8 9 10 11 12 13 # 有n个地点，每来往i，j两个地点就花费（i+j）mod（n+1），问遍历所有地点的最低花费 #
  当i+j==n+1每两地花费最小，如1, n; 2，n-1 # 只需以1->n->2->n-1-...'
license: 版权归原作者所有
content_hash: sha256:666dc202ec8ebaeb3aae90499864fe2d6d54b15b1f8a8cb1f406c3957ae540af
---

> **原文标题**：构造&贪心题单练习
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2022/12/%E6%9E%84%E9%80%A0-%E8%B4%AA%E5%BF%83%E9%A2%98%E5%8D%95%E7%BB%83%E4%B9%A0>
> **发布日期**：2022-12-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

December 21, 2022

[#Algorithm](/tags/Algorithm/)

3 min read

目录

[构造+贪心(R1000)](https://vjudge.net/contest/534930)

#### 剩余24h

[A. Find Amir](https://codeforces.com/contest/804/problem/A)

```
# 有n个地点，每来往i，j两个地点就花费（i+j）mod（n+1），问遍历所有地点的最低花费
# 当i+j==n+1每两地花费最小，如1, n; 2，n-1
# 只需以1->n->2->n-1->3...这样的顺序花费就最小
n = int(input())

res = 0
# res = (n-1)/2
if n & 1: # n is odd
    res = (n - 1) >> 1
else:
    res = (n >> 1) - 1

print(res)
```

> by: [易如鱼](https://www.cnblogs.com/-ifrush/) & aYi_7 & [张少锋](https://blog.csdn.net/qq512028505 "张少锋的博客")
> 分析：由于花费是要（i+j）mod（n+1），则尽可能使每段路程的i+j都接近n+1，通过样例中n=10的情况，不难发现解法。从1到n，花费为0(11%11 = 0)；从n走到2，花费为1(12%11=1)；从2到n-1，花费为0；从n-1到3，花费为1;从3到n-2…这样循环往复，每次向右走花费为零，向左走花费为1。据此不难写出通项公式：cost =（n-1）mod 2。

```
#include<cstdio>
int main()
{
  int n; scanf("%d",&n);
  printf("%d\n",(n-1)/2);
   return 0;
}
```

[#Algorithm](/tags/Algorithm/)

### Similar articles:

- [快速幂](/2022/12/%E5%BF%AB%E9%80%9F%E5%B9%82/)
