---
title: 2025ciscn&第三届ccb半决赛-Pwn-Wp | Sw0rd
author: langx1ng
blog_name: a blog for Sw0rd | Sw0rd
blog_url: https://langx1ng.github.io/
source_url: https://langx1ng.github.io/2026/03/25/2025-ccb%E5%8D%8A%E5%86%B3%E8%B5%9Bawdp-pwn
published_at: '2026-03-24'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: 'First Post: 2026-03-25 Last Update: 2026-03-24 Page View: loading... 这次也是只防不攻了 一道菜单题： 在delete函数(已更换函数名)中存在uaf，只是把size清空为零，并未把实际存储数据的内存区域指针清零，
  直接在汇编中修改size为实际存储数...'
license: 版权归原作者所有
content_hash: sha256:016ff7b63394fd870f78bf1c42a84aa27a0fd89ab0d37e44a16052196460d6ed
---

> **原文标题**：2025ciscn&第三届ccb半决赛-Pwn-Wp | Sw0rd
> **作者 / 博客**：langx1ng（[a blog for Sw0rd | Sw0rd](https://langx1ng.github.io/)）
> **原文链接**：<https://langx1ng.github.io/2026/03/25/2025-ccb%E5%8D%8A%E5%86%B3%E8%B5%9Bawdp-pwn>
> **发布日期**：2026-03-24 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 2025ciscn&第三届ccb半决赛-Pwn-Wp

First Post:

2026-03-25

Last Update:

2026-03-24

Page View: loading...

---

这次也是只防不攻了

# broken_manager

#### fix：

一道菜单题：

在delete函数(已更换函数名)中存在uaf，只是把size清空为零，并未把实际存储数据的内存区域指针清零，

直接在汇编中修改size为实际存储数据的内存区域指针，使其清零，size不需清零

修改后：

![截图 2026-03-22 13-11-52](./images/01.webp)

![截图 2026-03-22 13-12-22](./images/02.webp)

qword_50c0就是我们的实际存储数据的内存区域指针，修复成功

###### attack：

(待赛后复现)

# catchme-wp

##### fix:

菜单堆题

题目中的delete函数(已更改过变量名)存在uaf，未将存储堆块指针清零

原图：

![image-20260322132645804](./images/03.webp)

在eh_frame中写一段汇编代码将其清零

使delete执行完free操作后使用jmp跳转到我们所写的指针清零代码

修改后：

![image-20260322132942934](./images/04.webp)

![image-20260322132957538](./images/05.webp)

![image-20260322133018901](./images/06.webp)

执行完清零操作直接跳回原位继续操作

fix完毕

##### attack：

（没打）

[堆利用之House of Apple Prev →](/2026/02/15/%E5%A0%86%E5%88%A9%E7%94%A8%E4%B9%8BHouse%20of%20apple/)

∧[≡](#toc-div "To Catalog")
