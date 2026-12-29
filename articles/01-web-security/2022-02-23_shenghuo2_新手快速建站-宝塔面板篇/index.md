---
title: 新手快速建站-宝塔面板篇
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/10
published_at: '2022-02-23'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 知识分享
summary: 前言新手建站的话，有几种成本较低的方法可以用，比如 html的静态网站可以用阿里云的OSS存储，php的话可以去网上搜免费云虚拟空间,具体教程可以百度 域名也可以找免费的二级域名供应商，比如f3322 不过这些方法终归还是有一些限制，如果有余力的话还是拥有一个服务器较为方便(特别是学web的
license: 版权归原作者所有
content_hash: sha256:aa0f77e22dfe4b0aa65120230f804a82822dc47ef913cc7babd440884af818fe
---

> **原文标题**：新手快速建站-宝塔面板篇
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/10>
> **发布日期**：2022-02-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

# 前言

新手建站的话，有几种成本较低的方法可以用，比如

html的静态网站可以用阿里云的OSS存储，php的话可以去网上搜免费云虚拟空间,具体教程可以[百度](http://baidu.com)

域名也可以找免费的二级域名供应商，比如f3322

不过这些方法终归还是有一些限制，如果有余力的话还是拥有一个服务器较为方便(*特别是学web的*

## 前置准备

- 首先你需要一个最好开放80端口的服务器(国内要备案，具体就不写了
- 然后你需要一个可以更改dns的域名，一级二级都可以 没有就用数字IP也不是不行))))
  ##连接服务器##
- linux服务器用ssh连接 这边推荐finalshell，功能多，不过是不是完全免费
  输入服务商提供的IP和端口登录
- windows服务器用系统自带的远程桌面连接就可以了
  `win+r` 运行输入`mstsc`

## 宝塔面板

使用宝塔是因为有一个图形界面

这是官网介绍 [bt.cn](http://bt.cn)

> 安全高效的服务器运维面板
> 宝塔Linux面板是提升运维效率的服务器管理软件，支持一键LAMP/LNMP/集群/监控/网站/FTP/数据库/JAVA等100多项服务器管理功能。
> 有30个人的专业团队研发及维护，经过200多个版本的迭代，功能全，少出错且足够安全，已获得全球百万用户认可安装。

(我不是推销的 免费版不要钱

在命令行输入`curl -sSO http://download.bt.cn/install/install_panel.sh && bash install_panel.sh`

根据提示输入y 即可自动安装

安装完成后会显示登录网址以及账号密码

[![来自宝塔官方的图](./images/01.webp)](https://www.bt.cn/bbs/data/attachment/forum/202111/13/105615krynbpvpa3eakqkj.jpg?size=large)

### 千万不要泄露 如果忘了可以在命令行输入bt再次查询

[![R0GE25GB_AO%%B4~KF)HGWY.png](http://blog.shenghuo2.top/usr/uploads/2022/02/4256570958.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/4256570958.png?size=large)

第一次登录会让你登录宝塔账号以及同意用户协议 去注册一个就行

进去之后会提示要不要安装套件 安装lamp四件套就行

## 新建网站

点击左侧的网站-添加站点 然后输入你的域名

记得去域名托管商处添加一条A解析到你服务器的数字IP

[![HGVe7JNP)@~3C0QV}KM@PeR.png](http://blog.shenghuo2.top/usr/uploads/2022/02/3179035966.png)](http://blog.shenghuo2.top/usr/uploads/2022/02/3179035966.png?size=large)

默认不用改别的东西

添加好后可以点击`根目录`跳转到网站文件夹下

添加php或者html的网站文件就可以了 宝塔也可以在线编辑

输入你所绑定的网站域名就可以访问你的网站了
