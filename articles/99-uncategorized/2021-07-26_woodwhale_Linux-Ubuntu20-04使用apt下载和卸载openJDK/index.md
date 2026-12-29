---
title: 【Linux】Ubuntu20.04使用apt下载和卸载openJDK
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/ubunut-install-openjdk
published_at: '2021-07-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: apt确实挺方便的...
license: 版权归原作者所有
content_hash: sha256:f277e73479428b8b3f2669142bba509f95dd088cdd9fa0058b6a3f40214dd171
---

> **原文标题**：【Linux】Ubuntu20.04使用apt下载和卸载openJDK
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/ubunut-install-openjdk>
> **发布日期**：2021-07-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Ubuntu20.04使用apt下载和卸载openJDK

## 前言

由于最近电脑装了ubuntu和win双系统，想再ubuntu上学习。在成功配置完系统之后，开始了配学习环境的旅程....

这次的是使用ubuntu的apt来进行openjdk的下载和卸载，不得不说linux的包管理系统真的香！

## 1、使用apt下载openJDK

我们先使用apt来下载openJDK

```bash
# 更新软件源
sudo apt update
# 查找openjdk，找到自己想要的版本
sudo apt search openjdk
# 安装openjdk
sudo apt install openjdk-11-jdk
```

![image-20210725113800355](./images/01.webp)

![image-20210724121938812](./images/02.webp)

![image-20210725113836951](./images/03.webp)

## 2、检查java是否安装成功

使用java -version查看java是否安装成功

```bash
java -version
```

![image-20210725114026491](./images/04.webp)

有版本的显示就是安装成功了

## 3、更换java版本

在学习过程中我们经常会学习不同版本的java的特性，这个时候需要我们配置其他版本的java来学习。

那么在ubuntu中如何更换java版本呢？

我们可以通过如下命令来更换java版本：

```bash
sudo update-alternatives --config java
```

如果我们只用apt安装过一个版本的java，那么会显示如下结果

![image-20210726160232587](./images/05.webp)

因为我这个时候只下载了一个openjdk11，所以显示**无需配置**

那么为了演示如何更换版本，我再用apt安装一个openjdk16

![image-20210726160457099](./images/06.webp)

在我们安装openjdk16之后，输入java -version

![image-20210726160550707](./images/07.webp)

这个时候如何更换为java11呢？

输入上面的指令

```bash
sudo update-alternatives --config java
```

![image-20210726160827961](./images/08.webp)

这个时候我们手动选择openjdk11，版本就会变更为openjdk11啦

## 4、java卸载

如果你想卸载某个apt安装的java版本，那么使用以下指令

```bash
sudo apt-get --purge remove openjdk-16-jdk

sudo apt-get --purge remove openjdk-16-jdk-headless

sudo apt-get --purge remove openjdk-16-jre

sudo apt-get --purge remove openjdk-16-jre-headless
```

我这里卸载的是openjdk16，其他版本的更改一下名字就行了

我们还可以通过以下指令来看我们安装了多少openJDK

```bash
apt list --installed | grep openjdk
```

那么我卸载完openjdk-16-jdk之后，就剩下openjdk-11jdk了

![image-20210726162316311](./images/09.webp)

那么这个时候我们再使用更改java版本的指令就会

![image-20210726162426468](./images/10.webp)

到这里openjdk16就卸载完成了！
