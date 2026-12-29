---
title: 【Linux】Ubuntu20.04使用apt安装tomcat9
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/ubuntu-tomcat
published_at: '2021-07-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: apt是个好东西...
license: 版权归原作者所有
content_hash: sha256:1ca6175c03ee353d5ae040ff426534c82ecd11239aafbbf0744db56a9cf1266d
---

> **原文标题**：【Linux】Ubuntu20.04使用apt安装tomcat9
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/ubuntu-tomcat>
> **发布日期**：2021-07-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Ubuntu20.04使用apt安装tomcat9

## 前言

系统环境：ubuntu20.04

java版本：openjdk version "11.0.11" 2021-04-20

开发环境：IDEA

## 1、apt安装

```bash
# 更新源
sudo apt update
# 在apt中搜索tomcat
sudo apt search tomcat
# 安装tomcat9和tomcat9-admin
sudo apt install tomcat9 tomcat9-admin
```

![image-20210725110108349](./images/01.webp)

![image-20210725110223348](./images/02.webp)

这样我们的tomcat9就安装好了，至于这种apt快捷安装的方法和网上自己在官网下载并自己配置环境变量的方法相比，要注意两点：

- **/usr/share/tomcat9** in Tomcat_Home.
- **/var/lib/tomcat9** in Tomcat base directory

## 2、tomcat配置

### 1.配置用户组

在我们安装好tomcat之后，我们需要把我们当前使用的用户配置参加到tomcat用户组

```bash
sudo usermod -a -G tomcat 你的用户名配
```

### 2.开启服务

配置好之后，我们开启或者关闭tomcat服务

```bash
sudo service tomcat9 start
sudo service tomcat9 stop
```

开启tomcat服务，我们查看tomcat服务的8080端口是否开启了

```bash
ss -ltn
```

![image-20210725110920442](./images/03.webp)

这里我是已经开启了，如果没有开启8080端口，那么我们设置防火墙开启8080端口

```bash
sudo ufw allow from any to any port 8080 proto tcp
```

这个时候我们在浏览器中访问

**http://127.0.0.1:8080**

如果成功那么页面如下：

![image-20210725111351035](./images/04.webp)

## 3、tomcat小结

最后提醒使用apt安装tomcat的友友们，tomcat很多组建是分开储蓄的

- 下载的软件的存放位置：**/var/cache/apt/archives**
- 安装后软件的默认位置：**/usr/share**
- 可执行文件位置：**/usr/bin**
- 配置文件位置：**/etc**
- lib文件位置：**/usr/lib**
- tomcat主目录 **/usr/share/tomcat9**
- tomcat基目录 **/var/lib/tomcat9**

## 4、使用IDEA配置tomcat

我们新建一个maven的webapp项目

在右上角点击参加配置

![image-20210725182314445](./images/05.webp)

在左上角点击加号，然后选择本地tomcat

![image-20210725182346317](./images/06.webp)

由于我们是apt下载的tomcat，我们这样配置

![image-20210725182426425](./images/07.webp)

然后这样就行了

![image-20210725182511340](./images/08.webp)

**注意**，如果你的8080端口有正在使用的程序，那么**tomcat换一个端口运行**就可以了（例如8081）

配置完成就是这样

![image-20210725182615067](./images/09.webp)

我们点击运行试试

![image-20210725182710017](./images/10.webp)

![image-20210725182659776](./images/11.webp)

这种情况就是成功运行啦！
