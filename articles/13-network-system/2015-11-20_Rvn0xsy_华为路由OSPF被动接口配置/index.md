---
title: 华为路由OSPF被动接口配置
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2015-11-20/3
published_at: '2015-11-20'
archived_at: '2026-12-29'
category: 13-network-system
tags:
- 网络工程
summary: 本文记录一下华为路由OSPF被动接口配置 拓扑图： AR1配置命令： <Huawei>sys Enter system view, return user view with Ctrl+Z. [Huawei]sysname AR1
  [AR1]int G0/0/0 [AR1-GigabitEthernet0/0/0]ip...
license: 版权归原作者所有
content_hash: sha256:e3e7b231fb419e98b0acc32a025d640a91ce84a34023971780259c8f09221c93
---

> **原文标题**：华为路由OSPF被动接口配置
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2015-11-20/3>
> **发布日期**：2015-11-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2015.11.20·
倾旋

本文记录一下华为路由OSPF被动接口配置

拓扑图：

[![enter description here](./images/01.webp)](https://images.payloads.online/d20c0e40-4f5e-11ec-97c7-00d861bf4abb.png)

AR1配置命令：

```
<Huawei>sys

Enter system view, return user view with Ctrl+Z.

[Huawei]sysname AR1

[AR1]int G0/0/0

[AR1-GigabitEthernet0/0/0]ip add 192.168.4.1 24

[AR1-GigabitEthernet0/0/0]int G0/0/1

[AR1-GigabitEthernet0/0/1]ip add 192.168.6.1 24

[AR1-GigabitEthernet0/0/1]int G0/0/2

[AR1-GigabitEthernet0/0/2]ip add 192.168.5.1 24

[AR1-GigabitEthernet0/0/2]q

[AR1]ospf

[AR1-ospf-1]area 0

[AR1-ospf-1-area-0.0.0.0]network 192.168.4.0 0.0.0.255

[AR1-ospf-1-area-0.0.0.0]network 192.168.5.0 0.0.0.255

[AR1-ospf-1-area-0.0.0.0]network 192.168.6.0 0.0.0.255

[AR1-ospf-1-area-0.0.0.0]q

[AR1-ospf-1]silent-interface G0/0/0
```

AR2配置命令：

```
<Huawei>sys

Enter system view, return user view with Ctrl+Z.

[Huawei]sysname AR2

[AR2]int G0/0/0

[AR2-GigabitEthernet0/0/0]ip add 192.168.6.2 24

[AR2-GigabitEthernet0/0/0]int G0/0/1

[AR2-GigabitEthernet0/0/1]ip add 192.168.3.1 24

[AR2-GigabitEthernet0/0/1]int G0/0/2

[AR2-GigabitEthernet0/0/2]ip add 192.168.2.1 24

[AR2-GigabitEthernet0/0/2]q

[AR2]ospf

[AR2-ospf-1]area 0

[AR2-ospf-1-area-0.0.0.0]network 192.168.3.0 0.0.0.255

[AR2-ospf-1-area-0.0.0.0]network 192.168.6.0 0.0.0.255

[AR2-ospf-1-area-0.0.0.0]network 192.168.2.0 0.0.0.255

[AR2-ospf-1-area-0.0.0.0]q

[AR2-ospf-1]silent-interface G0/0/1
```

AR3配置命令：

```
<Huawei>sys

Enter system view, return user view with Ctrl+Z.

[Huawei]sysname AR2

[AR2]int G0/0/0

[AR2-GigabitEthernet0/0/0]ip add 192.168.6.2 24

[AR2-GigabitEthernet0/0/0]int G0/0/1

[AR2-GigabitEthernet0/0/1]ip add 192.168.3.1 24

[AR2-GigabitEthernet0/0/1]int G0/0/2

[AR2-GigabitEthernet0/0/2]ip add 192.168.2.1 24

[AR2-GigabitEthernet0/0/2]q

[AR2]ospf

[AR2-ospf-1]area 0

[AR2-ospf-1-area-0.0.0.0]network 192.168.3.0 0.0.0.255

[AR2-ospf-1-area-0.0.0.0]network 192.168.6.0 0.0.0.255

[AR2-ospf-1-area-0.0.0.0]network 192.168.2.0 0.0.0.255

[AR3-ospf-1-area-0.0.0.0]q

[AR3-ospf-1]silent-interface G0/0/1
```

实验链接：http://pan.baidu.com/s/1bnFjTGb 密码：49bw

[←华为交换机VLAN聚合实例](https://payloads.online/archivers/2015-11-20/4/)
