---
title: 扩展欧几里得
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2018/b92b47a1
published_at: '2018-10-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习
- 算法
summary: 从欧几里得讲起…… 欧几里得的辗转相除法计算的是两个自然数 a 和 b 的最大公约数 g，意思是能够同时整除 a 和 b 的自然数中最大的一个。 两个数的最大公约数通常写成 GCD(a, b)，或者简写成 (a, b)。 (Greatest
  Common Divisor)
license: 版权归原作者所有
content_hash: sha256:386c044f87ac50a3b79126794f091169d3cd1c6f2366abcb37727bc817542461
---

> **原文标题**：扩展欧几里得
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2018/b92b47a1>
> **发布日期**：2018-10-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 从欧几里得讲起……

欧几里得的辗转相除法计算的是两个自然数 a 和 b 的最大公约数 g，意思是能够同时整除 a 和 b 的自然数中最大的一个。
两个数的最大公约数通常写成 GCD(a, b)，或者简写成 (a, b)。
(Greatest Common Divisor)

### 计算方法……辗转相除！

作为数论中一个很基础的内容，它的形式很漂亮，代码也很干净。

gcd(a,b)=gcd(b,agcd(a,b) = gcd(b,a % b)gcd(a,b)=gcd(b,a

#### 证明过程

令r=ar = a % br=a则有a=k×b+ra = k \times b + ra=k×b+r故可知r=a−k×br = a - k \times br=a−k×b
现假设ddd是aaa,bbb的一个公约数
则有d∣ad|ad∣a , d∣bd|bd∣b

又由上式可得d∣(a−k×b)d|(a - k \times b)d∣(a−k×b)即d∣r  ⟺  d∣(ad|r \iff d|(a%b)d∣r⟺d∣(a
由此证明ddd也是bbb和(a(a%b)(a的公约数
即gcd(a,b)=gcd(b,a%b)gcd(a,b) = gcd(b,a\%b)gcd(a,b)=gcd(b,a%b)

注:d∣ad|ad∣a表示ddd整除aaa

#### 代码实现

```cpp
long long gcd(long long a,long long b)
{   return b == 0 ? a : gcd(b,a%b); }
```

### 贝祖等式……问题的开端！

贝祖等式 (又称裴蜀等式) 是一个形如ax+by=max + by = max+by=m的方程。
而有整数解(x,y)  ⟺  m=k×gcd(a,b),k∈Z(x,y) \iff m = k \times gcd(a,b) , k \in \mathbb Z(x,y)⟺m=k×gcd(a,b),k∈Z。
裴蜀等式有解时必然有无穷多个解。

*补充：特别的，ax+by=1  ⟺  gcd(a,b)=1ax + by = 1 \iff gcd(a,b)=1ax+by=1⟺gcd(a,b)=1*

而利用辗转相除法可以得到这一方程的整数特解。
而且不难发现，大多数情况下xxx和yyy总是一正一负。

#### 一段巧妙的证明

从ax+by=gcd(a,b)ax + by = gcd(a,b)ax+by=gcd(a,b)开始……
由于~~长得漂亮~~对称的结构，我们不妨设a>ba \gt ba>b

- 当b=0b = 0b=0时，gcd(a,b)=agcd(a,b) = agcd(a,b)=a这个时候我们的等式就变成了ax=aax = aax=a的形态不难看出这时候的一组解(x,y)=(1,0)(x,y) = (1,0)(x,y)=(1,0)
- 当b≠0b \not= 0b=0时候，我们可以得到
  ax1+by1=gcd(a,b)ax_1 + by_1 = gcd(a,b)ax1​+by1​=gcd(a,b)
  bx2+(a%b)y2=gcd(b,a%b)bx_2 + (a\%b)y_2 = gcd(b,a\%b)bx2​+(a%b)y2​=gcd(b,a%b)
  又由于gcd(a,b)=gcd(b,a%b)gcd(a,b) = gcd(b,a\%b)gcd(a,b)=gcd(b,a%b)
  所以有ax1+by1=bx2+(a%b)y2ax_1 + by_1 = bx_2 + (a\%b)y_2ax1​+by1​=bx2​+(a%b)y2​
  定义可得a%b=a−⌊ab⌋×ba\%b = a - \lfloor {\cfrac{a}{b}} \rfloor \times ba%b=a−⌊ba​⌋×b将其带入上式

  ax1+by1=bx2+(a−⌊ab⌋×b)y2ax_1 + by_1 = bx_2 + (a - \lfloor {\cfrac{a}{b}} \rfloor \times b)y_2ax1​+by1​=bx2​+(a−⌊ba​⌋×b)y2​

  ax1+by1=bx2+ay2−(⌊ab⌋×b)y2ax_1 + by_1 = bx_2 + ay_2 - (\lfloor {\cfrac{a}{b}} \rfloor \times b)y_2ax1​+by1​=bx2​+ay2​−(⌊ba​⌋×b)y2​

  由aaa和bbb的对应系数相等，所以可推出
  x1=y2x_1 = y_2x1​=y2​
  y1=x2−⌊ab⌋y2y_1 = x_2 - \lfloor {\cfrac{a}{b}} \rfloor y_2y1​=x2​−⌊ba​⌋y2​

综上，我们推导出了求该等式特解的边界条件和递推过程。

#### 代码实现

注意 gcd , x , y 变量均使用引用传参，这是为了每一步都能改变原始数据。

```cpp
void exgcd(long long a, long long b, long long &gcd, long long &x, long long &y)
{
    if (b == 0)
    {
        gcd = a;
        x = 1;
        y = 0;
        return;
    }
    exgcd(b, a % b, gcd, x, y);
    long long xt = x, yt = y;
    x = yt;
    y = xt - a / b * yt;
    return;
}
```

### 应用举例

求解同余方程的最小正整数解ax≡1(mod  b)ax \equiv 1 (\mod b)ax≡1(modb),给出aaa和bbb。

#### 分析

ax≡1(mod  b)  ⟺  ax+by=1ax \equiv 1 (\mod b) \iff ax + by = 1ax≡1(modb)⟺ax+by=1
其中yyy是我们引入的一个整数而且十有八九应该是负数。
但是有一个问题，ax+by=1ax + by = 1ax+by=1又不是ax+by=gcd(a,b)ax + by = gcd(a,b)ax+by=gcd(a,b)
这是怎么牵扯上关系的呢？~~还不是你乱点鸳鸯谱~~

由最大公约数的定义，总有a∣gcd(a,b)a|gcd(a,b)a∣gcd(a,b)而且b∣gcd(a,b)b|gcd(a,b)b∣gcd(a,b)
如果有x,y∈Zx,y \in \mathbb Zx,y∈Z则必定(ax+by)∣gcd(a,b)(ax + by)|gcd(a,b)(ax+by)∣gcd(a,b)
即若有ax+by=max + by = max+by=m则m∣gcd(a,b)m|gcd(a,b)m∣gcd(a,b)
当m=1m=1m=1时，就有1∣gcd(a,b)1|gcd(a,b)1∣gcd(a,b)
故而gcd(a,b)gcd(a,b)gcd(a,b)就只能等于111了

但是我们求出的xxx十有八九是负数也有可能太大，怎么得到最小正整数解呢？
ax+by=1ax + by = 1ax+by=1
ax+by+k×ab−k×ab=1ax + by + k \times ab - k \times ab= 1ax+by+k×ab−k×ab=1
a(x+kb)+b(y−ka)=1a(x + kb) + b(y - ka)= 1a(x+kb)+b(y−ka)=1
故而我们使用(x′%b+b)%b(x' \% b + b)\%b(x′%b+b)%b的方式计算最终结果

> 这里一开始我不太明白
> 后来想想，我们要求的是x′x'x′在加上kkk个bbb之后最小的整数结果
> 前提:x′<0,b>0x' \lt 0, b \gt 0x′<0,b>0
> 由x′%bx'\%bx′%b可以将其结果限制在[−b,0][-b,0][−b,0]
> 当−b<x′%b<0-b \lt x'\%b \lt 0−b<x′%b<0时候加bbb便是最终结果了
> 当x′x'%b = 0x′时候加bbb再对bbb取模便是 0 不会出现错误

这里涉及到负数的取模运算，但这个计算的结果是百家争鸣的，我们先以 C++ 中的结果为准
在 C++ 中，有−7%3=−1-7 \% 3 = -1−7%3=−1
以a=3,b=10a = 3, b = 10a=3,b=10为例解得x=−3,y=1x = -3,y = 1x=−3,y=1
计算得到(−3%10+10)%10=7(-3 \% 10 + 10) \% 10 = 7(−3%10+10)%10=7

#### 代码实现

```cpp
void exgcd(long long a, long long b, long long &gcd, long long &x, long long &y)
{
    if (b == 0)
    {
        gcd = a;
        x = 1;
        y = 0;
        return;
    }
    exgcd(b, a % b, gcd, x, y);
    long long xt = x, yt = y;
    x = yt;
    y = xt - a / b * yt;
    return;
}
int main()
{
    long long a,b;
    long long g,x,y;
    cin >> a >> b;
    exgcd(a,b,g,x,y);
    x = (x % b + b)%b;
    cout << x << endl;
    return 0;
}
```
