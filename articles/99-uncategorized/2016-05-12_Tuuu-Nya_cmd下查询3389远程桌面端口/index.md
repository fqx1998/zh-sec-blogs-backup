---
title: cmd下查询3389远程桌面端口
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/hacker/136.html
published_at: '2016-05-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- hexo
- hexo-theme
- hexo-blog
- cmd
- '3389'
- 远程桌面
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:4b7b2a7da0452c878afa7e2da2e9af82678fc776517602035480849ce462122b
---

> **原文标题**：cmd下查询3389远程桌面端口
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/hacker/136.html>
> **发布日期**：2016-05-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

不是什么新技术,通过读注册表来获取端口,之前用的时候一直在百度,然后用…

所以复制到自己博客来.. 可以方便点, 顺道给不知道的人科普…

在命令行下执行：

`REG query HKLM\SYSTEM\CurrentControlSet\Control\Terminal" "Server\WinStations\RDP-Tcp /v PortNumber`

返回：

![1961641127](./images/01.webp)

随后拿出来`0xd3d`，转换成10进制：

Windows下可以用计算器:

![2688019366](./images/02.webp)

Linux可参考这里：

<http://www.cnblogs.com/chengmo/archive/2010/10/14/1851570.html>
