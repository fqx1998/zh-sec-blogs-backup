---
title: php之MVC框架
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/01/php%E4%B9%8Bmvc%E6%A1%86%E6%9E%B6
published_at: '2018-01-31'
archived_at: '2026-12-29'
category: 05-code-audit
tags: []
summary: 由于代码审计的需要，简略的学习了下，MVC大体的架构，希望对以后代码审计时一些结构逻辑能有帮助把。 - Model（模型）连接数据，取得，并且处理原始数据，取得想要的数据 - View（视图）将数据通过想要的形式展示出来 -
  Controller（控制器）控制模型和视图，取得model所产生的数据，然后交给view去展...
license: 版权归原作者所有
content_hash: sha256:c49fc466d680844d31ccb78a3bf7188221f80ad0863787ec9a7a1b61bd63cdda
---

> **原文标题**：php之MVC框架
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/01/php%E4%B9%8Bmvc%E6%A1%86%E6%9E%B6>
> **发布日期**：2018-01-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

由于代码审计的需要，简略的学习了下，MVC大体的架构，希望对以后代码审计时一些结构逻辑能有帮助把。

### MVC（摘自wikipedia）

> **MVC模式**（Model–view–controller）是[软件工程](https://zh.wikipedia.org/wiki/%E8%BD%AF%E4%BB%B6%E5%B7%A5%E7%A8%8B "软件工程")中的一种[软件架构](https://zh.wikipedia.org/wiki/%E8%BD%AF%E4%BB%B6%E6%9E%B6%E6%9E%84 "软件架构")模式，把软件系统分为三个基本部分：模型（Model）、视图（View）和控制器（Controller）

##### 以下是我自己对MVC三个部分一个粗略的理解

- Model（模型）连接数据，取得，并且处理原始数据，取得想要的数据
- View（视图）将数据通过想要的形式展示出来
- Controller（控制器）控制模型和视图，取得model所产生的数据，然后交给view去展示

##### 工作流程：

1、从index.php文件进入，获取到要执行的控制器（controller）以及它的方法(method) 2、控制器（controller）调用对应的控制器类文件（controller.class）实例化出对应的类，并执行对应的方法（method） 3、在方法（method）中

- a）调用对应的模型类文件（model.class）实例化出对应的类，并执行其对应的获取数据方法，获取数据
- b）然后调用对应的视图类文件（view.class）实例化出对应的类，并传入模型取得的数据，执行对应的方法展示数据

##### 示例：

1、传入controller=test,method=show 2、实例化出testController,并执行testController->show() 3、在testController->show()中 //其中的具体实例化的类由具体函数决定，并非动态传入

- a）先实例化出testModel，执行testModel->get(),获取数据$data
- b）然后实例化出testView,执行testView->show($data)

  ```
  算是一个大概上的认识，然后其余的一些网上教程的事例，零零散散看了一些，没看完，感觉不是很有用，偏开发，但是又有点鸡肋 顺便了解了下视图模板，由于之前学过django的开发，感觉还是有很多相似之处。
  ```

---

- [← Previous Post](/2018/02/一次失败的代码审计74cms/ "一次失败的代码审计-74cms")
- [Next Post →](/2018/01/代码审计练习篇xdcms/ "代码审计练习篇-xdcms")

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
