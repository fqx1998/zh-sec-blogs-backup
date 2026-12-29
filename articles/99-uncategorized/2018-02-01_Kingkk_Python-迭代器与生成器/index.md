---
title: Python-迭代器与生成器
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/02/python%E8%BF%AD%E4%BB%A3%E5%99%A8%E4%B8%8E%E7%94%9F%E6%88%90%E5%99%A8
published_at: '2018-02-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '可以被for循环，但是不能被next调用 如：list、tuple、set、dict以及生成器等 可以被for循环，并可以通过next调用下一个值 如：range()等可以被next()调用的对象 通过yield不断生成数据，并通过next不断调用
  def myfun(): for x in range(5): yie...'
license: 版权归原作者所有
content_hash: sha256:fa164bc71ec5df95c339e3ad0c05915ea85329e2ba5b7e1c7b6468b372399876
---

> **原文标题**：Python-迭代器与生成器
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/02/python%E8%BF%AD%E4%BB%A3%E5%99%A8%E4%B8%8E%E7%94%9F%E6%88%90%E5%99%A8>
> **发布日期**：2018-02-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 迭代器（Iterable）

可以被for循环，但是不能被next调用 如：list、tuple、set、dict以及生成器等

### 生成器（Iterator）

可以被for循环，并可以通过next调用下一个值 如：range()等可以被next()调用的对象

##### tips:生成器属于迭代器，但迭代器不一定是生成器

---

### 详解生成器：

**通过yield不断生成数据，并通过next不断调用**

def myfun():
 for x in range(5):
 yield i

mf = myfun()

> > > next(k)
> > 0
> > > next(k)
> > 1
> > > next(k)
> > 2
> > > next(k)
> > 3
> > > next(k)
> > 4
> > > next(k)
> > 5
> > > next(k)
> > Traceback (most recent call last):
> >  File ““, line 1, in
> > StopIteration

通过next()不断获取下一个值，直至获取完毕时，抛出一个StopIteration异常 本质是每调用一次next()函数之后，生成器函数开始执行，碰到yield函数时生成一个量，然后停止，再次next时，从上次停止的地方开始执行，直至遇到下一个yield

> > > def myfun():
> > … yield “step:1”
> > … yield “step:2”
> > … yield “step:3”

> > > mf = myfun()

> > > next(mf)
> > ‘step:1’
> > > next(mf)
> > ‘step:2’
> > > next(mf)
> > ‘step:3’

##### 用“列表生成式”生成一个生成器

g = (x**2 for x in range(10))

for x in g:
 print(x)

0
1
4
9
16
25
36
49
64
81

---

- [← Previous Post](/2018/02/python闭包与装饰器/ "Python-闭包与装饰器")
- [Next Post →](/2018/02/python函数参数/ "Python-函数参数")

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
