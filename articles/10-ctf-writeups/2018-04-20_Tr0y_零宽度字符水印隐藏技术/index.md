---
title: 零宽度字符水印隐藏技术
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2018/04/20/ZeroWidthSpacesHiden
published_at: '2018-04-20'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- 工具
- CTF
- CTF-Misc
- Python
summary: 零宽度字符是隐藏不显示的，也是不可打印的，也就是说这种字符用大多数程序或编辑器是看不到的。最常见的是零宽度空格，它是 Unicode 字符空格，就像如果在两个字母间加一个零宽度空格，该空格是不可见的，表面上两个字母还是挨在一起的。就比如说，我在这句话中插入了
  10 个零宽度空格，你能看到吗？（For example,...
license: 版权归原作者所有
content_hash: sha256:9378b6fed0dff3b775e837511dca9eaae8f5a578182c420d9f21731a369b7e3a
---

> **原文标题**：零宽度字符水印隐藏技术
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2018/04/20/ZeroWidthSpacesHiden>
> **发布日期**：2018-04-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

零宽度字符是隐藏不显示的，也是不可打印的，也就是说这种字符用大多数程序或编辑器是看不到的。最常见的是零宽度空格，它是 Unicode 字符空格，就像如果在两个字母间加一个零宽度空格，该空格是不可见的，表面上两个字母还是挨在一起的。就比如说，我在这句话中插入了 10 个零宽度空格，你能看到吗？（For example, I've inserted 10 zero-width spaces into this sentence, can you tell?）

## 介绍

在 fb 上看到了一个很有意思的[文章](http://www.freebuf.com/articles/web/167903.html)

大意是，可以通过零宽度字符来隐藏一些信息，达到一些目的，比如隐写，或者水印。某种程度上来说，我们这里所说的零宽度字符可作为识别某些用户身份的“指纹”数据，也可非常方便地追溯到某些秘密数据的泄露源。

我的实现是把要隐藏的信息转为 bin，然后 `1` 替换为 `e2808b`，`0` 替换为 `e2808c`

然后分别插到载体消息中的每一个字符后面。若载体消息短于隐藏信息的二进制，那就把多余的都塞到载体消息的最后一个字符前面，这样在复制的时候不至于掉少一些隐藏字符

还原的代码很简单，一看就知

## 代码

[GayHub](https://github.com/Macr0phag3/Zero-Width-Spaces-Hiden)

来呀快活呀

![](./images/01.webp)
