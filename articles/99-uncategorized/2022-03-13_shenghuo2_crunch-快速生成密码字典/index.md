---
title: crunch 快速生成密码字典
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/84
published_at: '2022-03-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hugo
- FixIt
- 知识
summary: '介绍Crunch是一种创建密码字典工具，按照指定的规则生成密码字典，可以灵活的制定自己的字典文件。使用Crunch工具生成的密码可以输出到屏幕，保存到文件、或另一个程序 使用Usage: crunch <min> <max>
  [options] min 和 max是密码最小和最大长度限制 为必填项 [options]...'
license: 版权归原作者所有
content_hash: sha256:f64d0f12bc7ff9795145f4f913bccf5659a1281e69cd05aa8261d759bd46ddbc
---

> **原文标题**：crunch 快速生成密码字典
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/84>
> **发布日期**：2022-03-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

## 介绍

Crunch是一种创建密码字典工具，按照指定的规则生成密码字典，可以灵活的制定自己的字典文件。使用Crunch工具生成的密码可以输出到屏幕，保存到文件、或另一个程序

## 使用

```
Usage: crunch <min> <max> [options]
```

`min` 和 `max`是密码最小和最大长度限制 为必填项

**[options]**

```
    -b     指定文件输出的大小，避免字典文件过大
    -c     指定文件输出的行数，即包含密码的个数
    -d     限制相同元素出现的次数
    -e     定义停止字符，即到该字符串就停止生成
    -f     调用库文件（/etc/share/crunch/charset.lst）
    -i     改变输出格式，即aaa,aab -> aaa,baa
    -I     通常与-t联合使用，表明该字符为实义字符
    -m     通常与-p搭配
    -o     将密码保存到指定文件
    -p     指定元素以组合的方式进行
    -q     读取密码文件，即读取pass.txt
    -r     定义重某一字符串重新开始
    -s     指定一个开始的字符，即从自己定义的密码xxxx开始
    -t     指定密码输出的格式
           特殊字符
           %   代表数字
           ^   代表特殊符号
           @   代表小写字母
           ,   代表大写字符
    -u     禁止打印百分比（必须为最后一个选项）
-z     压缩生成的字典文件，支持gzip,bzip2,lzma,7z
```

使用字符集的方法：
字符集在 `/usr/share/crunch/charset.lst` 下

**使用举例**

1.生成一个字典文件，用自己指定的字符（默认为26个小写字母为元素的所有组合）

```
   crunch 1 3 abc
```

2.生成pass01-pass99所有数字组合

```
crunch 6 6 -t pass%%
```

3.生成六位小写字母密码，其中前四位为pass

```
crunch 6 6 -t pass@@
```

4.生成六位密码，其中前四位为pass，后二位为大写

```
crunch 6 6 -t pass,,
```

5.生成六位密码，其中前四位为pass，后二位为特殊字符

```
 crunch 6 6 -t pass^^
```

6.制作8位数字字典 输出到文件num8.dic里

```
crunch 8 8 charset.lst numeric -o num8.dic
```

7.制作6位数字字典 输出到文件num6.dic里

```
crunch 6 6  0123456789 –o num6.dic
```
