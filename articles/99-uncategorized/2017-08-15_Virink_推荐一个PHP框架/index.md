---
title: 推荐一个PHP框架
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2017/08/15/recommend_a_php_micro_framework_slim_3.html
published_at: '2017-08-15'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Virink
- 技术博客
- CTF
- Writeup
- 代码审计
- AUDIT
- php
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:540d04111eeae89d9c7cecba3e2818a427565c63febac09c0cb7e844c9c72d04
---

> **原文标题**：推荐一个PHP框架
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2017/08/15/recommend_a_php_micro_framework_slim_3.html>
> **发布日期**：2017-08-15 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Slim 3

![](https://virzz-img.dongzt.cn/15027859675395.jpg)

Slim is a PHP micro framework that helps you quickly write simple yet powerful web applications and APIs.

Slim是一款 PHP 微框架，可以帮助你快速编写简单但功能强大的 web 应用和 API 。在它的核心，Slim 是一个调度程序，它接收一个 HTTP 请求，调用一个适当的回调例程，然后返回一个 HTTP 响应。就这样简单。

## 重点是什么？

Slim是一个用来创建销毁、重用或发布数据的理想工具。Slim 也是一个用来快速构建原型的好工具。你甚至可以用 Slim 来创建带有用户界面的功能完整的 web 应用程序。更重要的是，Slim 速度超快，代码很简单。实际上，一个下午你就能读完并理解它的源代码！

> At its core, Slim is a dispatcher that receives an HTTP request, invokes an appropriate callback routine, and returns an HTTP response. That’s it.

你并不总是需要一套全方位的解决方案，比如 Symfony 或者 Laravel 。当然，它们都是了不起的工具。但它们往往矫枉过正。相反，Slim 只最小限度地提供你所需要用的工具，没有其他多余的东西。

## Biubiubiu~

这两天做了个小项目，后台管理以及前台api给客户端调用的小玩意儿。B/C模式？

一开始打算用flask写api的、、、最后，默默地Google了一个PHP的框架，也就是 Slim 3。用了下手感不错。三百多行代码实现了几个表的CURD和API接口。（行数过多的原因是我技术太渣，略微沉余~）

题外话，后台用的React+Antd，这个就是有点尴尬了、、学习React的练手作，各种bug简直了。。。。

## Links

- [源码 https://github.com/slimphp/Slim](https://github.com/slimphp/Slim)
- [官网 http://slimframework.com](http://slimframework.com/)
- [中文 http://www.slimphp.net](http://www.slimphp.net/)
