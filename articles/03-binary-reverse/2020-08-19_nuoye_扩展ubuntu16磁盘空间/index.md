---
title: 扩展ubuntu16磁盘空间
author: nuoye
blog_name: nuoye's blog
blog_url: https://nuoye-blog.github.io/
source_url: https://nuoye-blog.github.io/2020/08/19/e1fb1422
published_at: '2020-08-19'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- linux
- vmware
- ubuntu
summary: 前言VMware中的ubuntu16感觉用太多了存了很多软件，然后还要编译内核等需要的空间比较大，所以研究了下怎么扩展磁盘。 VMware中扩展磁盘点击磁盘，扩展： 修改为想要扩展的大小： 然后确定即可。 Linux中添加该磁盘空间在vmware中添加后还不算完成，需要在linux中将磁盘空间分配上去才行。
  下载软件g...
license: 版权归原作者所有
content_hash: sha256:bcb9d659bc9b26b4e39972922a77c9fbb055b6892ddd0ae4a79aaeba84296f23
---

> **原文标题**：扩展ubuntu16磁盘空间
> **作者 / 博客**：nuoye（[nuoye's blog](https://nuoye-blog.github.io/)）
> **原文链接**：<https://nuoye-blog.github.io/2020/08/19/e1fb1422>
> **发布日期**：2020-08-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

VMware中的ubuntu16感觉用太多了存了很多软件，然后还要编译内核等需要的空间比较大，所以研究了下怎么扩展磁盘。

## VMware中扩展磁盘

点击磁盘，扩展：

![image-20200819124028405](./images/01.webp)

修改为想要扩展的大小：

![image-20200819124044960](./images/02.png)

然后确定即可。

## Linux中添加该磁盘空间

在vmware中添加后还不算完成，需要在linux中将磁盘空间分配上去才行。

下载软件gparted并运行（需要root权限）:

```shell
$ sudo apt-get install gparted
$ sudo gparted
```

界面如下：

![image-20200819133847264](./images/03.webp)

因为这时候原有的空间和新添加的空间中间被分割了，所以需要先去掉swap等分区。

可以看到钥匙标志，表示该分区被锁定。选中linux-swap，右键选择Swapoff即可去除锁定:

![image-20200819134048074](./images/04.webp)

接着依次delete掉linux-swap和extended分区：

![image-20200819134149805](./images/05.webp)

可以看到在连在一起了，再右键点击ext4，选择Resize/Move，将空间分配进去：

![image-20200819134244736](./images/06.webp)

然后右键点击unallocated，将剩下的空间分配如下：

![image-20200819134407160](./images/07.webp)

然后选中extended下的unallocated，右键new，分配swap分区：

![image-20200819134638760](./images/08.webp)

接着点击

![image-20200819134725568](./images/09.webp)

，然后再右击linux-swap，选择swapon，即可完成分配。
