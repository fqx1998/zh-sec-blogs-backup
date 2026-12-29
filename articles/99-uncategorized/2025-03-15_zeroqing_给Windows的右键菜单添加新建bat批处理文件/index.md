---
title: 给Windows的右键菜单添加新建bat批处理文件
author: zeroqing
blog_name: ZeroQing's blog
blog_url: https://www.zeroqing.com/
source_url: https://www.zeroqing.com/?p=66
published_at: '2025-03-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 快捷
- 批处理
- 新建
- 电脑技巧
summary: '前言 #最近在给系统美化的时候发现，想要创造批处理文件，就必须去右键新建一个txt文本文件，然后手动修改后缀名…'
license: 版权归原作者所有
content_hash: sha256:4a56b13c2d9d929dcf6597b15d877a1ab1bd283a27c2e6b1da5024e32653fc15
---

> **原文标题**：给Windows的右键菜单添加新建bat批处理文件
> **作者 / 博客**：zeroqing（[ZeroQing's blog](https://www.zeroqing.com/)）
> **原文链接**：<https://www.zeroqing.com/?p=66>
> **发布日期**：2025-03-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

#最近在给系统美化的时候发现，想要创造批处理文件，就必须去右键新建一个txt文本文件，然后手动修改后缀名为.bat，如果没有开后缀名显示还要去文件夹配置中开启显示后缀名……总之，这套连招对于总去配置bat的人来说就是噩梦。

这时候我就在想，为什么不能把它添加到右键新建菜单里面呢？于是我通过查阅Windows文档，最终总结出来以下方法：

## **一、新建文本文件**

单击鼠标右键，新建一个文本文档。

## **二、写入批处理代码**

双击打开新建的文本文件，在文本文件内写入以下代码：

```
@echo off
reg add HKCR\.bat\ShellNew /v nullfile /f >nul
reg add HKCR\batfile /ve /d testbat /f >nul
```

## **三、另存为批处理程序**

在新建的文本文档菜单栏点击文件 ，选择 另存为，修改后缀名为.bat

## **四、运行批处理程序**

当看到右键新建菜单出现了新建批处理的选项即为成功

同理，我们也可以通过同样的方式将注册表 前端文件 等 一并写入右键新建菜单
