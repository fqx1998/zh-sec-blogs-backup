---
title: 谈谈闭包
author: BeaCox
blog_name: BeaCox's Blog
blog_url: https://blog.beacox.space/
source_url: https://blog.beacox.space/posts/closure
published_at: '2022-11-10'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- javascript
- python
summary: tech & life
license: 版权归原作者所有
content_hash: sha256:3875dbc00f1f08b3d46fae189835f5d2ac06de7b8f6ee0d00261a0b893bb2863
---

> **原文标题**：谈谈闭包
> **作者 / 博客**：BeaCox（[BeaCox's Blog](https://blog.beacox.space/)）
> **原文链接**：<https://blog.beacox.space/posts/closure>
> **发布日期**：2022-11-10 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在学习JS的过程中，我遇到了闭包这个概念，当时并没有在意。直到最近我开始自学python，在廖雪峰老师的python教程中又一次看到了这个名词，我才意识到闭包其实是一个重要的概念，或者说特性，许多高级语言支持闭包（比如近些年比较火的Go语言）。于是我查看了相关文档、教程，打算谈谈我对闭包的一些认识。

## 闭包的定义 [#](#%e9%97%ad%e5%8c%85%e7%9a%84%e5%ae%9a%e4%b9%89)

闭包有许多不同的定义，个人认为最简洁而达意的是[MDN](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Closures#%E9%97%AD%E5%8C%85)对于闭包的定义：

> **闭包**（closure）是一个函数以及其捆绑的周边环境状态（**lexical environment**，**词法环境**）的引用的组合。换而言之，闭包让开发者可以从内部函数访问外部函数的作用域。

## 词法环境 [#](#%e8%af%8d%e6%b3%95%e7%8e%af%e5%a2%83)

维基百科这样描述闭包中的词法环境：

> 环境里是若干对符号和值的对应关系，它既要包括[约束变量](https://zh.wikipedia.org/wiki/%e7%ba%a6%e6%9d%9f%e5%8f%98%e9%87%8f)（该函数内部绑定的符号），也要包括[自由变量](https://zh.wikipedia.org/wiki/%e8%87%aa%e7%94%b1%e5%8f%98%e9%87%8f)（在函数外部定义但在函数内被引用），有些函数也可能没有自由变量。

简单来说，词法环境包含两部分：

- 环境记录：存储符号-值对
- 对外部环境的引用：对父级词法环境的引用。

也就是说，一个函数的词法环境包含了在函数中的符号定义和函数外部的词法环境。考虑如下python代码：

```python
def init():
    name = "BeaCox"
    def displayName():
        greeting = "Hello"
        print(greeting+', '+name)
    displayName()
init()
```

`displayName`函数的词法环境包含了环境记录（`greeting`的符号-值对）以及对外部环境的引用（`name`和`displayName`的符号-值对），这也就是在`displayName`函数中可以访问`name`变量的原因。执行`displayName`函数，其实就是创建了一个闭包。

## 使用闭包 [#](#%e4%bd%bf%e7%94%a8%e9%97%ad%e5%8c%85)

看完上面的例子，好像有点迷糊了：这不就是“内层作用域可以访问外层作用域的变量”吗？C++不支持闭包，不也能完成上面的工作吗？这是因为上面的例子并没有展示出闭包函数与词法环境**捆绑**的特性。将上面的代码稍加改动：

```python
def init():
    name = "BeaCox"
    def displayName():
        greeting = "Hello"
        print(greeting+', '+name)
    return displayName
outsideDisplay=init()
outsideDisplay()
```

这段代码与上面不同的地方在于，`displayName`函数并不在`init`函数中执行，而是作为返回值，在`init`函数外部，有一个`outsideDisplay`接收了这个返回值。
如果我们从C++的思想来考虑这段代码，会发现：在`init`函数执行完后，局部变量`name`已经被回收，这时候`outsideDisplay`中`name`变量是没有被定义的，这段代码应该不能正常运行。
然而，我们运行这段python程序后会发现，终端正常输出`Hello, BeaCox`，这就是闭包的魔力！

这段程序之所以正常运行的原因，就是`python`中返回函数会形成闭包。闭包是由函数以及声明该函数的词法环境组合而成的。该环境包含了这个闭包创建时作用域内的任何局部变量。在本例子中，`outsideDisplay` 是执行 `init` 时创建的 `displayName` 函数实例的引用。`displayName` 函数和其捆绑的**词法环境**（变量 `name` 存在于其中）的引用形成了一个闭包，因此`init`函数执行完毕后，该词法环境没有消失，变量`name`也没有被回收。因此，当 `outsideDisplay` 被调用时，变量 `name` 仍然可用，程序能够正确运行。

## 闭包的用途 [#](#%e9%97%ad%e5%8c%85%e7%9a%84%e7%94%a8%e9%80%94)

### 模拟公有成员函数对私有变量的操作 [#](#%e6%a8%a1%e6%8b%9f%e5%85%ac%e6%9c%89%e6%88%90%e5%91%98%e5%87%bd%e6%95%b0%e5%af%b9%e7%a7%81%e6%9c%89%e5%8f%98%e9%87%8f%e7%9a%84%e6%93%8d%e4%bd%9c)

读完上述代码不难发现，`outsideDisplay`函数在`init`函数外部调用，但却访问到了`init`函数内部的变量。这与C++中，调用类的公有成员函数来操作类的私有变量非常相似。与C++不同，python不存在严格意义上的私有变量，python通过以双下划线为开头来命名变量的方式，实现的是一种伪私有变量，它**不应该**被从外部访问，而不是**不能**被从外部访问。python、JavaScript等不支持严格私有变量的语言可以通过创建闭包来模拟公有成员函数对私有变量的操作

### 创建一个生命周期极长的局部变量 [#](#%e5%88%9b%e5%bb%ba%e4%b8%80%e4%b8%aa%e7%94%9f%e5%91%bd%e5%91%a8%e6%9c%9f%e6%9e%81%e9%95%bf%e7%9a%84%e5%b1%80%e9%83%a8%e5%8f%98%e9%87%8f)

观察上述例子，`outsideDisplay`函数可以继续重复运行，直到整个程序终止。也就是说`name`变量直到程序运行结束之前，都一直存在于内存中。听起来貌似很像全局变量，但这个变量却是一个局部变量。仅这个程序而言，这个变量只能被`outsideDisplay`函数和`init`函数访问。

## 闭包可能导致的问题 [#](#%e9%97%ad%e5%8c%85%e5%8f%af%e8%83%bd%e5%af%bc%e8%87%b4%e7%9a%84%e9%97%ae%e9%a2%98)

### 内存泄漏 [#](#%e5%86%85%e5%ad%98%e6%b3%84%e6%bc%8f)

> *内存泄漏*（Memory Leak）是指程序中已动态分配的堆内存由于某种原因程序未释放或无法释放，造成系统内存的浪费，导致程序运行速度减慢甚至系统崩溃等严重后果。

上文提到，闭包可以创建一个生命周期极长（直到程序运行结束前始终留存在内存中）的变量，如果这样的变量过多，就会导致程序运行速度减慢甚至系统崩溃。

### 在循环中创建闭包导致意料之外的错误 [#](#%e5%9c%a8%e5%be%aa%e7%8e%af%e4%b8%ad%e5%88%9b%e5%bb%ba%e9%97%ad%e5%8c%85%e5%af%bc%e8%87%b4%e6%84%8f%e6%96%99%e4%b9%8b%e5%a4%96%e7%9a%84%e9%94%99%e8%af%af)

廖雪峰老师的python教程中给出了一个这样的例子：

```python
def count():
    fs = []
    for i in range(1, 4)://i从1到3
        def f():
             return i*i
        fs.append(f)
    return fs

f1, f2, f3 = count()
```

这段程序的期望目标是f1, f2, f3分别返回1，4，9。实际返回9, 9, 9。这是因为每个`f()`函数捆绑外部词法环境中的`i`是对`i`的引用，在`return fs`之前，`i`已经变成3了，因此每个`f()`函数返回的都是`3*3`。

因此，要尽量避免在循环中创建闭包。如若必需，务必要谨慎！
