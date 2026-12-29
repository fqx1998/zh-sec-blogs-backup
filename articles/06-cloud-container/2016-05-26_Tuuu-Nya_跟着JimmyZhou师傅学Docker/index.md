---
title: 跟着JimmyZhou师傅学Docker
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/study/141.html
published_at: '2016-05-26'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- hexo
- hexo-theme
- hexo-blog
- Ubuntu
- docker
- 周师傅
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:85c8a424e57940a76ca2f88669b4e51ec105e19ea16758eb8fa7c9d12a39878a
---

> **原文标题**：跟着JimmyZhou师傅学Docker
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/study/141.html>
> **发布日期**：2016-05-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前段时间Docker爆了一个远程命令执行的漏洞，刚好自己对docker也比较感兴趣，前几天研究了一下Docker，恩，安装是没问题，概念也懂得差不多，但是尼玛完全不会用啊，于是约了我周师傅来教教我，目标是安装一个nginx、一个mysql、最终装一个typecho、开始～

## 安装Docker

我这里环境是ubuntu15.04，周师傅说可以`apt-get`安装，也可以用官方提供的方法，师傅也推荐用官方的，于是执行：

`curl -fsSL https://get.docker.com/ | sh`

好的,因为我1年前傻逼的装了一个32位的ubuntu，周师傅不愿意给我教了，

所以我重装系统了，本次文章到此结束，我们下期再见 23333

但是为了节省时间，我们最终决定还是先用虚拟机讲完Docker，再重装 2333

好的现在已经装好了虚拟机和Docker，我们继续～

![3977454809](./images/01.webp)

## 安装mysql

师傅直接给了命令，

`docker run —name mysql -d -e MYSQL_ROOT_PASSWORD=my-secret-pw -v /place/to/store/mysql:/var/lib/mysql mysql:5.6`

其中`--name`代表容器的名字，
`-d` 代表后台运行，如果不后台运行的话，直接运行起来就又关了。
`-e` 代表设置环境变量，为啥设置`MYSQL_ROOT_PASSWORD`请看[官方文档](https://hub.docker.com/_/mysql/)
`-v` 代表`卷`，也就是主机和容器共享的目录，大概格式是`主机上的目录:容器里的目录:其他选项`
`mysql:5.6` 代表软件和版本

和周叔叔聊了很久，命令也跑起来了，但是现在已经12点半了，我们都打算睡觉了～

OK，已经成功的安装了一个mysql的容器：

![](./images/02.webp)

然后可以运行如下命令进入mysql容器的shell环境：

`docker exec -it mysql /bin/bash`

如下图：

![](./images/03.webp)

其中`-it`的`i`指的是`交互式`，`t`指的是`伪终端`

如果要进入docker container的话，就一定要带上`-it`

后面`mysql -uroot -p`什么的就不再说了。

好了，现在已经12:38了,目前mysql已经装好了，师傅也要睡觉了，今天就到这里吧。

明天见～

## 安装php

`docker run --name phpfpm -d -v /data/web/typecho/wwwroot:/app --link mysql:mysql jimmyzhou/typecho-nginx-php`

![3156450824](./images/04.webp)

**公司同事推荐学习docker-machine/docker-compose/docker-swam**
