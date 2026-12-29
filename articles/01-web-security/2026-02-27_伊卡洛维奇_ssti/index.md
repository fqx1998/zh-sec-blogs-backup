---
title: ssti
author: 伊卡洛维奇
blog_name: Ikalovic@Hexo
blog_url: https://lunereal.1kal0vic.top/
source_url: https://lunereal.1kal0vic.top/2026/02/27/ssti
published_at: '2026-02-27'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- -web
summary: ssti知识归纳前置知识jinja2入门教程(6 封私信 / 80 条消息) 从入门到实践：Jinja2小白学习指南 - 知乎 ssti介绍SSTI注入 - Hello CTF 魔术方法class 类的一个内置属性，表示实例对象的类。base
  类型对象的直接基类bases 类型对象的全部基类，以元组形式，类型的实例通常...
license: 版权归原作者所有
content_hash: sha256:bbf1f02047732f38b001a5643af760a22093087b4d60fc441195ddb61b68684a
---

> **原文标题**：ssti
> **作者 / 博客**：伊卡洛维奇（[Ikalovic@Hexo](https://lunereal.1kal0vic.top/)）
> **原文链接**：<https://lunereal.1kal0vic.top/2026/02/27/ssti>
> **发布日期**：2026-02-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# ssti知识归纳

## 前置知识

jinja2入门教程[(6 封私信 / 80 条消息) 从入门到实践：Jinja2小白学习指南 - 知乎](https://zhuanlan.zhihu.com/p/675624626)

ssti介绍[SSTI注入 - Hello CTF](https://hello-ctf.com/hc-web/ssti/#_6)

## 魔术方法

**class** 类的一个内置属性，表示实例对象的类。
**base** 类型对象的直接基类
**bases** 类型对象的全部基类，以元组形式，类型的实例通常没有属性 **bases**
**mro** 查看继承关系和调用顺序，返回元组。此属性是由类组成的元组，在方法解析期间会基于它来查找基类。

示例：

```python
>>> request.__class__
<class 'flask.wrappers.Request'>

>>> request.__class__.__mro__
 (<class 'flask.wrappers.Request'>, <class 'werkzeug.wrappers.request.Request'>, <class 'werkzeug.sansio.request.Request'>, <class 'flask.wrappers.JSONMixin'>, <class 'werkzeug.wrappers.json.JSONMixin'>, <class 'object'>) # 返回为元组
>>> request.__class__.__mro__[-1]
<class 'object'>

>>> request.__class__.__bases__
(<class 'werkzeug.wrappers.request.Request'>, <class 'flask.wrappers.JSONMixin'>) # 返回为元组
>>> request.__class__.__bases__[0].__bases__[0].__bases__[0]
<class 'object'>

>>> request.__class__.__base__
<class 'werkzeug.wrappers.request.Request'>
>>> request.__class__.__base__.__base__.__base__
<class 'object'>
```

## 一把梭fenjing

fenjing webui
