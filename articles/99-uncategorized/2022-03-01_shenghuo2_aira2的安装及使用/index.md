---
title: aira2的安装及使用
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/58
published_at: '2022-03-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hugo
- FixIt
- 知识
summary: 介绍Aria2是一款开源下载工具，可帮助简化不同设备和服务器之间的下载过程。它支持磁力链接、BT种子、http等类型的文件下载，与迅雷及QQ旋风相比，Aria2有着优秀的性能及较低的资源占用,架构本身非常轻巧，通常只需要4兆字节（HTTP下载）到9兆字节（用于BitTorrent交互）之间。最重要的
license: 版权归原作者所有
content_hash: sha256:0a4e116f9a1e771ac874e8872806481cb0c1ede4bf9ba543417e777d2b5d0b43
---

> **原文标题**：aira2的安装及使用
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/58>
> **发布日期**：2022-03-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

## 介绍

Aria2是一款开源下载工具，可帮助简化不同设备和服务器之间的下载过程。它**支持磁力链接、BT种子、http等类型**的文件下载，与迅雷及QQ旋风相比，Aria2有着优秀的性能及较低的资源占用,架构本身非常轻巧，通常只需要4兆字节（HTTP下载）到9兆字节（用于BitTorrent交互）之间。最重要的一点是Aria2完全免费！

## 安装

**官方安装**

wget以及apt的软件库中自带aria2 可以一键安装

```
yum install aria2  #CentOS系统
apt-get install aria2  #Debian/Ubuntu系统
```

如果apt装不上就更新一下软件源

```
apt-get upgrade
apt-get update
```

centos同理

```
yum install epel-release #安装 epel 源
```

*配置的方式有些复杂，建议直接用脚本安装或者百度*

**脚本安装**

```
wget -N --no-check-certificate https://raw.githubusercontent.com/ToyoDAdoubiBackup/doubi/master/aria2.sh && chmod +x aria2.sh && bash aria2.sh
#备用地址
wget -N --no-check-certificate http://209.141.32.77:7998/chfs/shared/share/aria2.sh && chmod +x aria2.sh && bash aria2.sh
```

## 使用

使用`aria2 -h`查看完整命令帮助

**1、直链下载**

下载直链文件，只需在命令后附加地址，如：

```
aria2c http://xx.com/xx
```

如果需要重命名为yy的话加上`--out`或者`-o`参数，如：

aria2c –out=yy <http://xx.com/xx>

aria2c -o yy <http://xx.com/xx>

使用aria2的分段和多线程下载功能可以加快文件的下载速度，对于下载大文件时特别有用。`-x` 分段下载，`-s` 多线程下载，如：

```
aria2c -s 2 -x 2 http://xx.com/xx
```

这将使用2个连接和2个线程来下载该文件

**2、BT下载**

种子和磁力下载：

```
aria2c ‘xxx.torrnet‘
aria2c '磁力链接'
```

列出种子内容：

```
aria2c -S xxx.torrent
```

下载种子内编号为1、4、5、6、7的文件，如：

```
aria2c --select-file=1,4-7 xxx.torrent
```

设置bt端口：

```
aria2c --listen-port=3653 ‘xxx.torrent’
```

**3、限速下载**

单个文件最大下载速度：

```
aria2c --max-download-limit=300K -s10 -x10 'http://xx.com/xx'
```

整体下载最大速度：

```
aria2c --max-overall-download-limit=300k -s10 -x10 'http://xx.com/xx'
```

## 题外话

可以安装网页端辅助使用，拿个大带宽的服务器下个电影啥的多好

aria2Ng的安装教程：http://blog.shenghuo2.top/index.php/archives/60/
