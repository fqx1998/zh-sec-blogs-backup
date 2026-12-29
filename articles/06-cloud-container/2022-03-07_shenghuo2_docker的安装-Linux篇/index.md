---
title: docker的安装 Linux篇
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/74
published_at: '2022-03-07'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Hugo
- FixIt
- 知识
summary: 介绍Docker 是一个开源的应用容器引擎，让开发者可以打包他们的应用以及依赖包到一个可移植的容器中,然后发布到任何流行的Linux或Windows操作系统的机器上,也可以实现虚拟化,容器是完全使用沙箱机制,相互之间不会有任何接口。
  概念 1）镜像images，事先做好一些基础功能（软件），可以在镜像上在
license: 版权归原作者所有
content_hash: sha256:b66d19d010deeb0147f4319bdbce2809e31444df05ee780d4b97cda319786c72
---

> **原文标题**：docker的安装 Linux篇
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/74>
> **发布日期**：2022-03-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

## 介绍

Docker 是一个开源的应用容器引擎，让开发者可以打包他们的应用以及依赖包到一个可移植的容器中,然后发布到任何流行的Linux或Windows操作系统的机器上,也可以实现虚拟化,容器是完全使用沙箱机制,相互之间不会有任何接口。

## 概念

> 1）镜像images，事先做好一些基础功能（软件），可以在镜像上在来安装新的内容。
>
> 2）容器container
>
> 3）数据卷volume，把数据映射到linux磁盘目录，业务把数据写入这个目录，容器重新启动时，自己加载数据卷，数据又恢复了。有问题的。（争论，数据库这种方式需求适不适合docker）
>
> 4）仓库repository，maven仓库概念一样
>
> *摘自https://blog.csdn.net/laughing1997/article/details/84305615*

关于常用命令 请看http://blog.shenghuo2.top/index.php/archives/75/

##安装##

**for centos** 高于centos7

- 一键脚本

  curl -fsSL <https://get.docker.com> | bash -s docker –mirror Aliyun
  curl -sSL <https://get.daocloud.io/docker> | sh
- 手动安装

使用官方源地址（较慢）

```
sudo yum-config-manager \
    --add-repo \
    https://download.docker.com/linux/centos/docker-ce.repo
```

清华大学源

```
sudo yum-config-manager \
    --add-repo \
    https://mirrors.tuna.tsinghua.edu.cn/docker-ce/linux/centos/docker-ce.repo
```

安装docker-ce

```
sudo yum install docker-ce docker-ce-cli containerd.io
```

- 启动 Docker

  sudo systemctl start docker
