---
title: 我踩过的c++的坑 续
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/%E6%88%91%E8%B8%A9%E8%BF%87%E7%9A%84c%E7%9A%84%E5%9D%91%E7%BB%AD
published_at: '2019-06-06'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 发表于 2019-06-6 更新于 2023-04- 22 作者 mian 56 分钟 阅读 之前我写过一篇长期更新的《我踩过的c++的坑》，因为时间很长，文章太长了，查看起来太麻烦了，所以以后遇到的坑都记在这篇续里 旧文链接
  持续更新 今天写了一个这样的函数 这样的代码显然是错误的，因为右值引用实际上也是一种引用，而...
license: 版权归原作者所有
content_hash: sha256:248d847a3504e006141c25810354fa3d4a4a855ac3730d87922f496b5c4f62de
---

> **原文标题**：我踩过的c++的坑 续
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/%E6%88%91%E8%B8%A9%E8%BF%87%E7%9A%84c%E7%9A%84%E5%9D%91%E7%BB%AD>
> **发布日期**：2019-06-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2019-06-6*

更新于
*2023-04-
22*

作者
*mian*

*5~6 分钟*
阅读

之前我写过一篇长期更新的《我踩过的c++的坑》，因为时间很长，文章太长了，查看起来太麻烦了，所以以后遇到的坑都记在这篇续里

[旧文链接](https://www.intmian.com/2018/07/21/%E6%88%91%E8%B8%A9%E8%BF%87%E7%9A%84c++%E7%9A%84%E5%9D%91/)

**持续更新**

## 关于返回右值引用或使用移动语义可能会导致的问题

今天写了一个这样的函数

```c++
T&& f()
{
    T t;
    //...
    return move(t);
}
```

这样的代码显然是错误的，因为右值引用实际上也是一种引用，而返回一个临时变量的引用是会出问题的。可以通过编译但是退出f时会报错（在vs2019上，理论上也有可能返回不正确的临时堆栈内容）。

以下的代码才是正确的演示，只要不反回临时变量的都行。

```c++
template<class S>
S&& forward(typename remove_reference<S>::type& a) noexcept
{
  return static_cast<S&&>(a);
}
```

可以看出来我的目的是为了避免一次拷贝。

但是这样的代码也是错的。

```c++
T f()
{
    T t;
    //...
    return move(t);
}
```

因为

实际上这种是不需要的。因为编译器会做返回值优化（Return Value Optimization）。在C++11标准中有如下规定：

> When the criteria for elision of a copy operation are met or would be met save for the fact that the source object is a function parameter, and the object to be copied is designated by an lvalue, overload resolution to select the constructor for the copy is ﬁrst performed as if the object were designated by an rvalue.

直接return x;是NRVO支持的一种用例场景，可以做到多余的拷贝构造。编译器会自己选择使用拷贝构造还是move构造函数。

但是如果用std::move(x);那么可能会带来额外的影响：可能会阻止NRVO。也就是说可能需要额外的开销来执行move语义。

> 学艺不精，哎。一直没有研究过右值作为返回值，今天出问题了。以后学东西还是要实践同行。

## 函数形参中的左值引用不能置入匿名变量（不会自动折叠）

例

```c++
void fun(T& t);
func(T());
```

T()不会自动折叠T&

只能这样写

```c++
auto t = T()
void fun(T& t);
func(t);
```

## 头文件中不能出现定义

只能出现声明哦，不然一定会出现链接问题。

像是全局变量应该在头文件中

```c
extern T t;
```

.cpp中

```c
T t = t0;
```

## 匿名对象就是右值，不能传入左值引用中

像是`T(arg...)`这样的匿名对象本质上和`1` `1.0`这样的数值常量差不多。如果你的函数参数是 `const T&` 或 `T&`，的话是不能正常调用的。事实上不能通过编译。因为在调用函数后匿名对象就析构了，然后函数里传进去的引用就没有意义了。

正确的函数格式

```c
void func(T t);

void func(T&& t);
```

[从零开始的编程之路](/categories/从零开始的编程之路)

[编程](/tags/编程)[c++](/tags/c)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[11月 8, 2019

#### 右值、右值引用、移动语义与完美转发](/archives/%E5%8F%B3%E5%80%BC%E5%8F%B3%E5%80%BC%E5%BC%95%E7%94%A8%E7%A7%BB%E5%8A%A8%E8%AF%AD%E4%B9%89%E4%B8%8E%E5%AE%8C%E7%BE%8E%E8%BD%AC%E5%8F%91)

[9月 23, 2019

#### leetcode contest 155 writeup](/archives/leetcodecontest155writeup)

[9月 20, 2019

#### leetcode contest 154 writeup](/archives/leetcodecontest154writeup)

[下一篇

C++ 中的多返回值的实现](/archives/c%E4%B8%AD%E7%9A%84%E5%A4%9A%E8%BF%94%E5%9B%9E%E5%80%BC%E7%9A%84%E5%AE%9E%E7%8E%B0)
[上一篇

leetcode contest 151 writeup](/archives/leetcodecontest151writeup)
