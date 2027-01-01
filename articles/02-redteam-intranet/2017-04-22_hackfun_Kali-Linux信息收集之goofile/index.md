---
title: Kali Linux信息收集之goofile
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2017/04/23/Kali-Linux%E4%BF%A1%E6%81%AF%E6%94%B6%E9%9B%86%E4%B9%8Bgoofile
published_at: '2017-04-22'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- kali linux
- information gathering
- 信息收集
- goofile
summary: '#0X00-GOOFILE介绍0X00 GOOFILE介绍 视频介绍：https://asciinema.org/a/31264 [https://asciinema.org/a/31264] 使用此工具可以在给定的域中搜索特定的文件类型。'
license: 版权归原作者所有
content_hash: sha256:a277f4a6d4d0ad42fab7175346e9f2f51dc00100faed23c6b17f016f1752298f
---

> **原文标题**：Kali Linux信息收集之goofile
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2017/04/23/Kali-Linux%E4%BF%A1%E6%81%AF%E6%94%B6%E9%9B%86%E4%B9%8Bgoofile>
> **发布日期**：2017-04-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 goofile介绍

视频介绍：<https://asciinema.org/a/31264>
使用此工具可以在给定的域中搜索特定的文件类型。

[goofile主页](https://code.google.com/p/goofile/) | [Kali goofile仓库](http://git.kali.org/gitweb/?p=packages/goofile.git;a=summary)

- 作者：Thomas Richards
- 证书：MIT

## 0x01 goofile功能

golismero - Web应用程序映射器

```
root@kali:~# goofile-------------------------------------|Goofile v1.5                       ||Coded by Thomas (G13) Richards     ||www.g13net.com                     ||code.google.com/p/goofile          |-------------------------------------Goofile 1.5用法: goofile [选项]       -d: 指定域名       -f: 指定文件类型 (扩展名如：pdf)示例:./goofile.py -d test.com -f txt
```

## 0x02 goofile用法示例

搜索域名(-d kali.org)中的PDF文件(-f pdf):

```shell
root@kali:~# goofile -d kali.org -f pdf-------------------------------------|Goofile v1.5                       ||Coded by Thomas (G13) Richards     ||www.g13net.com                     ||code.google.com/p/goofile          |-------------------------------------Searching in kali.org for pdf========================================Files found:====================docs.kali.org/pdf/kali-book-fr.pdfdocs.kali.org/pdf/kali-book-es.pdfdocs.kali.org/pdf/kali-book-id.pdfdocs.kali.org/pdf/kali-book-de.pdfdocs.kali.org/pdf/kali-book-it.pdfdocs.kali.org/pdf/kali-book-ar.pdfdocs.kali.org/pdf/kali-book-ja.pdfdocs.kali.org/pdf/kali-book-nl.pdfdocs.kali.org/pdf/kali-book-ru.pdfdocs.kali.org/pdf/kali-book-en.pdfdocs.kali.org/pdf/kali-book-pt-br.pdfdocs.kali.org/pdf/kali-book-zh-hans.pdfdocs.kali.org/pdf/kali-book-sw.pdfdocs.kali.org/pdf/articles/kali-linux-live-usb-install-en.pdf====================
```
