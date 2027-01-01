---
title: Linux上创建交换分区
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/84de9b61
published_at: '2017-10-05'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Linux
- hihi007
- hihi007's Blog
summary: Linux上创建交换分区 创建交换分区还是比较简单，我这边就不多少什么。 正文 1234567891011121314# 创建交换分区，并开机启动$ dd if=/dev/zero of=/swapfile bs=1M count=4096$
  mkswap /swapfile$ chmod 600 /swapfil
license: 版权归原作者所有
content_hash: sha256:859482705b5ba3f34f2399719a8833428240af3587961c384c82de2471a32ff0
---

> **原文标题**：Linux上创建交换分区
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/84de9b61>
> **发布日期**：2017-10-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2017-10-05Updated2019-08-15Words149Reading1m

# Linux上创建交换分区

> **创建交换分区还是比较简单，我这边就不多少什么。**

---

## 正文

```bash
# 创建交换分区，并开机启动
$ dd if=/dev/zero of=/swapfile bs=1M count=4096
$ mkswap /swapfile
$ chmod 600 /swapfile
$ vim /etc/fstab
# /swapfile	swap                      swap  defaults  0 0
$ swapon -a
$ free -h

# 释放内存
$ sync
$ echo 1 > /proc/sys/vm/drop_caches
$ echo 2 > /proc/sys/vm/drop_caches
$ echo 3 > /proc/sys/vm/drop_caches
```
