---
title: 3.0.12 Thymeleaf RCE Bypass（若依ruoyi最新版本后台RCE）
author: threedr3am
blog_name: 大彩笔threedr3am
blog_url: https://threedr3am.github.io/
source_url: https://threedr3am.github.io/2021/04/26/3.0.12%20Thymeleaf%20RCE%20Bypass%EF%BC%88%E8%8B%A5%E4%BE%9Druoyi%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC%E5%90%8E%E5%8F%B0RCE%EF%BC%89
published_at: '2021-04-26'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Thymeleaf
- RCE
- Spring
- 若依ruoyi
summary: 0x01 骚话 前段时间写了个EL表达式简单解析的程序，打算用来增强WAF，解决一些包含EL表达式的payload对WAF的绕过（利用字符串拼接、java语法trick等），刚看到Thymeleaf在3.0.12添加了Restricted
  mode用于限制一些静态方法和实例化的调用，好像跟我做的东西有一点点相似。所以，...
license: 版权归原作者所有
content_hash: sha256:09d8a4a7fb86675a90bc5f37bc6359567e24d4265362d1c38e49ae87fddf641a
---

> **原文标题**：3.0.12 Thymeleaf RCE Bypass（若依ruoyi最新版本后台RCE）
> **作者 / 博客**：threedr3am（[大彩笔threedr3am](https://threedr3am.github.io/)）
> **原文链接**：<https://threedr3am.github.io/2021/04/26/3.0.12%20Thymeleaf%20RCE%20Bypass%EF%BC%88%E8%8B%A5%E4%BE%9Druoyi%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC%E5%90%8E%E5%8F%B0RCE%EF%BC%89>
> **发布日期**：2021-04-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

0x01 骚话

前段时间写了个EL表达式简单解析的程序，打算用来增强WAF，解决一些包含EL表达式的payload对WAF的绕过（利用字符串拼接、java语法trick等），刚看到Thymeleaf在3.0.12添加了Restricted mode用于限制一些静态方法和实例化的调用，好像跟我做的东西有一点点相似。所以，本着工匠精神，还是想研究了一下老外是怎么做的，所以打开了Thymeleaf的源码。

0x02 细节

重点源码在：

```
（thymeleaf）

org.thymeleaf.spring5.util.SpringStandardExpressionUtils#containsSpELInstantiationOrStatic
```

和

```
（thymeleaf-spring）

org.thymeleaf.standard.util.StandardExpressionUtils#containsOGNLInstantiationOrStatic
```

分别在两个类里面，这里简单的说说，thymeleaf工程内自带的是OGNL解析的实现，而thymeleaf-spring的工程，引入了SPEL解析的实现。

看了下两个方法的源码，竟如此雷同

本以为3.0.12是Thymeleaf RCE的终结，然而，仔细一看代码，发现很简单就可以绕过。。。

只要在T和(之间添加若干个空格字符，就能绕过检测了

所以，RCE的payload只是简单的多加几个空格:

```
${T (java.lang.Runtime).getRuntime().exec("whoami")}
```

0x03 其它

已经给官方提交issue了：<https://github.com/thymeleaf/thymeleaf/issues/828>
