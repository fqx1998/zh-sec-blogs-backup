---
title: retdec的安装 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/mips-decompiler-retdec-install-guide.html
published_at: '2018-07-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 最近retdec 把 remote api 给阉割了，导致不能remote 反编译
license: 版权归原作者所有
content_hash: sha256:1571d3ec440780816cd4cb5633200f06cc21a879613f765d1311be6054f67dbc
---

> **原文标题**：retdec的安装 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/mips-decompiler-retdec-install-guide.html>
> **发布日期**：2018-07-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20180726

环境：windows 7

IDA版本： 7.0

分两步走：

## 安装retdec-ida-plugin

**下载plugin**

从 <https://github.com/avast-tl/retdec-idaplugin> 下载retdec-idaplguin,由于我的ida 版本是7.0 就此，我们选择5.0 的windows版本（如果是ida 6.8 请选择 4.0版本）

**安装**

将下载后的plugin 安装到ida的plguin目录下：

## 安装 retdec 反编译工具

<https://github.com/avast-tl/retdec> 官方的github就此做了详细说明，我这里大概简述下：

1. 下载 retdec ,[https://github.com/avast-tl/retdec/releases，由于我们是ida](https://github.com/avast-tl/retdec/releases%EF%BC%8C%E7%94%B1%E4%BA%8E%E6%88%91%E4%BB%AC%E6%98%AFida) 7.0版本，就此选择**v3.1**

（如果是ida 6.8 请选择 v3.0版本）

2. 解压压缩包到某一目录下即可
3. 安装 [Microsoft Visual C++ Redistributable for Visual Studio 2015](https://www.microsoft.com/en-us/download/details.aspx?id=48145)
4. 安装 [MSYS2](http://www.msys2.org/) 并设置好环境变量（Path下）
5. 在 ida 的 菜单栏中，选择 option->Retdec plguin option

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/retdec-hotkey.jpg)

就此就可以使用了啦~ 撒花

## 小建议

IDA 6.8 配 v3.0 + retdec-plugin-4.0版本食用效果最佳。比较推荐这个版本的配置。

## 2019-01-13 更新

在先知看到有人引用我了我的博客，所以我做一个更新

<https://github.com/avast-tl/retdec-idaplugin> 中的 retdec-idaplugin 已经更新到了 v7.0

[![](https://bestwing.me/Users/swing/Desktop/Blog/hexo/source/_posts/20190114000321.png)](/Users/swing/Desktop/Blog/hexo/source/_posts/20190114000321.png)

第一步 ，依然是将 ida plugin 安装到相应目录里

第二步，下载 retdec

retdec 更新到 3.2 版本了。

现在与以前不同的是，现在采用了 Python 脚本，已经不需要以前那些繁琐的工作了，只要设置好Python Path 就行了。

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190114002929.png)

并且，是得 Py3 ，设置好 decompiler 路径。

[![](./images/03.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190114003450.png)

EOFCHECKSUM_OK
