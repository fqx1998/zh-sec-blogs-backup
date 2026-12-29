---
title: 内网渗透&域渗透常用DOS命令
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/study/91.html
published_at: '2016-03-11'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- hexo
- hexo-theme
- hexo-blog
- 内网渗透
- dos
- 域渗透
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:743e52c568d8df655472b9db92fe7fefaf631fc3a2dabe7bad8786cf5821c9ee
---

> **原文标题**：内网渗透&域渗透常用DOS命令
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/study/91.html>
> **发布日期**：2016-03-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

查看当前网卡配置信息,包括所属域以及IP段
`ipconfig /all`

查看域
`net view /domain`

查看当前域中的计算机
`net view`

查看CORP域中的计算机
`net view /domain:CORP`

Ping计算机名可以得到IP
`ping Wangsong-PC`

获取所有域的用户列表
`net user /domain`

获取域用户组信息
`net group /domain`

获取当前域管理员信息
`net group "domain admins" /domain`

查看域时间及域服务器的名字
`net time /domain`

添加普通域用户
`net user hack hack /add /domain`

将普通域用户提升为域管理员
`net group "Domain Admins" hack /add /domain`
