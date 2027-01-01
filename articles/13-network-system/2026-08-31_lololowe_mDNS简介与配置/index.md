---
title: mDNS简介与配置
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/posts/4b63
published_at: '2026-08-31'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- 计算机网络
- TCP
- lololowe
- 渗透测试
- 网络安全
summary: 这篇文章重点说明了mDNS的部署与使用方法，介绍了安装avahi daemon等服务并开启自启动的步骤，同时说明它是苹果Bonjour体系的核心技术，Windows和主流Linux发行版普遍支持。文章结合局域网环境解释了主机名解析的流程，并强调mDNS适用于设备发现、联机访问和网络诊断，便于管理员在
license: 版权归原作者所有
content_hash: sha256:28ccb4e4517f127ca801e63805887e97c4717a2357b3706de11ee564aa885318
---

> **原文标题**：mDNS简介与配置
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/posts/4b63>
> **发布日期**：2026-08-31 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[计算机网络](/categories/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[环境配置](/categories/%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE/)[计算机网络](/tags/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[DNS](/tags/DNS/)lololowe2026-08-312026-08-31

mDNS（Multicast DNS，多播DNS）可以在没有DNS服务器的局域网中，通过主机的mDNS服务查询其他主机的`主机名`+`.local`后缀获取IP地址。

mDNS协议由苹果公司主导([RFC 6762](/go.html?url=aHR0cHM6Ly9kYXRhdHJhY2tlci5pZXRmLm9yZy9kb2MvaHRtbC9yZmM2NzYy))开发，并集成在Bonjour服务中，其他系统，如[Windows](/go.html?url=aHR0cHM6Ly90ZWNoY29tbXVuaXR5Lm1pY3Jvc29mdC5jb20vYmxvZy9uZXR3b3JraW5nYmxvZy9tZG5zLWluLXRoZS1lbnRlcnByaXNlLzMyNzU3Nzc) 10/11，以及主流Linux发行版都预装了mDNS服务(avahi-daemon和avahi-utils软件包)。

例如Windows 11 ping PVE Linux的主机名，会通过mDNS解析出对方的IPv6链路本地地址：

![alt text](./images/01.webp)

也可以使用`-4`参数强制获取IPv4地址，并且在Windows上是可以省略`.local`后缀的：

![alt text](./images/02.webp)

抓包可以看到Windows向**多播地址224.0.0.251的UDP 5353端口**发起了mDNS查询：

![alt text](./images/03.webp)

PVE的mDNS服务进程收到多播请求后，会再向这个多播地址响应自己的IP地址：

![alt text](./images/04.webp)

反过来PVE也可以通过Windows的主机名获取对方的IP地址：

![alt text](./images/05.webp)

如果发行版没有带mDNS服务，可以通过`apt install -y avahi-daemon avahi-utils`进行安装，`systemctl enable avahi-daemon && systemctl status avahi-daemon`设置服务自启。
