---
title: 【Python】Python的re模块
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/python-re
published_at: '2021-06-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Python的re库...
license: 版权归原作者所有
content_hash: sha256:0b5d13ec22a354c589f49e2bd2dbd8d28c66bef0a83ba47c2cd690734c09a494
---

> **原文标题**：【Python】Python的re模块
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/python-re>
> **发布日期**：2021-06-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# python的re模块

学习网站建议：

[菜鸟教程](https://www.runoob.com/python/python-reg-expressions.html)

## match

```python
re.match(pattern, string, flags=0)
```

尝试从字符串的起始位置匹配一个模式，不过不是起始位置匹配成功的话，match()就返回nuon

## search

```python
re.search(pattern, string, flags=0)
```

扫描整个字符串并返回第一个成功的匹配

search 和 match 的区别：

re.match只匹配字符串的开始，如果字符串开始不符合正则表达式，则匹配失败，函数返回None；而re.search匹配整个字符串，直到找到一个匹配。

## compile

```
re.compile(pattern[, flags])
```

用于编译正则表达式，生成一个正则表达式（Pattern）对象

- **pattern** : 一个字符串形式的正则表达式
- **flags** : 可选，表示匹配模式，比如忽略大小写，多行模式等，具体参数为：
  1. **re.I** 忽略大小写
  2. **re.L** 表示特殊字符集 \w, \W, \b, \B, \s, \S 依赖于当前环境
  3. **re.M** 多行模式
  4. **re.S** 即为 **.** 并且包括换行符在内的任意字符（**.** 不包括换行符）
  5. **re.U** 表示特殊字符集 \w, \W, \b, \B, \d, \D, \s, \S 依赖于 Unicode 字符属性数据库
  6. **re.X** 为了增加可读性，忽略空格和 **#** 后面的注释

## findall

```
re.findall(正则,string[, pos[, endpos]])
```

在字符串中找到正则表达式所匹配的所有子串，并返回一个列表，如果没有找到匹配的，那么返回空列表

参数：

- **string** : 待匹配的字符串。
- **pos** : 可选参数，指定字符串的起始位置，默认为 0。
- **endpos** : 可选参数，指定字符串的结束位置，默认为字符串的长度。
