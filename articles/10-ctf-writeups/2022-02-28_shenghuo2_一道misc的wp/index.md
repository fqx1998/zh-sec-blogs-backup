---
title: 一道misc的wp
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/50
published_at: '2022-02-28'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Hugo
- FixIt
- Writeup
summary: '拿到手是一个图片，使用binwalk或foremost可以得到一个压缩包 里面是一个打不开的图片， 使用windows的画图可以强行打开，发现文件高度有问题 使用二进制编辑器修改高度后，打开会发现一串字符 二进制查看图片的结束之后还有一段hint:
  将其16进制转换为8进制后，再作为十六进制转换为ascii码'
license: 版权归原作者所有
content_hash: sha256:0cc432a0f8f44d39c89eaa516b5a25dbd8804ca27670838176a7b709cc1134b8
---

> **原文标题**：一道misc的wp
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/50>
> **发布日期**：2022-02-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

拿到手是一个图片，使用binwalk或foremost可以得到一个压缩包

[![newfakeflag](http://blog.shenghuo2.top/usr/uploads/2022/02/306232646.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/306232646.png?size=large)

里面是一个打不开的图片，

使用windows的画图可以强行打开，发现文件高度有问题

使用二进制编辑器修改高度后，打开会发现一串字符

[![？？？.png](http://blog.shenghuo2.top/usr/uploads/2022/02/2197910602.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/2197910602.png?size=large)

二进制查看图片的结束之后还有一段hint:

将其16进制转换为8进制后，再作为十六进制转换为ascii码，就可以得到一串url编码过的提示

```
undertale gaster language
```

**其实就是wingdings字体 windows就内置这种字体，你可以在office里面看到**

使用谷歌搜索 出来的第一条结果就是翻译器

<http://grompe.org.ru/static/wingdings_gaster.html>

输入图片上的文字会得到一串被rot13加密过的文字

[![wingdings](http://blog.shenghuo2.top/usr/uploads/2022/02/809404107.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/809404107.png?size=large)

Flag

```
FLAG{DEEEMO_NB}
```
