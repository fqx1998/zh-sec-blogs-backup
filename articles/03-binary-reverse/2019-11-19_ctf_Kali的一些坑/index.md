---
title: Kali的一些坑
author: ctf
blog_name: 书鱼
blog_url: https://ctf.org.cn/
source_url: https://ctf.org.cn/2019/11/19/%E4%B9%8B%E5%89%8D%E7%9A%84/Kali%E7%9A%84%E4%B8%80%E4%BA%9B%E5%9D%91
published_at: '2019-11-19'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: 不知道有没有人安装kali双系统的时候遇到这个 从光盘上读取数据出错，请确认光盘已被放置在驱动器中，如果重试以后开始无法工作，请检查光盘完整性，无法从光盘上拷贝文件，要重试吗,重试就在这里了，不重试只能退出 使用软碟通烧启动盘的时候写入方式为RAW能解决！！亲测
  emm，然后虚拟机有炸了，果然还是要看看教程，自己闯就有...
license: 版权归原作者所有
content_hash: sha256:8355706111a0578f6d62afc6d53721fb335c4b8fe8d45e6ccf55c1104c0e98f5
---

> **原文标题**：Kali的一些坑
> **作者 / 博客**：ctf（[书鱼](https://ctf.org.cn/)）
> **原文链接**：<https://ctf.org.cn/2019/11/19/%E4%B9%8B%E5%89%8D%E7%9A%84/Kali%E7%9A%84%E4%B8%80%E4%BA%9B%E5%9D%91>
> **发布日期**：2019-11-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 一、安装Kali双系统的坑

不知道有没有人安装kali双系统的时候遇到这个
`从光盘上读取数据出错，请确认光盘已被放置在驱动器中，如果重试以后开始无法工作，请检查光盘完整性，无法从光盘上拷贝文件，要重试吗`,重试就在这里了，不重试只能退出

![img](./images/01.webp)

#### 问题所在

使用软碟通烧启动盘的时候写入方式为RAW能解决！！亲测

![img](./images/02.webp)

### 二、Kali虚拟机安装后黑屏打不开

emm，然后虚拟机有炸了，果然还是要看看教程，自己闯就有很多问题
主要的问题是下面的2个选择，我默认回车了，然后GG

#### 切记：都选是！！虽然默认是否

![img](./images/03.webp)

![img](./images/04.webp)

### 三、Kali换源和虚拟机装了vm还不能复制文件？

我也很无奈鸭，装了vmtools也不行复制粘贴,
1.编辑源

```
vi /etc/apt/sources.list
```

2.新增如下源

```
deb http://mirrors.tuna.tsinghua.edu.cn/kali kali-rolling main contrib non-free
deb-src https://mirrors.tuna.tsinghua.edu.cn/kali kali-rolling main contrib non-free
deb http://mirrors.zju.edu.cn/kali kali-rolling main contrib non-free
deb-src http://mirrors.zju.edu.cn/kali kali-rolling main contrib non-free
deb http://mirrors.aliyun.com/kali kali main non-free contrib
deb-src http://mirrors.aliyun.com/kali kali main non-free contrib
deb http://mirrors.aliyun.com/kali-security kali/updates main contrib non-free
```

3.按照官方文档。

```
apt-get update
apt-get install open-vm-tools-desktop fuse
reboot
```

4.有一说一，确实有效
