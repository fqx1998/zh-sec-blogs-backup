---
title: 浅记一下php>8.3编译安装xdebug
author: Potatowo
blog_name: Potatowo
blog_url: https://blog.potatowo.top/
source_url: https://blog.potatowo.top/2025/01/26/%E6%B5%85%E8%AE%B0%E4%B8%80%E4%B8%8Bphp-8-3%E7%BC%96%E8%AF%91%E5%AE%89%E8%A3%85xdebug
published_at: '2025-01-25'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Private
summary: 年轻人不懂事瞎记的
license: 版权归原作者所有
content_hash: sha256:71a3ab82a8eab93f726794b7f65d0bcad4c5c077934cbe639fef41a1268394fd
---

> **原文标题**：浅记一下php>8.3编译安装xdebug
> **作者 / 博客**：Potatowo（[Potatowo](https://blog.potatowo.top/)）
> **原文链接**：<https://blog.potatowo.top/2025/01/26/%E6%B5%85%E8%AE%B0%E4%B8%80%E4%B8%8Bphp-8-3%E7%BC%96%E8%AF%91%E5%AE%89%E8%A3%85xdebug>
> **发布日期**：2025-01-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

随手记

`nano $(which phpize)`，然后将下面两个目录修改你想给哪个版本的php装

![](./images/01.webp)

`git clone https://github.com/xdebug/xdebug.git`，把xdebug的源码git到本地

cd进去之后`./configure --enable-xdebug --with-php-config=/www/server/php/83/bin/php-config`

然后

`make`

`make install`

即可
