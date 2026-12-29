---
title: 某防火墙远程命令执行
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/firewall-rce
published_at: '2017-11-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:3de9b4d357e85a467d73eb752a84427aeac40e1ca218d4af1a297728e5489077
---

> **原文标题**：某防火墙远程命令执行
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/firewall-rce>
> **发布日期**：2017-11-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2017-11-15 18:39
更新时间: 2017-11-15 18:39

## 后门账号

防火墙的管理服务默认运行在 22、23 端口，需登录才能使用，默认的管理员用户密码为 administrator/bane@7766。除此此外，系统中还存在另一个用户：dump/dump，此用户在官方文档中并未提及，或者可以称为后门账号？

## dumpsh 命令注入

### 漏洞原理

dump 用户登录后的 console 为 dumpsh，该程序内对关键字做了较完善的黑名单+白名单过滤。

如图，程序中过滤了大量字符以避免命令注入：

![](./images/01.webp)

具体实现为：

![](./images/02.webp)

被过滤的字符为：`` ;<>|`&~!@#$%^*()\/' ``

并且限制了命令必须为 arp、closs、cpu、tcpdump 等其中之一：

![](./images/03.webp)

若命令为 tcpdump 则进入到 `parse_tcpdump` 函数，其中又过滤了 `-w`、`-f`、`-F` 参数：

![](./images/04.webp)

最后调用 `system` 执行命令：

![](./images/05.webp)

### 绕过字符过滤

可以看到用户的输入被带入到 `system` 函数中，但程序做了较严格的过滤导致无法注入特殊字符。这里的绕过用到了一个 tcpdump 命令的 tip，`-z` 参数：

![](./images/06.webp)

通过 `-z` 参数可以执行一个 binary 文件，测试如下：

![](./images/07.webp)

但问题是这个执行的命令不能自定义参数，只提供了 file 即保存的文件名一个参数，也就是说实际上执行的命令是 `cowsay /tmp/1`。那如何利用这个参数去执行自定义的命令呢？我想到的一个办法是「执行可以执行命令的程序」。

说起来比较绕，举个栗子：vi、ftp 等，以 vi 为例，执行如下命令：

```shell
tcpdump -n -i eth0 -G1 wrfile -z vi
```

然后在 vi 中执行命令或读写文件：

读写文件：`e /etc/passwd`

![](./images/08.webp)

执行命令：`!ls`

![](./images/09.webp)
