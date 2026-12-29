---
title: 彻底卸载 深信服(Sangfor) EasyConnect VPN 软件
author: Steesha
blog_name: Steesha
blog_url: https://blog.steesha.cn/
source_url: https://blog.steesha.cn/posts/ru-he-che-di-xie-zai-easyconnect-vpn-ruan-jian
published_at: '2025-12-09'
archived_at: '2026-12-29'
category: 13-network-system
tags: []
summary: EasyConnect是深信服 (sangfor) 开发的一款广泛用于高校的VPN软件，但是其在卸载后仍有非常多的残留文件与一个运行的服务，本文针对该点进行了比较完全的卸载处理。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:9893697d735523730afefe62597bb10d9877085d3fc258954a2fa8d77eaeb974
---

> **原文标题**：彻底卸载 深信服(Sangfor) EasyConnect VPN 软件
> **作者 / 博客**：Steesha（[Steesha](https://blog.steesha.cn/)）
> **原文链接**：<https://blog.steesha.cn/posts/ru-he-che-di-xie-zai-easyconnect-vpn-ruan-jian>
> **发布日期**：2025-12-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

EasyConnect是深信服 (sangfor) 开发的一款广泛用于高校的VPN软件，当你登录该软件后，它就会下载你的学校配置的信息，包括图标与名称，但是此软件的卸载后残留较多，并且会留下一个开机启动的服务不断监控特定的网站登录行为。

## 如何卸载

首先使用其本身的卸载程序，双击进行卸载。

![图 1 · EasyConnect 安装目录中的卸载程序](./images/01.webp)

图 1 · EasyConnect 安装目录中的卸载程序

删除所有数据

![图 2 · 卸载器中的控件、备份与登录信息清理选项](./images/02.webp)

图 2 · 卸载器中的控件、备份与登录信息清理选项

卸载完毕后，你会基本发现这个文件夹虽然“大部分被清理”，但是其实父文件夹Sangfor还是没有任何被清空的迹象。

使用Win+R打开服务管理器

![图 3 · 通过 services.msc 打开 Windows 服务管理器](./images/03.webp)

图 3 · 通过 services.msc 打开 Windows 服务管理器

找到Sangfor的服务，双击进去，Stop。

![图 4 · 服务列表中的 Sangfor VPN Security Protect Service](./images/04.webp)

图 4 · 服务列表中的 Sangfor VPN Security Protect Service

同样的，使用管理员模式的cmd，输入

Windows 命令行

```bat
sc delete SangforPWEx
```

彻底删除该服务

![图 5 · 管理员终端中的服务删除结果](./images/05.webp)

图 5 · 管理员终端中的服务删除结果

接下来，删除父文件夹Sangfor

![图 6 · 删除残留 Sangfor 目录的确认窗口](./images/06.webp)

图 6 · 删除残留 Sangfor 目录的确认窗口

下面是最复杂的一步，因为SangforNsp.dll会注入非常多的应用中来劫持网络通信，所以会导致删除时一堆占用。

![图 7 · SangforNsp.dll 被 VMware Workstation 占用的提示](./images/07.webp)

图 7 · SangforNsp.dll 被 VMware Workstation 占用的提示

此时重启电脑，记住 C:\Program Files (x86)\Sangfor 这个目录。重启完电脑再删除就行。

## 注册表清理

Computer\HKEY_CLASSES_ROOT\AppID\{51AB2D1A-ACB9-4155-AF3A-218C9DD44CC6}

Computer\HKEY_CLASSES_ROOT\TypeLib\{74566DCB-D678-476E-A46C-092F70F169CB}

Computer\HKEY_CURRENT_USER\Software\appdatalow\software\Sangfor

Computer\HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\UFH

Computer\HKEY_CURRENT_USER\Software\SANGFOR

Computer\HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows Defender\Exclusions\Paths\xxxxx (Sangfor会把自己加入Windows Defender Exclusive Path，不要直接删整个，只删Sangfor的就行)

Computer\HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Sangfor

Computer\HKEY_LOCAL_MACHINE\SYSTEM\ControlSet001\Services\SangforVnic

Computer\HKEY_LOCAL_MACHINE\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules (Sangfor的防火墙规则，只需要把里面Sangfor的清理，大概有3个，不要删除整个)

Computer\HKEY_USERS\.DEFAULT\Software\Sangfor
