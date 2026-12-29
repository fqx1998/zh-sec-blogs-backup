---
title: Pintools基本用法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/11/28/Pintools%E5%9F%BA%E6%9C%AC%E7%94%A8%E6%B3%95
published_at: '2023-11-28'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: Pintools基本用法安装Linux/Ubuntu下载源码，在source/tools/目录下找到文件夹MyPintools，把自己的mypintool.cpp复制过来（或用示例文件）。然后make，即： 1234cp mypintools.cpp
  source/tools/MyPintoolscd source/t...
license: 版权归原作者所有
content_hash: sha256:1232e71f7d712bb362e90a4eafca9f7a84c973223f6549a8a87a0e0692d02b52
---

> **原文标题**：Pintools基本用法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/11/28/Pintools%E5%9F%BA%E6%9C%AC%E7%94%A8%E6%B3%95>
> **发布日期**：2023-11-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 安装

### Linux/Ubuntu

下载源码，在`source/tools/`目录下找到文件夹`MyPintools`，把自己的`mypintool.cpp`复制过来（或用示例文件）。然后`make`，即：

```bash
cp mypintools.cpp source/tools/MyPintools
cd source/tools/MyPintools
make obj-ia32/mypintool.so TARGET=ia32 #32位架构
make obj-intel64/mypintool.so TARGET=intel64 #64位架构
```

### Windows

下载源码，将目录添加到环境变量。Pintools区分32位和64位，目录中的为32位的。为方便使用，将原`pin.exe`命名为`pin.bak`，不使用。新建`pin32.bat`，内容如下：

```bash
@echo off
%~dp0\ia32\bin\pin.exe %*
```

再新建`pin64.bat`，内容如下：

```bash
@echo off
%~dp0\intel64\bin\pin.exe %*
```

找到`source\tools\MyPinTool`目录下有个`MyPinTool.vcxproj`，拿VS打开生成解决方案，即可得`.dll`文件。

## 使用
