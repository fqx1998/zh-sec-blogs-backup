---
title: git命令 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/02/git
published_at: '2025-11-03'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: git命令
license: 版权归原作者所有
content_hash: sha256:283bd22418296f71bee3d5cb891fcb1df7bf765ce50817ebba77e7f27980f2c2
---

> **原文标题**：git命令 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/02/git>
> **发布日期**：2025-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了Git版本控制系统中的常用命令，主要包括仓库创建、提交修改和远程操作三大部分。在仓库创建部分讲解了git init初始化本地仓库和git clone克隆远程仓库的方法；提交修改部分详细说明了git add添加文件到暂存区、git commit提交到本地仓库、git status查看状态、git rm删除文件以及git mv移动/重命名文件等操作；远程操作部分则介绍了git remote查看远程仓库、git pull拉取远程代码合并以及git push推送本地分支到远程仓库等关键命令，为Git初学者提供了基础操作指南。

git命令

## 创建仓库命令

### init

git init 命令用于在目录中创建新的 Git 仓库。
在文件夹中，会被创建出一个.git 的一个隐藏文件，这时，本地库已经初始化完成.

### clone

git clone 拷贝一个 Git 仓库到本地，让自己能够查看该项目，或者进行修改。
拷贝项目命令格式如下：

Shell

```shell
git clone [url]
```

## 提交与修改

### add

git add 命令可将该文件添加到暂存区。

添加一个或多个文件到暂存区

### commit

git commit 命令将暂存区内容添加到本地仓库中。
提交暂存区到本地仓库中:

Shell

```shell
git commit -m [message]
```

[message] 可以是一些备注信息。

### status

git status 命令用于查看在你上次提交之后是否有对文件进行再次修改。

### rm

git rm 命令用于删除文件。
如果只是简单地从工作目录中手工删除文件，运行 git status 时就会在 Changes not staged for commit 的提示。

### mv

git mv 命令用于移动或重命名一个文件、目录或软连接。

Shell

```shell
git mv [file] [newfile]
```

如果新文件名已经存在，但还是要重命名它，可以使用 -f 参数：

Shell

```shell
git mv -f [file] [newfile]
```

## 远程操作

### remote

显示所有远程仓库：

Shell

```shell
git remote -v
```

### pull

git pull 命令用于从远程获取代码并合并本地的版本。

Shell

```shell
git pull <远程主机名> <远程分支名>:<本地分支名>
```

### push

git push 命用于从将本地的分支版本上传到远程并合并。

Shell

```shell
git push <远程主机名> <本地分支名>:<远程分支名>
```

[#web](/tags/web/) [#git](/tags/git/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/02/git/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
