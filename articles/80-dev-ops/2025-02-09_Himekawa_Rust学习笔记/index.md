---
title: Rust学习笔记
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2025/02/learn-rust
published_at: '2025-02-09'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Rust
summary: 声明 笔记均为个人撰写，只用于记录自己学习时遇到的问题，不定期更新 推荐的 Rust 教程： Rust 语言圣经(Rust Course) 通过例子学 Rust Rust 程序设计语言 看新不看旧，Rust 2024 Edition
  已发布，建议在配置环境及后续学习时选用 1.84 及以上的版本 修改 Rust 下载镜...
license: 版权归原作者所有
content_hash: sha256:a3c14f2c97b5b8127b4193545e03a7779c384fd2799f594de3e8da09586fa328
---

> **原文标题**：Rust学习笔记
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2025/02/learn-rust>
> **发布日期**：2025-02-09 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 声明

笔记均为个人撰写，只用于记录自己学习时遇到的问题，不定期更新

推荐的 Rust 教程：

[Rust 语言圣经(Rust Course)](https://course.rs/)

[通过例子学 Rust](https://rustwiki.org/zh-CN/rust-by-example/)

[Rust 程序设计语言](https://kaisery.github.io/trpl-zh-cn/)

看新不看旧，Rust 2024 Edition 已发布，建议在配置环境及后续学习时选用 1.84 及以上的版本

## 修改 Rust 下载镜像源

Rust 默认镜像源为[crates.io](https://crates.io/)，有时下载速度过慢，可换用国内镜像源

在`$HOME/.cargo/config.toml`添加 ustc 镜像源

```toml
[registries]
ustc = { index = "https://mirrors.ustc.edu.cn/crates.io-index/" }
```

使用稀疏索引

```toml
[source.ustc]
registry = "sparse+https://mirrors.ustc.edu.cn/crates.io-index/"
```

引入依赖时（例如`time`），在`Cargo.toml`中添加

```toml
[dependencies]
time = {  registry = "ustc" }
```

## 操作 UTF-8 字符串

使用 Rust 字符串切片语法时，需要注意若字符串为 UTF-8 字符串，切片索引必须在字符间的边界位置

中文在 UTF-8 中占用三个字节，若只切片了其中两个字节会导致运行报错(panic)

此外，在进行删除操作时，`pop()`方法是按**字符**进行的，而`remove()`和`truncate()`方法是按**字节**进行的

遍历字符串中的 Unicode 字符可使用`chars()`方法

```rs
for c in "这是UTF-8字符串".chars() {
    println!("{}", c);
}
```

获取UTF-8字符串中的字串：[utf8_slice](https://crates.io/crates/utf8_slice)

## 转义字符

若字符串中包含`"`，可以在开头和结尾加`#`

若字符串中包含`#`，可以在开头和结尾加多个`#`，最多 255 个，只需保证比字符串中连续`#`的个数多即可

```rs
fn main() {
    let quotes = r#"I said: "Hello world!""#;
    println!("{}", quotes);

    let longer_delimiter = r###""A string with # in it. And even ##!""###;
    println!("{}", longer_delimiter);
}
```
