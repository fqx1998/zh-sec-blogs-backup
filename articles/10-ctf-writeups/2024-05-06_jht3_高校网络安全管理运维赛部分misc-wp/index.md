---
title: 高校网络安全管理运维赛部分misc wp
author: jht3
blog_name: jht3の个人站
blog_url: https://jht3qaq.github.io/
source_url: https://jht3qaq.github.io/2024/05/06/%E9%AB%98%E6%A0%A1%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E8%BF%90%E7%BB%B4%E8%B5%9B%E9%83%A8%E5%88%86misc-wp
published_at: '2024-05-06'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
summary: 包含SecretDB和f or r两题
license: 版权归原作者所有
content_hash: sha256:0e89fc8a079bfa253190efc4f71831a5a47737dc311b9da6f58f65ac83fa6a12
---

> **原文标题**：高校网络安全管理运维赛部分misc wp
> **作者 / 博客**：jht3（[jht3の个人站](https://jht3qaq.github.io/)）
> **原文链接**：<https://jht3qaq.github.io/2024/05/06/%E9%AB%98%E6%A0%A1%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E8%BF%90%E7%BB%B4%E8%B5%9B%E9%83%A8%E5%88%86misc-wp>
> **发布日期**：2024-05-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1. SecretDB

一个sqlite数据库，直接查看发现flag表只剩一条记录：

![](./images/01.webp)

看样子前41个记录应该是被删了，每个记录包含了一个sort和一个message两个值。

根据[SQLite3数据库文件结构解析](https://www.cnblogs.com/jiangcsu/p/6569045.html)，可以对文件中的记录进行解读：

![](./images/02.webp)

![](./images/03.png)

因为记录的格式固定，很容易根据`04 00 01`找到其他被删掉的记录：

![](./images/04.webp)

因为后面跟的type是0F，可以算出是长度为1的字符串类型，此时可以根据`04 00 01 0F`序列找出部分flag的sort和message记录，但是找完之后发现和实际flag差很多，就直接以`0F`作为目标进行搜索，找出0F后面跟着的所有sort和message：

![](./images/05.webp)

排除掉一些明显不不是字符的message后得到如下flag：

![](./images/06.webp)

有一位死活还原不出来了 就硬猜吧 最后得出flag：`flag{f6291bf0-923c-4ba6-82d7-ffabba4e8f0b}`

## 2. f or r

根据[探究Windows 10 累积更新与系统文件变化](https://zhuanlan.zhihu.com/p/655163098)可以得知当windows想要更新一个文件时，会携带两个差分文件f和r，在更新一个文件时，windows会先将当前版本的文件用当前版本的r回退到RTM版本，然后用RTM版本的文件用f更新到最新版。

而差分文件是使用[ApplyDeltaB函数](https://learn.microsoft.com/zh-cn/windows/win32/devnotes/msdelta-applydeltab)来对一个文件进行更改，在[github](https://gist.github.com/wumb0/9542469e3915953f7ae02d63998d2553)上有现成的python脚本可以调用此函数。

因此我们要做的就是找出我们系统中的curl，回退到RTM版本，然后进行更新。

找到当前版本的curl和对应的补丁：

回退和更新，如果提示Error Code 13那就是文件校验没通过，应用差分文件失败，应该重新检查自己的输入文件是否符合差分文件的要求：

![](./images/07.webp)

然后拖进IDA里搜索flag发现和version绑在一起：

![](./images/08.webp)

因此通过`--version`命令查看flag：

![](./images/09.webp)
