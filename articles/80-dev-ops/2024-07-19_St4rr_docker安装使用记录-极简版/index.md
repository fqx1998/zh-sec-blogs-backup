---
title: docker安装使用记录（极简版）
author: St4rr
blog_name: St4rr's Blog
blog_url: https://www.blog.st4rr.top/
source_url: https://www.blog.st4rr.top/posts/a59e056f
published_at: '2024-07-19'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Technology
summary: 用到哪里写到哪里吧，随着使用的深入以后还会更新这篇文章 参考文章传送门： 文章一，文章二，文章三，文章四 Docker简介docker介绍Docker是一个可以用来装web应用的容器。Docker这个词的本义是码头工人，主要工作就是搬运那些“集装箱”，将它们搬运到相应的目的地去。Docker拥有着一个“超级码头”，或者...
license: 版权归原作者所有
content_hash: sha256:f4206388e42f51fef646390be8621d60f6709a61b766b9797d14779820447015
---

> **原文标题**：docker安装使用记录（极简版）
> **作者 / 博客**：St4rr（[St4rr's Blog](https://www.blog.st4rr.top/)）
> **原文链接**：<https://www.blog.st4rr.top/posts/a59e056f>
> **发布日期**：2024-07-19 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 用到哪里写到哪里吧，随着使用的深入以后还会更新这篇文章

参考文章传送门：

[文章一](https://blog.csdn.net/u012563853/article/details/125295985?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522172148665016800188528574%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=172148665016800188528574&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~top_positive~default-1-125295985-null-null.142%5Ev100%5Epc_search_result_base1&utm_term=ubuntu%20docker&spm=1018.2226.3001.4187)，[文章二](https://blog.csdn.net/q610376681/article/details/90483576?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522172136879616800211563088%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=172136879616800211563088&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~top_positive~default-2-90483576-null-null.142%5Ev100%5Epc_search_result_base1&utm_term=docker&spm=1018.2226.3001.4187)，[文章三](https://blog.csdn.net/jsnhux/article/details/89847109)，[文章四](https://www.runoob.com/docker/docker-dockerfile.html)

## Docker简介

### docker介绍

Docker是一个可以用来装web应用的容器。Docker这个词的本义是码头工人，主要工作就是搬运那些“集装箱”，将它们搬运到相应的目的地去。Docker拥有着一个“超级码头”，或者说一个巨大的物流中心，我们可以把我们的“集装箱”push到这个超级码头去，以便我们在另一个码头时可以将它直接pull过来，而不是就地复刻一个曾经我们拥有过的集装箱。

有些文章中会拿docker和虚拟机作对比，深入而又透彻，什么使用了LXC技术，不需要HyperV转换之类的，这里我就不再赘述了，总结来说就是docker容器更为轻量，运行起来更为快速。

### 镜像

镜像，英文image，也就是上面我们提到的”集装箱“，我们的那个”超级码头“也就是镜像源。镜像的联合文件系统我也不再在这里赘述，感兴趣可以自行跳入上面的传送门去了解。

### 容器

容器，英文名container，可以理解为镜像的实例化。镜像是不可编辑的，容器是可以编辑的。我们可以用一个镜像生成多个容器。容器与容器之间互不干扰。

## Docker安装

**说明：笔者电脑系统为Ubuntu 24.04 LTS，下面的操作都在root权限下进行**

### 卸载旧版

如果以前安装过，那么先卸载一下旧版docker，没有则无需卸载

```bash
apt-get remove docker docker-engine docker.io containerd runc
```

### 安装证书

```bash
apt update
```

```bash
apt-get install ca-certificates curl gnupg lsb-release
```

```bash
curl -fsSL http://mirrors.aliyun.com/docker-ce/linux/ubuntu/gpg | sudo apt-key add -
```

### 写入软件源

```bash
sudo add-apt-repository "deb [arch=amd64] http://mirrors.aliyun.com/docker-ce/linux/ubuntu $(lsb_release -cs) stable"
```

### 安装docker

```bash
sudo apt-get install docker-ce docker-ce-cli containerd.io
```

### 启动docker

```bash
systemctl start docker
```

### 安装一些工具

```bash
apt-get -y install apt-transport-https ca-certificates curl software-properties-common
```

重启一下docker

```bash
service docker restart
```

### 配置镜像

目前我使用的镜像地址：

```txt
https://docker.m.daocloud.io
```

/etc/docker应该是已经存在了，如果没有的话就用下面的命令去创建一下

```bash
mkdir -p /etc/docker
```

在/etc/docker路径下创建一个叫daemon.json的文件，编辑其内容如下：

```json
{
  "registry-mirrors": ["https://docker.1ms.run"]
}
```

重新加载一下daemon

```bash
systemctl daemon-reload
```

重启docker

```bash
systemctl restart docker
```

### 测试安装是否成功

我们先拉取一个hello-world的镜像

```bash
docker pull hello-world
```

运行一下

```bash
docker run hello-world
```

如果出现以下界面，则说明安装成功

![截图 2024-07-21 00-11-44](./images/01.webp)

## Docker简单命令

拉取镜像

```bash
docker pull 镜像名
```

删除本地镜像

```bash
docker rmi 镜像名
```

查看本地拥有的镜像

```bash
docker images
```

用某一镜像开启一个容器

```bash
docker run 镜像名
```

开启容器时在后台运行

```bash
docker run -d 镜像名
```

查看当前运行中的容器

```bash
docker ps
```

查看存在的容器（包括不在运行中的）

```bash
docker ps -a
```

停止运行某一容器

```bash
docker stop 容器ID（可通过上面的ps命令看到，可仅写ID的前几位）
```

删除某一容器

```bash
docker rm 容器ID
```

进入某一容器，以bash界面运行

```bash
docker exec -it 容器ID bash
```

想退出容器，则输入

```bash
exit
```

## Docker网络

说明：下文中客户端ip：192.168.3.18，服务端ip：192.168.3.25

这里简述一下如何在docker中跑一个对外的web服务，用nginx镜像举例

首先pull一下nginx的镜像

```bash
docker pull nginx
```

![截图-2024-07-21-14-08-49](./images/02.webp)

如果我们想让服务跑在服务端主机的11451端口，容器内跑在80端口，那么得用如下命令，在启动容器时做一个端口映射。**注意记得开启服务端主机的11451端口。**

```bash
docker run -d -p 11451:80 nginx
```

![截图-2024-07-21-14-16-37](./images/03.webp)

这里我们可以看一下这个容器的ID和运行情况

```bash
docker ps -a
```

![截图-2024-07-21-14-18-55](./images/04.webp)

可以看到已经成功运行了。

此时我们就可以用客户端浏览器去访问服务端的11451端口了，如果看到如下页面，那么就说明成功了。

![image-20240721142135086](./images/05.webp)

## Dockerfile

Dockerfile 是一个用来构建镜像的文本文件，文本内容包含了一条条构建镜像所需的指令和说明。通过定义一系列命令和参数，Dockerfile 指导 Docker 构建一个自定义的镜像。

dockerfile中的指令及其作用：

![image-20240809205825697](./images/06.webp)

要通过dockerfile构建镜像，首先切到dockerfile所在的目录下，然后执行下面的命令：

```bash
docker build -t 自定义镜像名 .
```

## 将镜像push到dockerhub

**首先你要有一个dockerhub账号**

假设已经在本地构建好了镜像，名为testimage，在dockerhub上账号的用户名是starr700

修改镜像名称（相当于copy了一个，不会覆盖原来的）

```bash
docker tag testimage starr700/testimage
```

push到dockerhub

```bash
docker push starr700/testimage
```
