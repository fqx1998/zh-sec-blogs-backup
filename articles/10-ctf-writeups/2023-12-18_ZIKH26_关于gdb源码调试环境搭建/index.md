---
title: 关于gdb源码调试环境搭建
author: ZIKH26
blog_name: ZIKH26's Blog
blog_url: https://zikh26.github.io/
source_url: https://zikh26.github.io/posts/c5c57579.html
published_at: '2023-12-18'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- CTF PWN IT
summary: 有时候我们要去追踪一些函数或是数据，需要用gdb动态调试并去结合着源码分析。下面介绍一下gdb源码调试的环境如何搭建
license: 版权归原作者所有
content_hash: sha256:bce45df57680cb0f5b0dcf1b1b492a5ee752c0cb2aecd42b78148be0c099c906
---

> **原文标题**：关于gdb源码调试环境搭建
> **作者 / 博客**：ZIKH26（[ZIKH26's Blog](https://zikh26.github.io/)）
> **原文链接**：<https://zikh26.github.io/posts/c5c57579.html>
> **发布日期**：2023-12-18 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

有时候我们要去追踪一些函数或是数据，需要用gdb动态调试并去结合着源码分析。下面介绍一下gdb源码调试的环境如何搭建

## glibc源码下载

glibc源码可以在下面这个链接下载

```
https://launchpad.net/ubuntu/+source/glibc/
```

![](./images/01.webp)

选择需要的glibc版本，我以2.27-3ubuntu 1.5为例

![image-20220415164406215](./images/02.webp)

选择这个最大的文件，下载。

然后拖到ubuntu里面解压

```bash
tar -xf filename
```

![image-20220415164603510](./images/03.webp)

新建一个大的文件夹，用来存放各个版本的glibc，然后进入新下载的glibc，ls看一下发现东西都在里面。然后我们需要去找源码所在的文件夹。

![image-20220415164836238](./images/04.webp)

## 找一下函数所在的源文件

比如我现在想进行exit源码调试，先去下面这个网站搜一下exit源码在哪个文件里面。

[在线查看源码网站](https://code.woboq.org/)

![](./images/05.webp)

进去之后，搜索想找的函数，然后就可以看到它所在的文件。发现exit.c在stdlib文件中。

![image-20220415165453694](./images/06.webp)

我们去看一下，果然是在stdlib中发现了exit.c

![image-20231218162715959](https://blog-1311372141.cos.ap-nanjing.myqcloud.com/images/202312181627227.png)

## 配置.gdbinit

然后pwd，复制一下路径。

![image-20220415165737197](./images/07.webp)

然后去用户目录下输入

```bash
vim .gdbinit
```

然后输入

```bash
dir  刚才复制的路径
```

效果如下

![image-20220415170846971](./images/08.webp)

最后保存一下就ok了。

然后gdb继续调试elf程序即可，等进入你装载进去的文件之后，就会自动展示glibc源代码。

## 最后效果

效果如下：

![image-20231218162412006](https://blog-1311372141.cos.ap-nanjing.myqcloud.com/images/202312181624346.png)

PS：如果调试其他函数没有出现源码，就说明没有导入成功对应的代码源文件，另外就是调试不同的程序，对应的glibc版本不要选错了。

参考博客：

[Glibc源码调试环境搭建 | TaQini](http://taqini.space/2020/11/01/glibc-debug-pwndbg/#Glibc%E6%BA%90%E7%A0%81%E8%B0%83%E8%AF%95%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA)
