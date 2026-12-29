---
title: 快速幂
author: xyy9233
blog_name: 求知欲，好奇心，勇毅前行
blog_url: https://xyy9233.github.io/
source_url: https://xyy9233.github.io/2022/10/15/kuai-su-mi-qu-yu-yun-suan
published_at: '2022-10-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 快速幂
- 求知欲
- 好奇心
- 勇毅前行
summary: 快速幂|取余运算题目描述给你三个整数 $a,b,p$，求 $a^b \bmod p$。 输入格式输入只有一行三个整数，分别代表 $a,b,p$。 输出格式输出一行一个字符串 a^b mod p=s，其中 $a,b,p$ 分别为题目给定的值，
license: 版权归原作者所有
content_hash: sha256:1ac6be6e002730d083344d2f8d9c09e3844e3b222740034a18d9ed763454c1b6
---

> **原文标题**：快速幂
> **作者 / 博客**：xyy9233（[求知欲，好奇心，勇毅前行](https://xyy9233.github.io/)）
> **原文链接**：<https://xyy9233.github.io/2022/10/15/kuai-su-mi-qu-yu-yun-suan>
> **发布日期**：2022-10-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[算法](/tags/%E7%AE%97%E6%B3%95/)

发布日期:   2022-10-15

---

# 快速幂|取余运算

## 题目描述

给你三个整数 $a,b,p$，求 $a^b \bmod p$。

## 输入格式

输入只有一行三个整数，分别代表 $a,b,p$。

## 输出格式

输出一行一个字符串 `a^b mod p=s`，其中 $a,b,p$ 分别为题目给定的值， $s$ 为运算结果。

## 样例 #1

### 样例输入 #1

```
2 10 9
```

### 样例输出 #1

```
2^10 mod 9=7
```

## 提示

**样例解释**

$2^{10} = 1024$，$1024 \bmod 9 = 7$。

**数据规模与约定**

对于 $100%$ 的数据，保证 $0\le a,b < 2^{31}$，$a+b>0$，$2 \leq p \lt 2^{31}$。

---

## 学习，快速幂入门框：

- #### 取余运算：

  - 递归：

```c++
long long binpow(long long a, long long b) {
  if (b == 0) return 1;
  long long res = binpow(a, b / 2);
  if (b % 2)
    return res * res * a;
  else
    return res * res;
}
```

- - #### while

```c++
long long binpow(long long a, long long b) {
  long long res = 1;
  while (b > 0) {
    if (b & 1) res = res * a;
    a = a * a;
    b >>= 1;
  }
  return res;
}
```

~~**没看懂，先放着：**~~

---

*文章作者:* [W3nL0u](/about)

*文章链接:* <https://github.com/xyy9233/xyy9233.github.io.git/2022/10/15/kuai-su-mi-qu-yu-yun-suan/>

*版权声明:* 本博客所有文章除特別声明外，均采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh) 许可协议。转载请注明来源 [W3nL0u](/about) !

[算法](/tags/%E7%AE%97%E6%B3%95/)

上一篇

[![党课学习（近现代史）](./images/01.webp)

 党课学习（近现代史）](/2023/01/05/dang-ke-xue-xi-jin-xian-dai-shi/)

2023-01-05  W3nL0u

[思修](/tags/%E6%80%9D%E4%BF%AE/)

下一篇

[![TwT!!2024招新小游戏wp](./images/02.webp)

 TwT!!2024招新小游戏wp](/2000/04/13/twtwp/)

This blog is encrypted.

2000-04-13  W3nL0u

[CTF](/tags/CTF/)

目录
