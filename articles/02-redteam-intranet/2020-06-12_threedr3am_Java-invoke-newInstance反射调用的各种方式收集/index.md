---
title: Java - invoke、newInstance反射调用的各种方式收集
author: threedr3am
blog_name: 大彩笔threedr3am
blog_url: https://threedr3am.github.io/
source_url: https://threedr3am.github.io/2020/06/12/Java%20-%20invoke%E3%80%81newInstance%E5%8F%8D%E5%B0%84%E8%B0%83%E7%94%A8%E7%9A%84%E5%90%84%E7%A7%8D%E6%96%B9%E5%BC%8F%E6%94%B6%E9%9B%86
published_at: '2020-06-12'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Java反射
- Java小技巧
summary: 一、invokeMethod.invoke12Method method = Threedr3am.class.getMethod("a");method.invoke(null);
license: 版权归原作者所有
content_hash: sha256:c1bbc140b145eb5ff427895a3eed95f69dbdb9cb327fa5b7fbe72687ca54bd96
---

> **原文标题**：Java - invoke、newInstance反射调用的各种方式收集
> **作者 / 博客**：threedr3am（[大彩笔threedr3am](https://threedr3am.github.io/)）
> **原文链接**：<https://threedr3am.github.io/2020/06/12/Java%20-%20invoke%E3%80%81newInstance%E5%8F%8D%E5%B0%84%E8%B0%83%E7%94%A8%E7%9A%84%E5%90%84%E7%A7%8D%E6%96%B9%E5%BC%8F%E6%94%B6%E9%9B%86>
> **发布日期**：2020-06-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 一、invoke

#### Method.invoke

```
Method method = Threedr3am.class.getMethod("a");
method.invoke(null);
```

#### MethodAccessor.invoke

```
Method method = Threedr3am.class.getMethod("a");
ReflectionFactory reflectionFactory = AccessController.doPrivileged(new sun.reflect.ReflectionFactory.GetReflectionFactoryAction());
MethodAccessor methodAccessor = reflectionFactory.newMethodAccessor(method);
methodAccessor.invoke(null, null);
```

#### JSClassLoader.invoke

```
Method method = Main.class.getDeclaredMethod("a");
JSClassLoader.invoke(method, null, null);
```

### 二、newInstance

#### JSClassLoader.newInstance

```
Constructor constructor = Main.class.getConstructor();
JSClassLoader.newInstance(constructor, null);
```
