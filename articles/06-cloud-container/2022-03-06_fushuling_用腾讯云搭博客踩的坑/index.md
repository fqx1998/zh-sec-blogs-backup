---
title: 用腾讯云搭博客踩的坑🤗🤗
author: fushuling
blog_name: fushulingのblog
blog_url: https://fushuling.com/
source_url: https://fushuling.com/index.php/2022/03/06/%E7%94%A8%E8%85%BE%E8%AE%AF%E4%BA%91%E6%90%AD%E5%8D%9A%E5%AE%A2%E8%B8%A9%E7%9A%84%E5%9D%91%F0%9F%A4%97%F0%9F%A4%97
published_at: '2022-03-06'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 首先，我买的是轻量应用服务器，纯纯的小水管，不过搭个没人看的博客应该绰绰有余了🥰 首先宝塔面板里官方推荐的上面…
license: 版权归原作者所有
content_hash: sha256:bc9daf9d146706a02f417b9ece75e495a410212e5919c7a9fc79c5416dc5af24
---

> **原文标题**：用腾讯云搭博客踩的坑🤗🤗
> **作者 / 博客**：fushuling（[fushulingのblog](https://fushuling.com/)）
> **原文链接**：<https://fushuling.com/index.php/2022/03/06/%E7%94%A8%E8%85%BE%E8%AE%AF%E4%BA%91%E6%90%AD%E5%8D%9A%E5%AE%A2%E8%B8%A9%E7%9A%84%E5%9D%91%F0%9F%A4%97%F0%9F%A4%97>
> **发布日期**：2022-03-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

首先，我买的是轻量应用服务器，纯纯的小水管，不过搭个没人看的博客应该绰绰有余了🥰

![](http://82.157.233.217/wp-content/uploads/2022/03/1.png)

首先宝塔面板里官方推荐的上面那个命令不知道为什么我总是下载不了，只有下面那个命令才能下载，不知道为什么😴😴

![](http://82.157.233.217/wp-content/uploads/2022/03/2-1.png)

```
curl -sSO http://download.bt.cn/install/install_panel.sh && bash install_panel.sh
```

不过这还没完，当你好不容易把宝塔面板安装完后，它会给你一个链接，用它给你的账号与密码让你用自己主机的浏览器访问，但因为我买的腾讯云有防火墙（其他云服务器也有），你要自己去腾讯云服务器管理面板的防火墙那里添加规则把8888和888端口打开（进和出）😂😂

![](http://82.157.233.217/wp-content/uploads/2022/03/3-1.png)

正常进入网站后台后，它会提醒你你的网站php版本只有5.6x,非常的不安全。不过php版本低确实不是很好，对手机端的优化还不算很好。百度了一下，原来linux的yum源不存在php7.x，所以我们要更改yum源，本来我想像https://www.cnblogs.com/ivy-zheng/p/11051574.html里面说的那一样，一步一步更改，非常的麻烦，好不容易更新完了之后，网站的php版本还是只有5.6x😋😋

回宝塔面板一看，原来这里还可以自动更新，根本不需要那么麻烦的一步一步在命令行更新😅😅

![](http://82.157.233.217/wp-content/uploads/2022/03/4.png)

从这里安装后还没完，还要去网站php命令行版本那里改成最新版😂😂

![](http://82.157.233.217/wp-content/uploads/2022/03/5-1.png)

这还没完，你只在这里改了服务器php版本，网站的php版本居然还是老版本🤔🤔我摸索半天，才发现还要去网站的设置那里更改一下php版本😥😥

![](http://82.157.233.217/wp-content/uploads/2022/03/6.png)

真是差不多得了，就不能一站式服务吗😅😅
