---
title: 绕过密码卸载冰点
author: blog
blog_name: Easton Man's Blog
blog_url: https://blog.eastonman.com/
source_url: https://blog.eastonman.com/posts/uninstall-deepfreeze-without-password
published_at: '2018-07-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- application
summary: 冰点DeepFreeze是一款系统还原软件，可以防止病毒和恶意软件更改系统。冰点的权限非常高，是SYSTEM,普通的方法对它无效，下面介绍一种可以绕过密码卸载冰点还原的办法。
license: 版权归原作者所有
content_hash: sha256:24e199ec3de9ba5048c4153cddaed1e58b29efb1f3b7bc75ffa11c7ba79a0074
---

> **原文标题**：绕过密码卸载冰点
> **作者 / 博客**：blog（[Easton Man's Blog](https://blog.eastonman.com/)）
> **原文链接**：<https://blog.eastonman.com/posts/uninstall-deepfreeze-without-password>
> **发布日期**：2018-07-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Tools](/categories/tools/) · 2018-07-02 · zh

[#application](/tags/application/) · 1 min

# written in 2018 — details may be outdated

冰点DeepFreeze是一款系统还原软件，可以防止病毒和恶意软件更改系统。冰点的权限非常高，是SYSTEM,普通的方法对它无效，下面介绍一种可以绕过密码卸载冰点还原的办法。

前提:你可以操作机器的BIOS并选择引导顺序

## 获取Persi0.sys配置文件[#](#获取persi0sys配置文件)

提供一个7.3版本的
[Persi0.sys](https://get.bash.moe/deepfreeze/Persi0.sys)
更加通用的做法是找一台机器装一个一样版本的未启用还原的冰点Persi0.sys配置文件

Persi0.sys是冰点的配置文件，在C:\下

而如果我们正常进入系统，冰点的SYSTEM权限会使得没有人能读取或者写入这个文件(除非采用非常手段提权至SYSTEM)
所以我们要避开windows的权限限制

## 从U盘启动[#](#从u盘启动)

找一个可以启动的U盘，里面可以是Ubuntu安装盘，WinPE启动盘，甚至是Win10 OTG都可以
只要将上一步中的Persi0.sys复制到C:\下，再进入系统，就会发现冰点还原被关闭了，若是复制的配置文件是已知密码的，这时密码也一并知道了。

解除还原保护以后就可以正常卸载冰点了。
卸载的方法是再次打开安装所用的exe文件，安装文件会检测安装情况并提供卸载选项。
