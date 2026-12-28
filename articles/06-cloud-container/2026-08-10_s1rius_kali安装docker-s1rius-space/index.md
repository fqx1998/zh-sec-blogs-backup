---
title: kali安装docker | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/03/docker
published_at: '2026-08-10'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: 这里是S1rius AI，这篇文章介绍了在Kali Linux上安装Docker的过程以及Docker的常用命令。文章首先概述了Docker的重要性和基本概念，然后详细解释了Docker的底层原理，包括Namespaces和CGroups。Namespaces通过隔离进程树、网络接口等资源，实现了不同服务之间的完全隔离...
license: 版权归原作者所有
content_hash: sha256:65ad865a766ea8891c8b39a67509240b011c7c90b6691c9b74d152a47b265597
---

> **原文标题**：kali安装docker | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/03/docker>
> **发布日期**：2026-08-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了在Kali Linux上安装Docker的过程以及Docker的常用命令。文章首先概述了Docker的重要性和基本概念，然后详细解释了Docker的底层原理，包括Namespaces和CGroups。Namespaces通过隔离进程树、网络接口等资源，实现了不同服务之间的完全隔离；而CGroups则进一步限制了容器对宿主机器物理资源的访问，如CPU、内存等，从而确保了容器的资源使用不会相互干扰。

kali安装docker

## kali 安装 docker

Shell

```shell
apt-get update
apt-get install docker-engine
## 安装结束，打开docker服务
service docker start
## 验证安装，运行测试样例
docker --version
docker run hello-world
#测试
```

## docker 常用命令

Shell

```shell
docker --version
docker images
docker ps -a
docker run -d --name 123 -p 127.0.0.1:80:80 镜像名
docker stop 123
```

[其他常用命令见菜鸟教程](https://www.runoob.com/docker/docker-command-manual.html)

## dockers 底层原理

### Namespaces

> 命名空间是 Linux 为我们提供的`用于分离进程树、网络接口、挂载点以及进程间通信等资源`的方法。在日常使用 Linux 时，我们并没有运行多个完全分离的服务器的需要，但是如果我们在服务器上启动了多个服务，这些服务其实会相互影响的，每一个服务都能看到其他服务的进程，也可以访问宿主机器上的任意文件，这是很多时候我们都不愿意看到的，我们更希望运行在同一台机器上的不同服务能做到完全隔离，就像运行在多台不同的机器上一样。

### CGroups

> 我们通过 Linux 的命名空间为新创建的进程隔离了文件系统、网络并与宿主机器之间的进程相互隔离，但是命名空间并不能够为我们`提供物理资源上的隔离`，比如 CPU 或者内存，如果在同一台机器上运行了多个对彼此以及宿主机器一无所知的『容器』，这些容器却共同占用了宿主机器的物理资源。
> 如果其中的某一个容器正在执行 CPU 密集型的任务，那么就会影响其他容器中任务的性能与执行效率，导致多个容器相互影响并且抢占资源。如何对多个容器的资源使用进行限制就成了解决进程虚拟资源隔离之后的主要问题，而 Control Groups（简称 CGroups）就是能够隔离宿主机器上的物理资源，例如 CPU、内存、磁盘 I/O 和网络带宽。
> `在 CGroup 中，所有的任务就是一个系统的一个进程，而 CGroup 就是一组按照某种标准划分的进程，在 CGroup 这种机制中，所有的资源控制都是以 CGroup 作为单位实现的，每一个进程都可以随时加入一个 CGroup 也可以随时退出一个 CGroup。`

[#web](/tags/web/) [#kali](/tags/kali/) [#docker](/tags/docker/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/03/docker/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
