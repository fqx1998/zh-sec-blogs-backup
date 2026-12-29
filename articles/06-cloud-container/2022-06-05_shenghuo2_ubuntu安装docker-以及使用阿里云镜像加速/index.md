---
title: ubuntu安装docker 以及使用阿里云镜像加速
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/152
published_at: '2022-06-05'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Hugo
- FixIt
- 知识
summary: 利用阿里云镜像在ubuntu上安装Docker 先换源换清华源 然后更新捏 安装docker 先更新到最新的软件版本 1 apt-get update 安装系统工具 1 apt-get -y install apt-transport-https
  ca-certificates curl software-proper...
license: 版权归原作者所有
content_hash: sha256:93c20823dd1b57f02221af0c61b86d5fbede9ea8c012cf5740aab26d76a0cca1
---

> **原文标题**：ubuntu安装docker 以及使用阿里云镜像加速
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/152>
> **发布日期**：2022-06-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2025-01-31，文中内容可能已过时。

# 利用阿里云镜像在ubuntu上安装Docker

## 先换源

换清华源

然后更新捏

## 安装docker

### 先更新到最新的软件版本

```shell
apt-get update
```

### 安装系统工具

```
apt-get -y install apt-transport-https ca-certificates curl software-properties-common
```

### 安装gpg证书

```
curl -fsSL https://mirrors.aliyun.com/docker-ce/linux/ubuntu/gpg | apt-key add -
```

### 写入阿里云镜像源地址

```
add-apt-repository "deb [arch=amd64] https://mirrors.aliyun.com/docker-ce/linux/ubuntu $(lsb_release -cs) stable"
```

### 再一次更新

```
apt-get -y update
```

### 安装docker

```
apt-get -y install docker-ce
```

### 测试docker是否正常启动

```
docker ps -a
```

## 修改docker源为阿里云镜像

如果sjs冇阿里云账号

可以用我的

不贴上来了捏
