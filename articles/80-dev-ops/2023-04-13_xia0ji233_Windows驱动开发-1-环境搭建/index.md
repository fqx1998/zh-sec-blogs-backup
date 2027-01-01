---
title: Windows驱动开发（1）——环境搭建
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2023/04/13/driver1
published_at: '2023-04-13'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 来学一下windows驱动开发，搁置了好久的计划，终于付诸实践。
license: 版权归原作者所有
content_hash: sha256:be668726b539e29f8506f92f75a055cc34ddc443ebe056929279bd855c3208ec
---

> **原文标题**：Windows驱动开发（1）——环境搭建
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2023/04/13/driver1>
> **发布日期**：2023-04-13 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

来学一下windows驱动开发，搁置了好久的计划，终于付诸实践。

今天的内容是环境搭建。

## 软件列表

- Visual Studio 2017
- SDK
- WDK

[配套安装包下载](env.zip)。

如果没有问题，新建项目应该可以看到 `Windows Driver` 选项

![](./images/01.webp)

如果看不到，尝试在安装目录下找到 `WDK.vsix` 双击安装扩展。

## 项目选项配置

这里我们需要选择合适的版本，确保 WDK 有安装这个版本，保证能够成功编译起来。

![](./images/02.webp)

第一步能编译好就算成功

![](./images/03.webp)
