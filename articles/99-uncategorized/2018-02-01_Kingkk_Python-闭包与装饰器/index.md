---
title: Python-闭包与装饰器
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/02/python%E9%97%AD%E5%8C%85%E4%B8%8E%E8%A3%85%E9%A5%B0%E5%99%A8
published_at: '2018-02-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '讲闭包前先说一下在函数内部，返回一个函数 def lazysum(args): def sum(): ax = 0 for n in args: ax = ax + n return ax return sum f = lazysum(1,3,5,7,9)
  利用返回的函数，可以在后期使用 f() 这里我们可以看到，la...'
license: 版权归原作者所有
content_hash: sha256:dc4afb0f82de1da59691492cc8c434ea4306535452b62fef11e427a476ff4bca
---

> **原文标题**：Python-闭包与装饰器
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/02/python%E9%97%AD%E5%8C%85%E4%B8%8E%E8%A3%85%E9%A5%B0%E5%99%A8>
> **发布日期**：2018-02-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 闭包

讲闭包前先说一下在函数内部，返回一个函数

def lazy_sum(*args):
 def sum():
 ax = 0
 for n in args:
 ax = ax + n
 return ax
 return sum

f = lazy_sum(1,3,5,7,9)

利用返回的函数，可以在后期使用

f()

> > > 25

这里我们可以看到，lazy_sum中传入的值，可以在sum()函数中，使用，并且不用再次赋值，返回sum函数时，那些变量都暂时保存在返回的函数中，这被称为**闭包**

- 每次调用都会返回一个新的函数
- 返回的函数并没有立刻执行，而是直到调用了f()才执行

---

#### 关于闭包的重新解读

由于最近在读fluent python这本书，里面也有提到闭包，其实之前对闭包的概念也有点模糊，今天重新解读了下。 先看两段代码示例

![](http://blog.kingkk.com/wp-content/uploads/2018/03/b68ebeff95290ece093e4496cb8a208b.png)

![](http://blog.kingkk.com/wp-content/uploads/2018/03/6ba7a95e7fac5d996820e3673ccd354c.png)

 这里两段代码的区别就在于t这个集合的位置不同 当t放在B函数之中时（示例1），两次调用c都会初始化t这个集合，重新开始添加元素 然而当t在函数B之外，与B一同在A函数下时（示例2），第二次调用t这个集合就会在之前第一次调用的基础上，进行添加 **因为在后期的执行c函数时，是不断执行A()所返回的B函数，A不会再次执行，而B会在每次调用时反复执行。** B函数的闭包延伸到了B函数的作用域之外，使得**仍能反复使用一些曾经操作过的变量（如t）**

### ![](http://blog.kingkk.com/wp-content/uploads/2018/03/42373f70cbbc15ec35a98182d25f8d3e.png)

### 装饰器

装饰器的本意是为了不改变原有函数，并在其基础上增添额外功能 例如：

def now():
 import time
 print(time.ctime())

Sat Feb 10 15:03:48 2018

在装上某个我们自定义装饰器之后

@log
def now():
 import time
 print(time.ctime())

func’s name is now():
Sat Feb 10 15:06:38 2018

如下为之前事例中log函数的定义

def log(func):
 def wrapper(*args, **kw):
 print(‘func\‘s name is %s():’ % func.__name__)
 return func(*args, **kw)
 return wrapper

通过闭包，返回一个函数，并在该函数之前添加我们所想要执行的代码 在函数前加上**@log**，等价于执行了  **now = log(now)** 若想要增加的功能需要输入变量，则需要三层嵌套的闭包

def log(myname):
 def wrapper1(func):
 def wrapper2(*args, **kw):
 print(‘[call %s]func\‘s name is %s():’ % (myname,func.__name__))
 return func(*args, **kw)
 return wrapper2
 return wrapper1

@log(log.__name__)
def now():
 import time
 print(time.ctime())

now()

[call log]func’s name is now():
Sat Feb 10 15:19:08 2018

添加**@log(log.__name__)**等价于执行了**now =log(log.__name__).(now)** 需要注意的是log函数最后返回的其实是wrapper2，所以一些自身的属性，如__name__等也变成wrapper2了，所以增加如下语句

**import functools**
def log(func):
 [**@functools.wraps](mailto:**@functools.wraps)(func)
* *def wrapper(\*args, **kw):
 print(‘func\‘s name is %s():’ % func.__name__)
 return func(*args, **kw)
 return wrapper

**import functools**
def log(myname):
 def wrapper1(func):
 [**@functools.wraps](mailto:**@functools.wraps)(func)* *def wrapper2(\*args, **kw):
 print(‘[call %s]func\‘s name is %s():’ % (myname,func.__name__))
 return func(*args, **kw)
 return wrapper2
 return wrapper1

---

- [← Previous Post](/2018/02/python多进程与多线程/ "Python-多进程与多线程")
- [Next Post →](/2018/02/python迭代器与生成器/ "Python-迭代器与生成器")

##### [FEATURED TAGS](/tags/)

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
