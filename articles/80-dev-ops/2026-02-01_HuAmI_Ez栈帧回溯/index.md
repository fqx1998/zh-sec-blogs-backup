---
title: Ez栈帧回溯
author: HuAmI
blog_name: HuAmI
blog_url: https://hua-m1.github.io/
source_url: https://hua-m1.github.io/2026/02/01/Ez%E5%B5%8C%E5%A5%97%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8%E7%9A%84%E6%A0%88%E5%B8%A7%E5%9B%9E%E6%BA%AF
published_at: '2026-02-01'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Hexo Theme Redefine
- Basics
summary: Hexo Theme Redefine, Redefine Your Hexo Journey.
license: 版权归原作者所有
content_hash: sha256:0178c4bf39d514b22300fde14311709f73f307a159167f1696634f5f063b477b
---

> **原文标题**：Ez栈帧回溯
> **作者 / 博客**：HuAmI（[HuAmI](https://hua-m1.github.io/)）
> **原文链接**：<https://hua-m1.github.io/2026/02/01/Ez%E5%B5%8C%E5%A5%97%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8%E7%9A%84%E6%A0%88%E5%B8%A7%E5%9B%9E%E6%BA%AF>
> **发布日期**：2026-02-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*之前原理听了个七八十,也动手操作试着回溯的几次,当时效果不错,但一段时间之后还是犯难生疏,特此Record一下.*

**实验情境(C++):**

```iseeu
#include <iostream>
#include <windows.h>

// 无参无返
void fun1()
{

}

int main()
{
	fun1();
	return 0;
}
```

以上是C++代码,一个简单的主函数调用fun1函数 (无参无返).

我们直接在fun1打断点 **(断电用×表示)**:

```iseeu
#include <iostream>
#include <windows.h>

// 无参无返
void fun1()
 ×{

    }

int main()
{
	fun1();
	return 0;
}
```

在反汇编中单步debug到图示位置:

![img](./images/01.webp)

此时的栈帧状态如图:

```iseeu
高地址
┌──────────────────────┐
│ main 的参数（如果有）│
├──────────────────────┤
│ 返回地址             │ ← [EBP + 4]
├──────────────────────┤
│ main 的 EBP           │ ← [EBP]
├──────────────────────┤
│ fun1 的局部变量       │ ← [EBP - 4] ...
└──────────────────────┘
低地址
```

此时的[EBP+4]这个存储的就是返回到main函数的返回地址.

![img](./images/02.webp)

查询004118e6h地址即为main的返回地址:

![img](./images/03.webp)

那么此时就到达了main函数中.

## ***三层及以上的嵌套调用(含main):***

```iseeu
#include <iostream>
#include <windows.h>
void fun2()
{

}
// 无参无返
void fun1()
{
	fun2();
}

int main()
{
	fun1();
	return 0;
}
```

此时我们在void fun2()下面一行打断点.Debug:

![img](./images/04.webp)

此时我们进入到fun2()函数中,此时的ESP寄存器中存储的是调用fun2()函数的函数的返回地址(**即返回到fun1()的地址**).

![img](./images/05.webp)
