---
title: Python2、3的兼容并切换
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/01/python2%E3%80%813%E7%9A%84%E5%85%BC%E5%AE%B9%E5%B9%B6%E5%88%87%E6%8D%A2
published_at: '2018-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 如今，python3已经逐渐在替代以及成为未来Python的一个大势所趋，然而由于时间问题，python2又是许多好用的，前人所开发的语言，一时半会儿又丢弃不了。所以经常会出现python2、python3都需要的场景，一直更换环境变量，总是会很麻烦。其实python官方也有考虑到这个问题，所以还是有办法同时切换pyt...
license: 版权归原作者所有
content_hash: sha256:cdfbcc6c57e568b061c011247decc31202b5a241fb580a0f841212650e97998e
---

> **原文标题**：Python2、3的兼容并切换
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/01/python2%E3%80%813%E7%9A%84%E5%85%BC%E5%AE%B9%E5%B9%B6%E5%88%87%E6%8D%A2>
> **发布日期**：2018-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

如今，python3已经逐渐在替代以及成为未来Python的一个大势所趋，然而由于时间问题，python2又是许多好用的，前人所开发的语言，一时半会儿又丢弃不了。所以经常会出现python2、python3都需要的场景，一直更换环境变量，总是会很麻烦。其实python官方也有考虑到这个问题，所以还是有办法同时切换python2、3的，只是需要一些小小的操作

#### 首先要将Python2、3都添加进环境变量

![](http://blog.kingkk.com/wp-content/uploads/2018/01/ecf44165ff4ab02d0aa3e5d641a06968.png)

#### 运用py

**`py -2`**时调用python 2

![](http://blog.kingkk.com/wp-content/uploads/2018/01/0c2979f5403cff66b0edc8c2713b0ac4.png)

 **`py -3`**时调用python 3

![](http://blog.kingkk.com/wp-content/uploads/2018/01/86a19ef49ebae7c3956d9186ada4e08e.png)

#### 运行脚本时

python2 的脚本需要在脚本前加上

#! python2

python3 的脚本则需要加上

#! python3

###### 运行时都用py xxx.py即可

#### pip安装

分别要在不同环境下安装库时 当需要python2的pip时，只需

py -2 -m pip install xxx

当需要python3的pip时，只需

py -3 -m pip install xxx

```
转载自[https://www.cnblogs.com/shabbylee/p/6792555.html](https://www.cnblogs.com/shabbylee/p/6792555.html)
```

---

- [← Previous Post](/2018/01/短期代码审计学习计划/ "短期代码审计学习计划")
- [Next Post →](/2018/01/python-web环境搭建/ "Python web环境搭建")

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
