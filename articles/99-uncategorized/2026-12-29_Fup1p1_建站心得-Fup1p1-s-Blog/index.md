---
title: 建站心得-Fup1p1 's Blog
author: Fup1p1
blog_name: Fup1p1 's Blog-null
blog_url: https://www.fup1p1.cn/
source_url: https://www.fup1p1.cn/archives/%E5%BB%BA%E7%AB%99%E5%BF%83%E5%BE%97
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Fup1p1 傅晋元
summary: site.seo.description
license: 版权归原作者所有
content_hash: sha256:c5972495724d9b1961465fef93785f11c5f64f65d3fe47f58612847a10507795
---

> **原文标题**：建站心得-Fup1p1 's Blog
> **作者 / 博客**：Fup1p1（[Fup1p1 's Blog-null](https://www.fup1p1.cn/)）
> **原文链接**：<https://www.fup1p1.cn/archives/%E5%BB%BA%E7%AB%99%E5%BF%83%E5%BE%97>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 为何建站？

抽空再写。

# 了解到的知识

## ESC 云服务器

获得一台服务器[阿里云学生机](https://developer.aliyun.com/plan/student)
完成相关实践（阿里云开设的ESC相关课程），可免费使用两周。
我自己是购买了一年腾讯云服务器（阿里云服务器太贵了）

## Docker 容器技术

> Q:Docker是什么？
> A:Docker是时下热门的容器技术，是一种计算机虚拟化技术。

容器技术？虚拟化技术？
我们先了解没有虚拟化技术的物理服务器搭建过程。

### 物理服务器

物理服务器的缺陷

### 虚拟化技术

#### VMware类虚拟机

###### 虚拟机原理

##### 虚拟机设置

以我电脑上的vmware为例，我可以给每一个虚拟机分配内存，cpu核心数。

![QQ截图20220422145314](./images/01.webp)

##### 虚拟机启动

启动后，即可在上面部署应用。

![QQ截图20220422144846](./images/02.webp)

##### 虚拟机优点

1. 资源分配到不同虚拟机中，实现资源的合理配置。
2. 可以在物理服务器上直接部署，使更跟容易扩展。
3. 通过虚拟机虚拟出不同的物理资源，可以快速搭建云服务。
   （我这台2核心2G的云服务器就是这么来的。）

##### 虚拟机缺陷

会对物理服务器有资源上的消耗，因为每创建一台虚拟机，都要分配硬件以及一套完整的操作系统，都在占用服务器的资源。

#### Docker

##### Docker 原理

看这结构，像不像一艘货船，上面堆放着一个个集装箱。（其实这就是Docker的图标）

![](./images/03.webp)

##### Docker 核心概念

#### Docker与虚拟机比较

我就是采用docker容器部署我的博客，方便以后的迁移。

![QQ截图20220422203303](./images/04.webp)

这一个容器就是正在运行的博客。
我是从halo官方的镜像仓库拉取的镜像。
