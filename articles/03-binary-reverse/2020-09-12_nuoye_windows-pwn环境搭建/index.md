---
title: windows pwn环境搭建
author: nuoye
blog_name: nuoye's blog
blog_url: https://nuoye-blog.github.io/
source_url: https://nuoye-blog.github.io/2020/09/12/2f169ae1
published_at: '2020-09-12'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- vmware
- windows
- pwn
summary: windows pwn环境搭建下载镜像并搭建虚拟机网站 这里下载win7 professional with sp1版本（即cn_windows_7_professional_with_sp1_vl_build_x64_dvd_u_677816.iso镜像）。
  接着新建虚拟机即可。 安装python选择版本2.7 下载...
license: 版权归原作者所有
content_hash: sha256:5aceb260fa7a1f44cd588e64a4fccebc49f711951b4cf9cefbbd6b6ad0f0ebb3
---

> **原文标题**：windows pwn环境搭建
> **作者 / 博客**：nuoye（[nuoye's blog](https://nuoye-blog.github.io/)）
> **原文链接**：<https://nuoye-blog.github.io/2020/09/12/2f169ae1>
> **发布日期**：2020-09-12 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 下载镜像并搭建虚拟机

[网站](https://msdn.itellyou.cn/)

这里下载`win7 professional with sp1`版本（即`cn_windows_7_professional_with_sp1_vl_build_x64_dvd_u_677816.iso`镜像）。

接着新建虚拟机即可。

## 安装python

选择版本2.7

下载地址：<https://www.python.org/downloads/release/python-2718/>

## 安装windbg

下载地址：<https://www.microsoft.com/en-us/download/details.aspx?id=8279>

## 安装wincheck

首先下载安装`cmake`：<https://cmake.org/download/>

安装`vcpkg`，项目地址：<https://github.com/microsoft/vcpkg>

PS：已经安装好了VS，没有这个环节的话不太清楚

运行命令即可安装完成：

```sh
set VCPKG_DEFAULT_TRIPLET=x64-windows
git clone https://github.com/microsoft/vcpkg
.\vcpkg\bootstrap-vcpkg.bat
vcpkg integrate install
```

接着下载wincheck，项目地址：<https://github.com/trailofbits/winchecksec>

修改其中的`CMakeLists.txt`，在`find_package`前添加下面两句命令（之前一直找不到包，卡了好久）：

```
set(pe-parse_DIR %vcpkg/buildtrees/pe-parse/x64-windows-rel/pe-parser-library)
set(uthenticode_DIR %vcpkg/buildtrees/uthenticode/x64-windows-rel/src)
```

其中`%vcpkg`为`vcpkg`的地址。

然后跟着命令走：

```sh
> vcpkg install pe-parse uthenticode
> git clone https://github.com/trailofbits/winchecksec.git
> cd winchecksec
> mkdir build
> cd build
> cmake ..
> cmake --build . --config Release
> .\Release\winchecksec.exe C:\Windows\notepad.exe
```

这样基本就完成winpwn的环境搭建。
