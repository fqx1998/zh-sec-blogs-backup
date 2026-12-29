---
title: cobaltstrike插件CrossC2踩坑记录
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/c02f.html
published_at: '2020-11-23'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 日常
summary: 前言CrossC2面向企业自身及红队人员的安全评估框架，支持CobaltStrike对其他平台(Linux/MacOS/…)的安全评估，支持自定义模块，及包含一些常用的渗透模块。 使用直接下载https://github.com/gloxec/CrossC2/releases
  中的最新版即可，导入CNA后即可使用 4....
license: 版权归原作者所有
content_hash: sha256:848233c7d40749cdc2cb53b89e7bd1ec57035a76628fc6343f868d248b13c816
---

> **原文标题**：cobaltstrike插件CrossC2踩坑记录
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/c02f.html>
> **发布日期**：2020-11-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

`CrossC2`面向企业自身及红队人员的安全评估框架，支持CobaltStrike对其他平台(Linux/MacOS/…)的安全评估，支持自定义模块，及包含一些常用的渗透模块。

# 使用

直接下载<https://github.com/gloxec/CrossC2/releases> 中的最新版即可，导入CNA后即可使用

> 4.0需要下载4.0分支
>
> 4.1需要下载4.1分支

![image-20201123200819841](./images/01.webp)

![image-20201123200840431](./images/02.webp)

![image-20201123201016619](./images/03.webp)

# 踩坑

由于本机是win10，会出现以下2个问题：

## 1、丢失`ucrtbased.dll`问题

在直接运行genCrossC2.Win.exe时会报错，丢失丢失`ucrtbased.dll`。

![image-20201123201249883](./images/04.webp)

解决方案：安装VS2017或VS2019即可解决，文章后面会提供32位的dll下载，下载后移入`C:\Windows\System32`即可使用

## 2、windows下无法通过CNA中生成Linux beacon

这个坑浪费了一下午去解决，直接丢解决过程

### 定位问题

cna插件中的第3、4行需要替换为相应的路径

![image-20201123201504444](./images/05.webp)

第115行的 `$dialog = dialog("CrossC2 Payload Generator", %(uri => "/a", lport => "55413", beaconKey => "./.cobaltstrike.beacon_keys", rebind_lib => "null", listener => "Listener: ", system => "System: ", arch => "Arch: ", payload_type => "Payload_Type: ", outputFileName => "/tmp/CrossC2-test"), &dialogCallBack);` 需要修改，Windows中不存在`/tmp`目录，这里直接改为`$dialog = dialog("CrossC2 Payload Generator", %(uri => "/a", lport => "55413", beaconKey => "./.cobaltstrike.beacon_keys", rebind_lib => "null", listener => "Listener: ", system => "System: ", arch => "Arch: ", payload_type => "Payload_Type: ", outputFileName => "CrossC2-test"), &dialogCallBack);`，删掉`/tmp/`，直接生成在CS根目录下

第29行的`getSystemInfo` 函数，由于Windows中不存在`/usr/bin/uname`文件，删掉该函数，同时删掉`checkSpace`函数并全局搜索调用该函数的变量，一并删除。（不知道作者为什么要这么写。。。）

第89行`elog("genCrossC2 beacon -> ".$data[13]);`更改为`elog("genCrossC2 beacon -> ".$data[12]);`，获取生成的大小

# 最终成果

![image-20201123202220724](./images/06.webp)

一键上线

![image-20201123203133807](./images/07.webp)

# Ucrtbased.dll

[ucrtbased.dll](https://0x20h.com/resource/ucrtbased.dll)
