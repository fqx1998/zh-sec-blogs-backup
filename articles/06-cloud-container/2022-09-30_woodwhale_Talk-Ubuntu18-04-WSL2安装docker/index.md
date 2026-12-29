---
title: 【Talk】Ubuntu18.04 WSL2安装docker
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/wsl2-install-docker
published_at: '2022-09-30'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 如何在WSL2中安装Docker呢...
license: 版权归原作者所有
content_hash: sha256:2384d8ae2a5041a241f7e7d928426413ee2f96649f9f6533f568673e3d9434e7
---

> **原文标题**：【Talk】Ubuntu18.04 WSL2安装docker
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/wsl2-install-docker>
> **发布日期**：2022-09-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

使用win上的docker纯纯的折磨，不知道是审美变了还是啥，已经看不惯GUI操作了，感觉不如使用docker指令直接操作

而且win上的docker纯纯的慢，有时候不需要使用还会自动开机自启，本就不高配置的轻薄本更是雪上加霜

于是参考了网络上的教程，进行安装

## 安装

wsl2不推荐使用非docker-desktop来进行docker安装

如果使用`sudo apt install docker-re`是无法进行安装的

所以使用脚本进行安装

```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo service docker start
```

它推荐使用docker-desktop，如果想在wsl2种使用，等待20s就行了

![image-20220929194706212](./images/01.webp)

然后就是一系列的安装

最后说无法连接，因为wsl2不支持systemd，所以使用sysvinit启动

`sudo service docker start`

![image-20220929200528806](./images/02.webp)

好像到此就结束了，我遇到的问题就是docker官方源太慢了，所以使用了

`sudo sh get-docker.sh --mirror Aliyun`

非常的快就安装完了

为了不麻烦每次使用docker都需要sudo，给当前用户加入docker的权限组

```bash
sudo usermod -aG docker $USER
```

![image-20220929201216372](./images/03.webp)
