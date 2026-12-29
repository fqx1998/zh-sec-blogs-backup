---
title: Python-函数参数
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/02/python%E5%87%BD%E6%95%B0%E5%8F%82%E6%95%B0
published_at: '2018-02-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 之前python学的有些零散与碎片化，近期就打算系统的开始学下Python，今天就去了解了下之前一直搞不太懂的可变参数，与arg,kw这些，今天就记录下 几种Python中的传参方式 - 位置参数 - 默认参数 - 可变参数
  - 关键字参数 就是最普通的一种传参方式：传入有且唯一的参数 def mysum(x,y):...
license: 版权归原作者所有
content_hash: sha256:cab02ebf51e88cd2341cfc6164705272604fd813d7ceaea993ed68d9a9e27a6f
---

> **原文标题**：Python-函数参数
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/02/python%E5%87%BD%E6%95%B0%E5%8F%82%E6%95%B0>
> **发布日期**：2018-02-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 前言

之前python学的有些零散与碎片化，近期就打算系统的开始学下Python，今天就去了解了下之前一直搞不太懂的可变参数，与*arg,**kw这些，今天就记录下

### 正文

几种Python中的传参方式

- **位置参数**
- **默认参数**
- **可变参数**
- **关键字参数**

##### 位置参数

就是最普通的一种传参方式：传入有且唯一的参数

def mysum(x,y):
 return x+y

mysum(1,2)

> > > 3

##### 默认参数

给指定的参数，传入默认值 (默认参数放在位置参数后面)

def mysum(x,y=3):
 return x+y

mysum(1,2)

> > > 3
> > > mysum(1)
> > > 4

##### 可变参数

给出任意数量的参数，以**tuple**的方式传入

def mysum(x,*arg):
 if arg:
 for i in arg:
 x=x+i
 return x

mysum(1,2,3)

> > > 6
> > > mysum(1,2,3,4)
> > > 10

可以在set、tuple前加上星号（*）将其转为可变参数传入

a=(1,2,3,4)
b=set([1,2,3,4,5])

mysum(1,*a)

> > > 11
> > > mysum(1,*b)
> > > 16

##### **关键字参数**

给出任意数量的键值对，以**dict**的方式传入

def show(name,**kw):
 print(‘my name : {},other : {}’.format(name,kw))

show(‘kingkk’,city=’zhejiang’,job=’student’)

> > > my name : kingkk,other : {‘city’: ‘zhejiang’, ‘job’: ‘student’}

也可以将一个dict，在变量前加上两个星号（**）将其转变为关键字参数传入

other = {‘city’:’zhejiang’,’job’:’student’}

show(‘kingkk’,**other)

> > > my name : kingkk,other : {‘city’: ‘zhejiang’, ‘job’: ‘student’}

##### 受限关键字参数

只接受指定的关键字参数（*之后的参数为关键字参数）

def show(name,*,city,job):
 print(‘my name : {},city : {},job :{}’.format(name,city,job))

show(‘kingkk’,city=’zhejiang’,job=’student’)

> > > my name : kingkk,city : zhejiang,job :student

只传入一个参数时，会抛出异常

show(‘kingkk’,city=’zhejiang’)

> > > Traceback (most recent call last):
> > >  File “D:\Code\test.py”, line 12, in
> > >  show(‘kingkk’,city=’zhejiang’)
> > > TypeError: show() missing 1 required keyword-only argument: ‘job’

---

常用的组合形式

def show(name,*args,**kw):
 print(‘my name : {},args : {} ,kw : {}’.format(name,args,kw))

show(‘kingkk’,1,2,3,a=’A’,b=’B’,c=’C’)

> > > my name : kingkk,args : (1, 2, 3) ,kw : {‘a’: ‘A’, ‘b’: ‘B’, ‘c’: ‘C’}

---

- [← Previous Post](/2018/02/python迭代器与生成器/ "Python-迭代器与生成器")
- [Next Post →](/2018/02/php的伪随机数/ "php的伪随机数")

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
