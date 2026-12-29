---
title: 代码本-数组入门
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2022/05/%E4%BB%A3%E7%A0%81%E6%9C%AC-%E6%95%B0%E7%BB%84%E5%85%A5%E9%97%A8
published_at: '2022-05-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 代码
- C++
summary: 'AcWing 数组的部分 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 #include<cstdio>
  int main() { char t; scanf("%c",&t); double q[...'
license: 版权归原作者所有
content_hash: sha256:e444b2db71eac1291c05223356c9216f36dcfdb0e0e831d5806ec0638b43650f
---

> **原文标题**：代码本-数组入门
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2022/05/%E4%BB%A3%E7%A0%81%E6%9C%AC-%E6%95%B0%E7%BB%84%E5%85%A5%E9%97%A8>
> **发布日期**：2022-05-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

May 25, 2022

[#代码,C++](/tags/%E4%BB%A3%E7%A0%81C++/)

2 min read

目录

## AcWing 数组的部分

```
#include<cstdio>

int main() {
    char t;
    scanf("%c",&t);

    double q[12][12]; // 初始化后全部读入
    for (int i = 0;i < 12; i ++ )
        for (int j = 0;j < 12; j ++ )
            scanf("%lf",&q[i][j]);

    double s = 0, c = 0;
    for (int i = 1; i <= 5; i ++ )
        for (int j = 0;j < #(i - 1)#；j ++ )
            {
                s += q[i][j];
                c += 1;
            }

    for (int i = 6; i <= 10 ;i ++ )
        for (int j = 0; j <= #(10 - i)#; j ++ )
            {
                s += q[i][j];
                c += 1;
            }

    if ( t == 'S') printf ("%.1lf\n",s);
    else printf("%.1lf\n", s / c );

    return 0;
}
```

[#代码,C++](/tags/%E4%BB%A3%E7%A0%81C++/)
