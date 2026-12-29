---
title: Learn Rust
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2021/85359938
published_at: '2021-04-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习
summary: 学习一门新语言之 Rust。
license: 版权归原作者所有
content_hash: sha256:fa416294b0a58e232477926f96557e747310408dd0d46a11333257548599167d
---

> **原文标题**：Learn Rust
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2021/85359938>
> **发布日期**：2021-04-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最初知道`Rust`是去年听几个学长所说的，但是其实对它有一些误解，以为是种纯的函数式语言，加之当时对函数式编程不止从何而来的畏惧，导致虽然知道它也不愿意去学它。

对他的观念转变来自于之前看到的来自`Rust`编译器的几张梗图，那么“智能”的编译器也着实引起了好奇心。于是，近几日简单了解和学习了一下这个已经连续五年（2016，2017，2018，2019，2020）在 Stack Overflow 开发者调查的“最受喜爱编程语言”评选项目中折取桂冠的语言。

## Installation

你可以在[Rust 官网](https://www.rust-lang.org/zh-CN/learn/get-started)学习如何安装`Rust`，同时，不建议使用`Mingw32`，而建议使用`msvc`来运行`Rust`：

```
[23.04.21 00:14]
mingw32 就是辣鸡

[23.04.21 00:14]
不要用

[23.04.21 00:14]
一堆bug
```

如果不慎安装出了问题，像我一样遇到了`linking with 'x86_64-w64-mingw32-gcc' failed: exit code: 1`这样的错误，你可以选择更改到`msvc`的`channel`：

```
rustup toolchain uninstall stable
rustup default stable-x86_64-pc-windows-msvc
rustup component add rust-src
```

## How to Learn

你可以在[Rust 程序设计语言](https://kaisery.github.io/trpl-zh-cn/)找到详细的中文文档和使用教程，我这里不再赘述。本文并不会指导你如何学习这门语言，但是会记录我在学习这门语言过程中遇到的问题和特殊的写法。

## Notes

`Rust`学习笔记

### 关于结构体的调试

可以使用`Debug`特性来进行结构体的格式化输出，首先需要使用在结构体定义之前加上`#[derive(Debug)]`注解，如下：

```rust
#[derive(Debug)]
struct Rectangle {
    width: u32,
    height: u32,
}
```

之后使用`{:?}`和`{:#?}`可以直接格式化输出结构体：

```rust
println!("rect1 is {:#?}", rect1);

// rect1 is Rectangle {
//    width: 30,
//    height: 50,
//}

println!("rect1 is {:?}", rect1);

// rect1 is Rectangle { width: 30, height: 50 }
```

## 关于 Rustlings

`Rustlings` 是一个非常有趣的学习方式，虽然我个人的使用体验来说会觉得效率很低，而且并不能够清楚的知道自己到底学了些什么。

但毕竟作为一个很棒的入门课程，有精力去玩玩还是很不错的！

---

未完待续…
