---
title: Java获取class、method、field、constructor的各种方式收集
author: threedr3am
blog_name: 大彩笔threedr3am
blog_url: https://threedr3am.github.io/
source_url: https://threedr3am.github.io/2020/06/12/Java%E8%8E%B7%E5%8F%96class%E3%80%81method%E3%80%81field%E3%80%81constructor%E7%9A%84%E5%90%84%E7%A7%8D%E6%96%B9%E5%BC%8F%E6%94%B6%E9%9B%86
published_at: '2020-06-12'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Java反射
- Java小技巧
summary: 一、classReflectUtilsun.reflect.misc.ReflectUtil1ReflectUtil.forName("java.lang.String")
license: 版权归原作者所有
content_hash: sha256:c979da7012bae42a38b7fafd628faf35022b8cd7762e19b383d2c603c048c67d
---

> **原文标题**：Java获取class、method、field、constructor的各种方式收集
> **作者 / 博客**：threedr3am（[大彩笔threedr3am](https://threedr3am.github.io/)）
> **原文链接**：<https://threedr3am.github.io/2020/06/12/Java%E8%8E%B7%E5%8F%96class%E3%80%81method%E3%80%81field%E3%80%81constructor%E7%9A%84%E5%90%84%E7%A7%8D%E6%96%B9%E5%BC%8F%E6%94%B6%E9%9B%86>
> **发布日期**：2020-06-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 一、class

#### ReflectUtil

sun.reflect.misc.ReflectUtil

```
ReflectUtil.forName("java.lang.String")
```

#### BytecodeDescriptor

```
sun.invoke.util.BytecodeDescriptor.parseMethod("(Ljava/lang/String;)V", null).get(0);
```

#### Class.forName

```
Class.forName("java.lang.String");
```

#### ClassLoader.loadClass

```
Thread.currentThread().getContextClassLoader().loadClass("java.lang.String");
```

### 二、method

#### MethodUtil

sun.reflect.misc.MethodUtil

```
MethodUtil.getMethod(String.class, "valueOf", new Class[]{int.class});
```

### 三、field

#### FieldUtil

sun.reflect.misc.FieldUtil

```
FieldUtil.getField(String.class, "a");
```

### 四、Constructor

#### ConstructorUtil

sun.reflect.misc.ConstructorUtil

```
sun.reflect.misc.ConstructorUtil#getConstructor
```
