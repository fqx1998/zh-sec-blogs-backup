---
title: 构造PPSX钓鱼文件
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/Create_PPSX.html
published_at: '2017-06-21'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- office
- phishing
summary: 之前出现了一种新型的钓鱼攻击的手法，即通过PPT在未开启宏的情况下，执行程序，关于这个Freebuf也有相关文章进行介绍，《新型PPT钓鱼攻击分析》，《无需宏，PPT也能用来投递恶意程序》。但是文中都未介绍怎么制作这种文件，所以，今天在这里分享一下制作该文件的方法，希望大家了解并对此进行防御。
  首先，创建一个普通的PP...
license: 版权归原作者所有
content_hash: sha256:508259132b092b4ebee7db578e493ee09a198e233111503965e0e2ce24fb6ba2
---

> **原文标题**：构造PPSX钓鱼文件
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/Create_PPSX.html>
> **发布日期**：2017-06-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

之前出现了一种新型的钓鱼攻击的手法，即通过PPT在未开启宏的情况下，执行程序，关于这个Freebuf也有相关文章进行介绍，[《新型PPT钓鱼攻击分析》](http://www.freebuf.com/articles/system/137244.html)，[《无需宏，PPT也能用来投递恶意程序》](http://www.freebuf.com/news/136718.html)。但是文中都未介绍怎么制作这种文件，所以，今天在这里分享一下制作该文件的方法，希望大家了解并对此进行防御。

首先，创建一个普通的PPTX文件，随便填入一些内容，如下图：

![1.png](./images/01.webp)

之后插入一个动作按钮，具体位置如下图：

![2.png](./images/02.webp)

这里要选择空白的那个，选择以后，在页面中拉出一个触发位置，之后会弹出动作设置的界面：

![3.png](./images/03.webp)

选择鼠标移过->运行程序：

![4.png](./images/04.webp)

选择要运行的程序`可在后面直接加参数`，如计算器，之后点击确定。

![5.png](./images/05.webp)

现在显示为一个有色区域，所以要对他进行设置，右键->设置形状格式，将填充和线条颜色改成无

![6.png](./images/06.webp)

最后将文件保存为PPSX文件即可。

最终效果：

![2.gif](./images/07.gif)
