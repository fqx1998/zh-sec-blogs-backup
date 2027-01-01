---
title: dns.he.net批量操作工具
author: blog
blog_name: Easton Man's Blog
blog_url: https://blog.eastonman.com/
source_url: https://blog.eastonman.com/posts/batch-script-for-dns-he-net
published_at: '2017-11-01'
archived_at: '2027-01-02'
category: 13-network-system
tags:
- backend
summary: 萌咖有个域名,托管在dns.he.net,有500多个A记录要删除. 但是他官网不提供多选的功能. 所以花了点时间写了一个工具,支持批量删除记录.
license: 版权归原作者所有
content_hash: sha256:4fbe8bf1451de0e3599e7cd2e9ce389320bff1fbbb88a927a88d7fb37e580d9b
---

> **原文标题**：dns.he.net批量操作工具
> **作者 / 博客**：blog（[Easton Man's Blog](https://blog.eastonman.com/)）
> **原文链接**：<https://blog.eastonman.com/posts/batch-script-for-dns-he-net>
> **发布日期**：2017-11-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Ops](/categories/ops/) · 2017-11-01 · zh

[#backend](/tags/backend/) · 1 min

# written in 2017 — details may be outdated

Repost · [moeclub.org](https://moeclub.org)

[萌咖](https://moeclub.org)有个域名,托管在dns.he.net,有500多个A记录要删除.
但是他官网不提供多选的功能.
所以花了点时间写了一个工具,支持批量删除记录.

特点:

支持删除操作.
支持适配sub,进行删除.
支持添加记录.
更多待续…
用法:

下载地址:

```
wget --no-check-certificate -qO 'he.sh' 'https://moeclub.org/attachment/LinuxShell/he.sh' && chmod a+x he.sh
```

## 使用:[#](#使用)

- 可用参数

```
bash he.sh -u [用户名] -p [密码] -del/-add -sub -d [域名] -n [子域] -r [记录] -t [记录类型]
```

- 添加一个记录

```
bash he.sh -u [用户名] -p [密码] -add -d [域名] -n [子域] -r [记录] -t [记录类型]
```

- 删除一个记录

```
bash he.sh -u [用户名] -p [密码] -del -d [域名] -n [子域]
```

- 删除一批以某些字符开头的记录

```
bash he.sh -u [用户名] -p [密码] -del -sub -d [域名] -n [子域]
```

## 解释:[#](#解释)

[www.moeclub.org](http://www.moeclub.org)
子域: www
域名: moeclub.org

全文转载自[萌咖](https://moeclub.org)
