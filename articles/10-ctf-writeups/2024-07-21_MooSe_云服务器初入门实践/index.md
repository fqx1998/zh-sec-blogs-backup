---
title: 云服务器初入门实践
author: MooSe
blog_name: MooSe的小窝
blog_url: https://mooseqaq.github.io/
source_url: https://mooseqaq.github.io/2024/07/21/%E4%BA%91%E6%9C%8D%E5%8A%A1%E5%99%A8%E9%83%A8%E7%BD%B2
published_at: '2024-07-21'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF-Web 1
- Docker复现 1
- Linux 1
- Web-SSRF 1
- Web-awd 1
- Web-文件包含 1
- ctfshow 2
- 前端 2
- 数据库 1
- 文件包含 1
- 比赛 1
summary: 云服务器部署Docker关于Docker Docker是一种流行的容器化平台，它能够简化应用程序的部署和管理 下面将介绍在Ubuntu操作系统上安装Docker的步骤，以便我们可以开始使用Docker来构建和运行容器化应用程序。
  首先呢，需要有一个服务器，我用的是阿里云服务器 卸载自带dock
license: 版权归原作者所有
content_hash: sha256:5cee41094b68c642c45c455012953295373a99674b64e7c3f132ed9502ffe9da
---

> **原文标题**：云服务器初入门实践
> **作者 / 博客**：MooSe（[MooSe的小窝](https://mooseqaq.github.io/)）
> **原文链接**：<https://mooseqaq.github.io/2024/07/21/%E4%BA%91%E6%9C%8D%E5%8A%A1%E5%99%A8%E9%83%A8%E7%BD%B2>
> **发布日期**：2024-07-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

MooSe2024-07-212024-07-23

## 云服务器部署Docker

关于Docker

> Docker是一种流行的容器化平台，它能够简化应用程序的部署和管理
>
> 下面将介绍在Ubuntu操作系统上安装Docker的步骤，以便我们可以开始使用Docker来构建和运行容器化应用程序。

首先呢，需要有一个服务器，我用的是阿里云服务器

### 卸载自带docker

我们先检查并卸载老版本docker

- ubuntu下自带了docker的库，不需要添加新的源。
- 但是ubuntu自带的docker版本太低，需要先卸载旧的再安装新的。

注：docker的旧版本不一定被称为docker，[http://docker.io](https://link.zhihu.com/?target=http://docker.io) 或 docker-engine也有可能，所以我们卸载的命令为：

```bash
$ apt-get remove docker docker-engine docker.io containerd runc
```

### 安装

#### 更新软件包

在终端中执行以下命令来更新Ubuntu软件包列表和已安装软件的版本:

```
sudo apt update sudo apt upgrade
```

#### 安装docker依赖

Docker在Ubuntu上依赖一些软件包。执行以下命令来安装这些依赖:

```
apt-get install ca-certificates curl gnupg lsb-release
```

#### 添加Docker官方GPG密钥

我使用的是清化源

- 执行以下命令来添加Docker官方的GPG密钥:

```
curl -fsSL https://mirrors.tuna.tsinghua.edu.cn/docker-ce/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg
```

#### 设置稳定版仓库

```
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://mirrors.tuna.tsinghua.edu.cn/docker-ce/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

#### 更新源并安装Docker

```
sudo apt-get update

sudo apt-get install docker-ce docker-ce-cli containerd.io
```

#### 验证是否成功安装了docker

```
sudo systemctl status docker

docker --version
```

## 云服务器搭建DVWA

### 启动docker

- 首先启动docker

```
systemctl start docker
```

- 搜索dvwa镜像

```
docker search dvwa
```

![image-20240723212913725](./images/01.webp)

可以选这个citizenstig/dvwa

### 拉取镜像

- 拉取镜像

```
docker pull citizenstig/dvwa
```

ps:加个域名加载比较快`mirror.bytehack.club`、`hub.potat0w0.top`

![image-20240723213232499](./images/02.webp)

当我们镜像拉取完毕之后，就该弄容器了

### 布置容器

```php
docker images  //查看镜像

docker run --name Dvwa -d -p 8089:80  citizenstig/dvwa  //布置容器
-p：指定映射端口
-d：后台运行
--name：容器命名为XXX
```

- 在网页上打开`dvwa`

直接在网页上输入<http://xxxx:8000，xxx是你服务器的**外网**ip>

然后输入账号：admin密码：password登陆即可
