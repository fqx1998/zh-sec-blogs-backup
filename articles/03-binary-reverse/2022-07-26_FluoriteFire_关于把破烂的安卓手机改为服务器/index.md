---
title: 关于把破烂的安卓手机改为服务器
author: FluoriteFire
blog_name: FluoriteFire
blog_url: https://fluoritefire.github.io/
source_url: https://fluoritefire.github.io/2022/07/27/%E5%85%B3%E4%BA%8E%E6%8A%8A%E7%A0%B4%E7%83%82%E7%9A%84%E5%AE%89%E5%8D%93%E6%89%8B%E6%9C%BA%E6%94%B9%E4%B8%BA%E6%9C%8D%E5%8A%A1%E5%99%A8
published_at: '2022-07-26'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags: []
summary: 总首先要获取root权限，然后安装几个软件，然后配置服务器即可（拜托，有一个服务器超爽的好吧 获取root首先是目前手机都有的BootLoader（BL锁），是部分手机官方为了保证手机的安全而设置于操作系统内核运行之前运行的一段小程序。
  如果未能解开BL锁，则用户无法自由进行刷机和root操作的。（还好我的是小米，直接...
license: 版权归原作者所有
content_hash: sha256:7e3d274f0c87560e0887833d574ac5e2a40290aab29869434e35fd67c7a2997a
---

> **原文标题**：关于把破烂的安卓手机改为服务器
> **作者 / 博客**：FluoriteFire（[FluoriteFire](https://fluoritefire.github.io/)）
> **原文链接**：<https://fluoritefire.github.io/2022/07/27/%E5%85%B3%E4%BA%8E%E6%8A%8A%E7%A0%B4%E7%83%82%E7%9A%84%E5%AE%89%E5%8D%93%E6%89%8B%E6%9C%BA%E6%94%B9%E4%B8%BA%E6%9C%8D%E5%8A%A1%E5%99%A8>
> **发布日期**：2022-07-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 总

首先要获取root权限，然后安装几个软件，然后配置服务器即可
（拜托，有一个服务器超爽的好吧

---

### 获取root

首先是目前手机都有的BootLoader（BL锁），是部分手机官方为了保证手机的安全而设置于操作系统内核运行之前运行的一段小程序。

如果未能解开BL锁，则用户无法自由进行刷机和root操作的。
（还好我的是小米，直接进到官网可以申请解锁
