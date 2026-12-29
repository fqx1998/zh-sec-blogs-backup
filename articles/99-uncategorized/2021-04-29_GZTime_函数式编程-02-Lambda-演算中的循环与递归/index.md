---
title: '函数式编程 | #02 | Lambda 演算中的循环与递归'
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2021/2ff32c0f
published_at: '2021-04-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习
- 数学
summary: 在 C 语言中，循环的实现是基于跳转指令以及状态存储的，对于 Lambda 演算而言这些是不存在的，那么我们如何实现循环呢？
license: 版权归原作者所有
content_hash: sha256:af66a89cf4211c6c277f6c7698d9ed245ba4b980ed2830e98642ee732c1cb4ad
---

> **原文标题**：函数式编程 | #02 | Lambda 演算中的循环与递归
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2021/2ff32c0f>
> **发布日期**：2021-04-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 函数式编程

目录

#00 | [初识 Lambda 演算](/posts/2021/e3c6ebb4)
#01 | [Lambda 演算中的自然数](/posts/2021/c34c1456)
#02 | [Lambda 演算中的循环与递归](/posts/2021/2ff32c0f)

## Lambda 演算 #02

在 C 语言中，循环的实现是基于跳转指令以及状态存储的，对于 Lambda 演算而言这些是不存在的，那么我们如何实现循环呢？

### 使用递归实现循环

在理论上而言，任何循环都可以重写为递归形式。我们可以考虑一个最简单的递归——它什么也不做，只是循环：

loop=looploop = looploop=loop

你可以试着去运行它：从左侧开始，于是你转到右侧，它要运行的依然是`loop`，所以回到左侧，不断继续下去……一直递归下去，然后——什么也不做。

这大概是最简单的递归的例子，那么下一个问题便是——我们如何在 Lambda 演算中去实现这种行为？这个问题的关键在于：如何将某一函数应用于自身。
首先，我们定义一个有趣的 Lambda 项：

ω:=λ x.x x\omega := \lambda \ x. x \ xω:=λ x.x x

它接受一个输入xxx，并将xxx应用到它自身，比如：

ω a=a aω I=I I=I\begin{align*} \omega \ a &= a \ a \\\\ \omega \ I &= I \ I = I \end{align*}ω aω I​=a a=I I=I​

现在，我们试着对ω\omegaω应用它自己：

loop:=ω ωloop := \omega \ \omegaloop:=ω ω

让我们看一下它做了些什么。直观上，可以看到这是将ω\omegaω应用于它自身。而对于ω\omegaω，它实际上也是这样做的——对于xxx，将其应用于自身。

让我们考虑一下真正去运行它，或者说，展开：

loop=ω ω=(λ x.x x) ω=ω ω=loop\begin{align*} loop &= \omega \ \omega \\\\ &= (\lambda \ x. x \ x) \ \omega \\\\ &= \omega \ \omega = loop \\\\ \end{align*}loop​=ω ω=(λ x.x x) ω=ω ω=loop​

结果又回到了起点，这意味着：我们已经创造出了“循环”——即使是最基本的——下一步我们考虑“递归”。

我们考虑一个算子recrecrec，他只需要做到如下一点：

rec f=f (rec f)rec \ f = f \ (rec \ f)rec f=f (rec f)

或者，也就是：

rec f=f (f (f (f (… ))))rec \ f = f \ (f \ (f \ (f \ (\dots))))rec f=f (f (f (f (…))))

这是一个最基本的递归函数，也是可以得到的最基本的递归函数，任何其他的递归函数均可以通过它来得到。所以，如果我们可以在 Lambda 演算中实现它，我们理论上就可以实现任意其他的递归函数——并且让它们实际做点什么。

### Y-Combinator

在数学函数中我们定义不动点为xxx，它满足：f(x)=xf(x) = xf(x)=x

类似的，在 Lambda 演算中，如果xxx与F(x)F(x)F(x)是**β\betaβ等价**的，那么xxx称为FFF的不动点。

**β\betaβ 等价**的本质上是函数调用——其实你已经使用了很多很多次了，比如 I II \ II I 就与III是 **β\betaβ 等价**的。

回过头来看recrecrec算子的定义——如果将rec frec \ frec f视为一项，我们想要找到的：

rec f=f (rec f)rec \ f = f \ (rec \ f)rec f=f (rec f)

就是fff的不动点——因此，我们称recrecrec为**不动点算子 (Fixed-Point combinator)**，它可以作用于任意的fff，并使得rec frec \ frec f是其不动点。

借助之前关于循环的思想，可以试着自己构造一个不动点算子，我们看一下最为著名的一个，**Y-Combinator**：

Y:=λf.(λx.f(x x))(λx.f(x x))Y := \lambda f. (\lambda x. f(x \ x))(\lambda x. f(x \ x))Y:=λf.(λx.f(x x))(λx.f(x x))

它是由美国的一个叫做 Haskell Curry 的数学家发明的，并且用他的名字命名了一种函数式编程语言：Haskell。

至此，利用 Lambda 演算进行递归的基础便告一段落。简而言之，我们的思想是利用规约——或者说函数调用的过程，在其中复制自身，来达到的递归操作。

不妨用一个简单的阶乘函数举例：

```python
def fact(n):
    return 1 if n == 1 else n * fact(n - 1)
```

定义：

base=λf. λn. (IsZero n) 1 (mult n (f (pred n)))fact=Y base=base (Y base)=base (base (base (… )))\begin{align*} base &= \lambda f. \ \lambda n. \ (IsZero \ n) \ 1 \ (mult \ n \ (f \ (pred \ n))) \\\\ fact &= Y \ base = base \ (Y \ base) = base \ (base \ (base \ (\dots))) \end{align*}basefact​=λf. λn. (IsZero n) 1 (mult n (f (pred n)))=Y base=base (Y base)=base (base (base (…)))​

我们尝试计算一下，为了便于识别，我将每一步最顶级basebasebase中的fff所对应的参数标为红色：

fact 3=base (base (base (base (… )))) 3=mult 3 (base (base (base (… ))) 2)=mult 3 (mult 2 (base (base (… )) 1))=mult 3 (mult 2 (mult 1 (base (… ) 0)))=mult 3 (mult 2 (mult 1 1))=6\begin{align*} fact \ 3 &= base \ {\color{red}(base \ (base \ (base \ (\dots))))} \ 3\\\\ &= mult \ 3 \ (base \ {\color{red}(base \ (base \ (\dots)))} \ 2) \\\\ &= mult \ 3 \ (mult \ 2 \ (base \ {\color{red}(base \ (\dots))} \ 1)) \\\\ &= mult \ 3 \ (mult \ 2 \ (mult \ 1 \ (base \ {\color{red}(\dots)} \ 0 ))) \\\\ &= mult \ 3 \ (mult \ 2 \ (mult \ 1 \ 1)) \\\\ &= 6 \end{align*}fact 3​=base (base (base (base (…)))) 3=mult 3 (base (base (base (…))) 2)=mult 3 (mult 2 (base (base (…)) 1))=mult 3 (mult 2 (mult 1 (base (…) 0)))=mult 3 (mult 2 (mult 1 1))=6​

**Prefect!**

而除了 Y-Combinator 之外，还有一些不动点组合子：

X:=λf. (λx. x x)(λx. f (x x))Θ:=(λx y. y (x x y)) (λx y. y (x x y))\begin{align*} X &:= \lambda f. \ (\lambda x. \ x \ x)(\lambda x. \ f \ (x \ x)) \\\\ \Theta &:= (\lambda x \ y. \ y \ (x \ x \ y))\ (\lambda x \ y. \ y \ (x \ x \ y)) \end{align*}XΘ​:=λf. (λx. x x)(λx. f (x x)):=(λx y. y (x x y)) (λx y. y (x x y))​

另外，其实你可以利用 JS 以很类似的方式去编写一个阶乘：

```javascript
var Y = (f) => ((x) => x(x))((y) => f((x) => y(y)(x)));
var fac = Y((f) => (n) => (n > 1 ? n * f(n - 1) : 1));

fac(6);
720;
```

## 小插曲

在 Reference.5 的评论区我看到了如下的内容：

‘if you want to learn more about the y combinator you can look online’
**look online**
**find this video**

这是学到精髓了（确信。

---

**未完待续…**

## Reference

1. [Functional programming - Wikipedia](https://en.wikipedia.org/wiki/Functional_programming)
2. [Lambda calculus - Wikipedia](https://en.wikipedia.org/wiki/Lambda_calculus)
3. [λ\lambdaλ演算 - 函数式语言的起源 - 知乎](https://zhuanlan.zhihu.com/p/164700404)
4. [神奇的λ\lambdaλ演算 - 简书](https://www.jianshu.com/p/e7db2f50b012)
5. [Essentials: Functional Programming’s Y Combinator - Computerphile](https://youtu.be/9T8A89jgeTI)
6. [Fixed-point combinator - Wikipedia](https://en.wikipedia.org/wiki/Fixed-point_combinator)
