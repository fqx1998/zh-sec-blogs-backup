---
title: linux动态加载 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/05/linux%E5%8A%A8%E6%80%81%E5%8A%A0%E8%BD%BD
published_at: '2022-04-02'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: linux动态加载
license: 版权归原作者所有
content_hash: sha256:d14125e3a5e6c78acabf289dd6b830b99c47f702a6209d08de957af7cf8d445e
---

> **原文标题**：linux动态加载 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/05/linux%E5%8A%A8%E6%80%81%E5%8A%A0%E8%BD%BD>
> **发布日期**：2022-04-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了Linux下的动态加载机制，包括如何查看ELF文件和动态库链接器/加载器的功能。文章首先提到通过查看环境变量flag来获取加载信息，并解释了权限问题。接着，文章详细介绍了elf文件的概念和动态库链接器/加载器的作用，特别是ld-linux.so.2在系统中的角色。最后，文章展示了如何使用ldd命令来查看应用程序依赖的动态库，并通过一个实际的例子展示了如何使用这些工具。

linux动态加载

### linux 动态加载

## 查看环境

先给了 755
他自己传了 flag 等于告诉我们在哪了
然后限到了 644
不想让我们直接看

> 都到这一题了权限应该不用讲了

提示给了 shell
且不需要提权

![在这里插入图片描述](./images/01.webp)

于是需要新学一个东西
动态加载

## Linux ELF Dynaamic Loader

### elf 文件

elf 文件是 linux 下的可执行文件
文件头为 elf

> 不知道是靶机还是蚁剑虚拟终端的问题 没法 vi
> 直接 cat 就能看到了
>
> ![在这里插入图片描述](./images/02.webp)

### 动态库链接器/加载器

- 当需要动态链接的应用被操作系统加载时
- 系统必须要定位然后加载它所需要的所有动态库文件
- 在 Linux 环境下，这项工作是由 ld-linux.so.2 来负责完成的
- 执行操作时操作系统会将控制权交给 ld-linux.so
- 而不是交给程序正常的进入地址
- ld-linux.so.2 会寻找然后加载所有需要的库文件，然后再将控制权交给应用的起始入口。

### ldd 命令

使用 ldd 命令即可查看
简便的 shell 命令依赖哪些动态加载库

![在这里插入图片描述](./images/03.webp)

![在这里插入图片描述](./images/04.webp)

## 姿势

在 cat elf 文件时
看到第一行后面/lib64/ld-linux-x86-64.so.2 动态库
并且在 ldd
可以看到 ls 和 cat 动用他了
用！

![在这里插入图片描述](./images/05.webp)

这是他的介绍
执行

Shell

```shell
/lib64/ld-linux-x86-64.so.2 /readflag
```

get

[#web](/tags/web/) [#linux](/tags/linux/) [#动态加载](/tags/%E5%8A%A8%E6%80%81%E5%8A%A0%E8%BD%BD/) [#ctfhub](/tags/ctfhub/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/05/linux%E5%8A%A8%E6%80%81%E5%8A%A0%E8%BD%BD/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
