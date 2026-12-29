---
title: 在Docker中运行Kali Linux/Metasploit
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/Linux/165.html
published_at: '2016-08-20'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- hexo
- hexo-theme
- hexo-blog
- docker
- metasploit
- nmap
- kali linux
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:97b46fc4279361e1a3ad5e6958f09048d784e7d34579bd08041c0cbf6d47d359
---

> **原文标题**：在Docker中运行Kali Linux/Metasploit
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/Linux/165.html>
> **发布日期**：2016-08-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前几天爆出来一个zabbix的漏洞，想研究研究，看到群里别人搭建似乎很麻烦的样子，于是打算用Docker来搭建研究环境。

首先去Docker Hub搜索了一发zabbix：

![3133221197](./images/01.webp)

有好几个版本，也有我们想要研究的存在漏洞的版本。

好吧，似乎偏题了，这篇文章要讲的是在Docker中运行Metasploit。

笔记本换成Mac有一段时间了，之前本机装了metasploit，也跑起来了

但是后来因为各种ruby的问题，又跑不动了，原因未知，想到刚才就说是否可以用Docker来运行Metasploit

答案是可以的~~

还是先去搜索了一下Docker Image，使用命令：

```
docker search metasploit
```

![1303742877](./images/02.webp)

果然有很多，选了一个star比较多的，pull下来：

```
docker pull linuxkonsult/kali-metasploit
```

![2000686079](./images/03.webp)

先看下pull是否成功了：

```
docker images
```

![2809315826](./images/04.webp)

看到metasploit已然躺在那里，然后我们进入交互式shell看看:

```
docker run -it xxxx
```

xxx是Image ID，因为名字太长了…… 所以输入ID比较方便：

![1763104710](./images/05.webp)

此时已经可以进行主动攻击了，可以ping通外网：

![169203432](./images/06.webp)

随后如果我们要返回shell回来呢？

我们可以使用`-p`来把容器的端口映射到本机，然后照常反弹即可。

另外，我们知道在Metasploit命令行中，我们也可以运行系统命令，

所以Kali一些命令行下的程序也是可以运行的，这个系统是基于Kali Linux2.0的，比如Nmap：

![2006088901](./images/07.webp)

欢迎各位大神指教
