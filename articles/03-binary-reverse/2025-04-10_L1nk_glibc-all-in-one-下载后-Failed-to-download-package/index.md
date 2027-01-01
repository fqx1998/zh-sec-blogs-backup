---
title: glibc-all-in-one 下载后 Failed to download package 怎么办
author: L1nk
blog_name: Ocarina of Time
blog_url: https://li1nk3.github.io/
source_url: https://li1nk3.github.io/2025/04/11/glibc-all-in-one%20Failed%20to%20download%20package%E6%80%8E%E4%B9%88%E5%8A%9E
published_at: '2025-04-10'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- glibc-all-in-one
summary: glibc-all-in-one自行下载
license: 版权归原作者所有
content_hash: sha256:4b8b841b90aa88febdb5aacfc04c891e8266168fc6f6dd7438c9da4bdc38d2c6
---

> **原文标题**：glibc-all-in-one 下载后 Failed to download package 怎么办
> **作者 / 博客**：L1nk（[Ocarina of Time](https://li1nk3.github.io/)）
> **原文链接**：<https://li1nk3.github.io/2025/04/11/glibc-all-in-one%20Failed%20to%20download%20package%E6%80%8E%E4%B9%88%E5%8A%9E>
> **发布日期**：2025-04-10 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0x00 起因

在做 `LitCTF 2024 heap-2.27` 的时候，由于这个题是一个堆题，题目给了 libc 文件，打算先通过 `glibc-all-in-one` 得到对应的 ld 文件。

```bash
strings libc-2.27.so | grep 'ubuntu'
```

对应 glibc 版本为：`2.27-3ubuntu1.6_amd64`

# 0x01 下载失败

但是当我正想输入

```bash
./download 2.27-3ubuntu1.6_amd64
```

来下载时，得到的结果却是：

```bash
Getting 2.27-3ubuntu1.6_amd64
-> Location:https://mirror.tuna.tsinghua.edu.cn/ubuntu/pool/main/g/glibc/libc6_2.27-3ubuntu1.6.deb
-> Downloading libc binary package
Failed to download package from https://mirror.tuna.tsinghua.edu.cn/ubuntu/pool/main/g/glibc/libc6_2.27-3ubuntu1.6.deb
```

一开始以为是代理的问题，关掉了代理之后还是这样。于是我就点开链接看了一下，发现：

![](./images/01.webp)

貌似是镜像挂掉了，那只能手动下载安装了，我在网络上搜寻到一篇有讲到关于手动下载glibc的文章

> [patchelf 与 glibc-all-in-one](https://saurlax.com/blog/patchelf-and-glibc-all-in-one/)

其中提到了

![](./images/02.webp)

如果 `/glibc-all-in-one/list` 中没有所需的 glibc，还可以手动下载，我的情况是下载一直不成功，所以现在来尝试手动下载，进入文章中的网站

> <https://launchpad.net/ubuntu/+source/glibc>

![](./images/03.webp)

往下滑即可看到我们想要的版本，点击。
进去之后是这样一个页面，在 `Builds` 这一栏选择自己想要的架构

![](./images/04.webp)

我需要的是 `amd64` 架构的，所以点击 `amd64`：

![](./images/05.webp)

点开之后在 `Binary` 这一栏中寻找。到這一步都是跟那個网站中讲的是一样的，但是下载文件这里被他摆了一道，这个作者说的是下载这个文件

![](./images/06.webp)

但是我在 `Binary` 这一栏中下载完了之后继续跟着他的步骤走得不到想要的 libc 和 ld 文件：

![](./images/07.webp)

按照那篇文章中的做法，接下来是放到 `/glibc-all-in-one/debs/` 中

```bash
./extract debs/libc6-dbg_2.27-3ubuntu1.6_amd64.deb libs
```

# 0x02 下错东西了?

但是我得到的结果却与平常直接通过 `glibc-all-in-one` 下载的不一样，在 `extract` 之后，我的 `/glibc-all-in-one/libs` 是这样的:

![](./images/08.webp)

正常来说应该像 2.23 那样是一个正常的文件夹，但是 2.27 却分成了两个文件夹，当我跟进到最里面时：

![](./images/09.webp)

发现正常有 libc 和 ld 文件，但当我把这两个文件 patch 上去之后程序竟然无法运行了。

# 0x03 解决

直接说解决办法吧，要下载的文件应该是 `libc6 2.27-3ubuntu1.6` 才对：

![](./images/10.webp)

下载之后还是同样的步骤，放到 `/glibc-all-in-one/debs/`，然后运行 `./extract debs/libc6-dbg_2.27-3ubuntu1.6_amd64.deb libs` 即可得到想要的结果:

![](./images/11.webp)

里面的 ld 和 libc 文件都是正常能用的。
