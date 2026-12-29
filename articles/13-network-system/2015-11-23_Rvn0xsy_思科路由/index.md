---
title: 思科路由
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2015-11-23/1
published_at: '2015-11-23'
archived_at: '2026-12-29'
category: 13-network-system
tags:
- 网络工程
summary: '本文介绍一下思科设备的简单配置 0x01 思科RIP Router5: Router>en Router#conf t Router(config)#int FastEthernet 0/1 Router(config-if)#no
  shutdown Router(config-if)#ip add 172.16.1....'
license: 版权归原作者所有
content_hash: sha256:c35c9af3696b2cf3c33f101b047558e54f9713385c6d22f901484dda00aeda2c
---

> **原文标题**：思科路由
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2015-11-23/1>
> **发布日期**：2015-11-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2015.11.23·
倾旋

本文目录

- - [0x01 思科RIP](#0x01-思科rip)
  - [0x02 思科OSPF](#0x02-思科ospf)
  - [0x04 思科静态路由](#0x04-思科静态路由)

本文介绍一下思科设备的简单配置

[![enter description here](./images/01.webp)](https://images.payloads.online/d2ecd43e-4f5e-11ec-b24b-00d861bf4abb.png)

## 0x01 思科RIP

```
Router5:
Router>en
Router#conf t
Router(config)#int FastEthernet 0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.1.1 255.255.255.0
Router(config-if)#no shutdown
Router(config-if)#exit
Router(config)#int se
Router(config)#int serial 1/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.2.1 255.255.255.0
Router(config-if)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 192.168.1.1 255.255.255.0
Router(config-if)#exit
Router(config)#route rip
Router(config-router)#version 2
Router(config-router)#network 192.168.1.0
Router(config-router)#network 172.16.2.0
Router(config-router)#network 172.16.1.0
Router(config-router)#
Router7:
Router>
Router>en
Router#conf t
Router(config)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.1.2 255.255.255.0
Router(config-if)#int s1/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.2.2 255.255.255.0
Router(config-if)#int f0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.3.1 255.255.255.0
Router(config-if)#int s1/1
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.4.1 255.255.255.0
Router(config-if)#exit
Router(config)#route rip
Router(config-router)#version 2
Router(config-router)#network 172.16.1.0
Router(config-router)#network 172.16.2.0
Router(config-router)#network 172.16.3.0
Router(config-router)#network 172.16.4.0
Router(config-router)#
Router9:
Router>en
Router#conf t
Router(config)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.3.2 255.255.255.0
Router(config-if)#int s1/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.4.2 255.255.255.0
Router(config-if)#int f0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 192.168.2.1 255.255.255.0
Router(config-if)#exit
Router(config)#route rip
Router(config-router)#version 2
Router(config-router)#network 172.16.3.0
Router(config-router)#network 172.16.4.0
Router(config-router)#network 192.168.2.0
Router(config-router)#
```

通信测试：

[![enter description here](./images/02.webp)](https://images.payloads.online/d3262bee-4f5e-11ec-90a9-00d861bf4abb.png)

## 0x02 思科OSPF

[![enter description here](./images/03.webp)](https://images.payloads.online/d37529ec-4f5e-11ec-a46a-00d861bf4abb.png)

```
Router10:
Router>en
Router#conf t
Router(config)#int FastEthernet 0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.1.1 255.255.255.0
Router(config-if)#no shutdown
Router(config-if)#exit
Router(config)#int se
Router(config)#int serial 1/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.2.1 255.255.255.0
Router(config-if)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 192.168.1.1 255.255.255.0
Router(config-if)#exit
Router(config)#route ospf 1
Router(config-router)#router-id 1.1.1.1
Router(config-router)#network 192.168.1.0 0.0.0.255 area 0
Router(config-router)#network 172.16.1.0 0.0.0.255 area 0
Router(config-router)#network 172.16.2.0 0.0.0.255 area 0
Router(config-router)#
Router11:
Router>
Router>en
Router#conf t
Router(config)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.1.2 255.255.255.0
Router(config-if)#int s1/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.2.2 255.255.255.0
Router(config-if)#int f0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.3.1 255.255.255.0
Router(config-if)#int s1/1
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.4.1 255.255.255.0
Router(config-if)#exit
Router(config)#router ospf 1
Router(config-router)#route
Router(config-router)#router-id 2.2.2.2
Router(config-router)#network 172.16.1.0 0.0.0.255 area 0
Router(config-router)#network 172.16.2.0 0.0.0.255 area 0
Router(config-router)#network 172.16.3.0 0.0.0.255 area 0
Router(config-router)#networl 172.16.4.0 0.0.0.255 area 0
Router(config-router)#
Router12:
Router>en
Router#conf t
Router(config)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.3.2 255.255.255.0
Router(config-if)#int s1/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.4.2 255.255.255.0
Router(config-if)#int f0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 192.168.2.1 255.255.255.0
Router(config-if)#exit
Router(config)#router ospf 1
Router(config-router)#route
Router(config-router)#router-id 3.3.3.3
Router(config-router)#network 172.16.3.0 0.0.0.255 area 0
Router(config-router)#network 172.16.4.0 0.0.0.255 area 0
Router(config-router)#network 192.168.2.0 0.0.0.255 area 0
Router(config-router)#
```

## 0x04 思科静态路由

[![enter description here](./images/04.webp)](https://images.payloads.online/d3aee268-4f5e-11ec-b754-00d861bf4abb.png)

```
Router13:
Router>en
Router#conf t
Router(config)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 192.168.1.1 255.255.255.0
Router(config-if)#int f0/1
Router(config-if)#ip add 172.16.1.1 255.255.255.0
Router(config-if)#no shutdown
Router(config-if)#exit
Router(config)#ip route 0.0.0.0 0.0.0.0 172.16.1.2
Router(config)#
Router 14：
Router>en
Router#conf t
Enter configuration commands, one per line. End with CNTL/Z.
Router(config)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.1.2 255.255.255.0
Router(config-if)#int f0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.2.1 255.255.255.0
Router(config-if)#exit
Router(config)#ip route 192.168.1.0 255.255.255.0 172.16.1.1
Router(config)#ip route 192.168.2.0 255.255.255.0 172.16.2.2
Router15：
Router>en
Router#conf t
Enter configuration commands, one per line. End with CNTL/Z.
Router(config)#int f0/0
Router(config-if)#no shutdown
Router(config-if)#ip add 172.16.2.2 255.255.255.0
Router(config-if)#int f0/1
Router(config-if)#no shutdown
Router(config-if)#ip add 192.168.2.1 255.255.255.0
Router(config-if)#exit
Router(config)#ip route 0.0.0.0 0.0.0.0 172.16.2.1
```

[←渗透测试中的Bypass技巧（一）](https://payloads.online/archivers/2017-03-05/1/)[华为MSTP协议→](https://payloads.online/archivers/2015-11-20/6/)
