---
title: Go语言逆向随想录
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/02/28/Go%E8%AF%AD%E8%A8%80%E9%80%86%E5%90%91%E9%9A%8F%E6%83%B3%E5%BD%95
published_at: '2024-02-28'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: Go语言逆向随想录启动主函数名叫main_main，以main_开头的函数即为用户函数，后半函数名即为真实函数名。启动从os_init函数初始化。 标准输入输出输出函数名叫fmt_Fprintln，第一个参数为(__int64)&go_itab__ptr_os_File_comma__ptr_io_Writer，第三个...
license: 版权归原作者所有
content_hash: sha256:31c62d2971c9a6c776b40858d2d2a5ae86389f2818dbee38d186d16dfb3511d5
---

> **原文标题**：Go语言逆向随想录
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/02/28/Go%E8%AF%AD%E8%A8%80%E9%80%86%E5%90%91%E9%9A%8F%E6%83%B3%E5%BD%95>
> **发布日期**：2024-02-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 启动

主函数名叫`main_main`，以`main_`开头的函数即为用户函数，后半函数名即为真实函数名。启动从`os_init`函数初始化。

## 标准输入输出

### 输出

函数名叫`fmt_Fprintln`，第一个参数为`(__int64)&go_itab__ptr_os_File_comma__ptr_io_Writer`，第三个参数为结构体变量例如`(__int64)v1`。`v1`结构如下：

```c
v1[0]=(__int64)&PTYPE_string;
v1[1]=(__inat64)&off_xxxxxx; //即为输出字符串偏移
```

### 输入

函数名叫`fmt_Fscanln`，第一个参数为`(__int64)go_itab__ptr_os_File_comma__ptr_io_Writer`，第三个参数为结构体变量例如`(__int64)v1`。`v1`结构如下：

```c
v1[0]=(__int64)&RTYPE__ptr_string;
v1[1]=(__int64)p_string;
```

`p_string`的定义如下：

```c
p_string=(string *)runtime_newobject((__int64 *)&RTYPE_string);
```

输入后取指针：

```c
ptr=p_string->ptr;
```

`ptr`即指向输入内容，长度为`p_string->len`。

## 字符串

### 字符串比较

函数为`runtime_memequal`。
