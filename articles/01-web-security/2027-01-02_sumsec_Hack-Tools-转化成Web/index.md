---
title: Hack-Tools 转化成Web
author: sumsec
blog_name: 像清水一般清澈透明 · SUMSEC
blog_url: https://sumsec.me/
source_url: https://sumsec.me/2022/web-security-tools-collection.html
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 01-web-security
tags: []
summary: SummerSec · 安全研究与笔记
license: 版权归原作者所有
content_hash: sha256:e0cd3e615da871efe6a910b40ee185df8879ef769f32b600675aa28b11806729
---

> **原文标题**：Hack-Tools 转化成Web
> **作者 / 博客**：sumsec（[像清水一般清澈透明 · SUMSEC](https://sumsec.me/)）
> **原文链接**：<https://sumsec.me/2022/web-security-tools-collection.html>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Hack-Tools 转化成Web

### 前言

[Hack-Tools](https://github.com/LasCC/Hack-Tools)是一款非常优秀的开源浏览器工具 ，其集成了非常多的黑客采用的小工具，兼容非常目前市面上所有的主流的浏览器。

这款工具作为浏览器插件来说非常厉害，但其实对于我这种喜欢将生活和工作分开的用户来说，浏览器并不是想装这款浏览器插件，因为大多时候是用不着的。或者说在很多工作时候会将这款浏览器插件忘记，在或者说在一台不熟悉的电脑上，不熟悉的浏览器工作时，大多数时候会将这款浏览器插件遗忘，或者是得重新安装这款浏览器插件，亦或者说有人可能和我一样不太喜欢装很多浏览器插件，对于我这种电脑配置低下的人，浏览器插件过多会消耗很多内存。

---

### 寻找可能性

所以我在想有没有一种可以将这种Web的静态页面部署在网站上可能性呢？第一步我是想找替代方案，去寻找些开源的项目。结果要么没有这款浏览器插件丰富，要么没有这款浏览器方便。

最终还是看这款开源工具的源码，发现这款浏览器工具本身就是静态页面，全都是前端资源。于是乎在想直接git源码看看能否直接搭建，但是很可惜不可以这样子做。

---

### 峰回路转

在苦恼的时候，就在最后放弃的时候。发现这款插件时可以弹出使用的，并且F12的时候发现所有的资源都是存在的就是一款前端的插件。

于是乎在想着能不能去下载已经打包好的插件，然后看看里面的源码呢？然后在解压缩，看看能不能搭建呢？

最终效果：<https://github.com/SummerSec/WebToolsCollections>

然后在使用GitHub的actions功能将资源部署，最终成了一个静态网站。

<https://ht.sumsec.me/>，和原版可能时一模一样的。

---

### 结束语

最终可能在收集几个类似的功能的前端静态资源，也欢迎搭建提供意见和pr。

联系方式：c3lzYXNlY0BnbWFpbC5jb20=
