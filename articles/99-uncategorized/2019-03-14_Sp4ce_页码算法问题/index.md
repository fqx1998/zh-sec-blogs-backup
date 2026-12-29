---
title: 页码算法问题
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/3fb0.html
published_at: '2019-03-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Algorithm
- C
summary: 一道经典算法题
license: 版权归原作者所有
content_hash: sha256:4c870a581cc42f60b80a58367f2ea7ce3523314aded481659cd4dc69173dad64
---

> **原文标题**：页码算法问题
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/3fb0.html>
> **发布日期**：2019-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一道经典算法题

# 题目

> 给定一个十进制整数n，表示书的总页码数，计算书的页码中分别用到多少次数字0,1,2, ….,9。

如输入:11
得到 :1,4,1,1,1,1,1,1,1,1
代码如下

```c
#include<stdio.h>
#include<Windows.h>
int main() {
	int a[10] = { 0 };
	int input, i, m;
	printf("输入总页数:\n");
	scanf_s("%d", &input);
	for (i = 1; i <= input; i++)
	{
		int j = i;
		while (j)
		{
			a[j % 10]++;
			j = j / 10;
		}
	}
	for (i = 0; i < 10; i++)
	{
		printf("%d  ------> %d\n", i, a[i]);
	}
	system("pause");
	return 0;
}
```

截图

![](./images/01.webp)
