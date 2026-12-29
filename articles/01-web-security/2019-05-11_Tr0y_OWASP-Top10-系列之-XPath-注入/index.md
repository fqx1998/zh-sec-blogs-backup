---
title: OWASP Top10 系列之 XPath 注入
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2019/05/11/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BXPath%E6%B3%A8%E5%85%A5
published_at: '2019-05-11'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Web
- OWASP Top10
- XPath
summary: OWASP Top10 系列 - 注入 - XPath
license: 版权归原作者所有
content_hash: sha256:e37509fe3ae288e687e087ada9c899a2551cbcd88b627c069da233646d2b4c39
---

> **原文标题**：OWASP Top10 系列之 XPath 注入
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2019/05/11/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BXPath%E6%B3%A8%E5%85%A5>
> **发布日期**：2019-05-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

OWASP Top10 系列 - 注入 - XPath

## 原理

XPath 注入发生在当站点使用用户输入的信息来构造请求以获取 XML 数据的时候。

### 一句话描述

- 甲方：未经过滤，直接使用用户提供的信息来获取、查询 XML 数据，导致其中恶意的 XPath 被执行，返回非预期的数据。
- 乙方：破坏原有的 XPath，插入恶意的 XPath，最后闭合原 XPath 的攻击方式。

## 利用

攻击点：任何使用 XPath 查询 XML 的地方。

### 组件

XML、XPath

### 类型

只有一种：https://www.tr0y.wang/2019/05/11/XPath注入指北/

### 工具

xcat：https://github.com/orf/xcat

## 防御

- 过滤字符是必须的，比如`[`、`]`、转义 `'`、`and`、`or`等等。
- 过滤不需要的函数：`name()`、`count()` 等等。
- 加密/Hash：既然 XPath 注入会导致 XML 数据泄露，所以对敏感信息的加密是必须的。这个方法还有一个额外的好处：使得恶意的字符失效。比如对密码 MD5 的话，就意味着密码这个点没法插入单引号来破坏语句了，因为单引号会进入`md5()`函数计算。
- 屏蔽错误信息。
- 参数化 XPath 查询。这个因编程语言而异。

  来呀快活呀

  ![](./images/01.webp)
