---
title: Swift学习笔记_0
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2020/02/27/Swift%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0-0
published_at: '2020-02-27'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Swift
summary: 'Swift学习笔记_0Swift语言的核心就是变量variable和函数function 变量基本类型 字符串 字符串 var str: String = "Hello World" 冒号 + 空格 + 类型，可以省略（类型推断），但推荐写
  数字 整数 var price: Int = 1000 let price:...'
license: 版权归原作者所有
content_hash: sha256:2fc3030e9c6da1fa6c698575538b02889d052d1826a20f0f321f41b0bab30a28
---

> **原文标题**：Swift学习笔记_0
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2020/02/27/Swift%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0-0>
> **发布日期**：2020-02-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Swift语言的核心就是变量variable和函数function

## 变量

### 基本类型

- 字符串
  - 字符串
  - `var str: String = "Hello World"`
  - 冒号 + 空格 + 类型，可以省略（类型推断），但推荐写
- 数字
  - 整数
  - `var price: Int = 1000`
  - `let price: Int = 1000` let表示常量，不变的
  - 小数
- 布尔值
  - `var flag: Bool = false`

### 容器

- 集合

```swift
var animalsArray: Array = ["dog", "cat", "lion"]
```

- append, remove
- 排序

  `.sorted()`
- 转换

  `.map`

  相当于是遍历一个集合对象，将相同的操作应用于该集合的每一个对象，做一个一一映射的关系。

  ![](./images/01.webp)

  详细的介绍参考：[Swift高级函数](https://www.jianshu.com/p/1b4a8b4517bd)

### 自定义类型

其实就相当于变量、函数的内部聚合，类似结构体。

注意：这是作为一种变量类型，而不是类。[Swift 中的 struct 和 class](https://www.jianshu.com/p/596864f2c672)

- 关键字：struct
- 外部组合：protocal，类比Java中的接口

## 函数

### 常规形式

```swift
// 函数头：输入， 输出
func bigger(varA: Int, varB: Int) -> Int{
    // 函数体
    if(varA > varB) {
        return varA
    } else {
        return varB
    }
}
```

### 泛型

即广泛使用的类型，使用时需要两部分：泛型的定义 + 占位符T

```swift
// T为占位符，函数名后加尖括号对其作泛型定义
func biggerT<T: Comparable>(varA: T, varB: T) -> T{
    if(varA > varB) {
        return varA
    } else {
        return varB
    }
}
```

## 总结

![](./images/02.webp)
