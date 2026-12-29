---
title: WSL/WSL2迁移笔记
author: c10udlnk
blog_name: c10udlnk' Blog
blog_url: https://c10udlnk.top/
source_url: https://c10udlnk.top/p/blogsFor-migrating-wsl
published_at: '2021-09-24'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- zero2one/入门
- u5eful
- 折腾经历
summary: WSL/WSL2迁移笔记
license: 版权归原作者所有
content_hash: sha256:22c3ea1021dd9e8cfc54208aa66635c439eada5007fc30ac6e2162c755e1aab7
---

> **原文标题**：WSL/WSL2迁移笔记
> **作者 / 博客**：c10udlnk（[c10udlnk' Blog](https://c10udlnk.top/)）
> **原文链接**：<https://c10udlnk.top/p/blogsFor-migrating-wsl>
> **发布日期**：2021-09-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

WSL默认把虚拟磁盘装在C盘，所以很容易导致C盘爆炸= =

为了帮C盘减轻负担，于是有了这篇WSL的迁移笔记。

# 查看wsl列表

首先用

```powershell
wsl --list --all -v
```

查看当前的子系统

![](./images/01.webp)

这边我们要迁移的是我日常默认使用的`Ubuntu-18.04`（可以看到现在是处于running状态，并且是wsl默认启动的子系统）。

# wsl导出备份

```powershell
wsl --export 子系统名称 备份包存放路径
```

导出备份tar包

![](./images/02.webp)

# 注销原wsl

```powershell
wsl --unregister 子系统名称
```

![](./images/03.webp)

这时再用`wsl --list --all -v`查看就会发现该子系统已不存在了

![](./images/04.webp)

# 导入wsl

```powershell
wsl --import 子系统名称 新路径 备份包存放路径
```

其中新路径要为空文件夹

![](./images/05.webp)

# 设置默认登录用户名

如果此时打开该子系统，会发现是默认以root身份登录的（这肯定不行啊hhh，并且shell也会跟着登录用户还原。

![](./images/06.webp)

所以在子系统中用`cat /etc/passwd`查看用户列表并找到之前用wsl时的默认登录用户名：

![](./images/07.webp)

然后在powershell里敲：

```powershell
子系统 config --default-user 上面的默认登录用户名
```

![](./images/08.webp)

把默认登录用户还原成以前用的那个。

![](./images/09.webp)

这样wsl迁移工作就大功告成啦~
