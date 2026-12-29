---
title: 华为交换机VLAN聚合实例
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2015-11-20/4
published_at: '2015-11-20'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 网络工程
summary: 本文记录一下华为交换机VLAN聚合实例配置 创建VLAN聚合的VLAN 设置VLAN聚合所需要的trunk链路 划分VLAN 配置三层交换机的VLAN聚合 配置聚合VLAN的IP 开启ARP代理 配置客户机IP地址及网关 测试
  0x01 创建VLAN聚合的VLAN <Huawei>sys [Huawei]vlan ba...
license: 版权归原作者所有
content_hash: sha256:b4a6fe04542bc51a67fbf40f731419ff6ff804e9c362ccf60fb94e45ee3a138e
---

> **原文标题**：华为交换机VLAN聚合实例
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2015-11-20/4>
> **发布日期**：2015-11-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2015.11.20·
倾旋

本文记录一下华为交换机VLAN聚合实例配置

- 创建VLAN聚合的VLAN
- 设置VLAN聚合所需要的trunk链路
- 划分VLAN
- 配置三层交换机的VLAN聚合
- 配置聚合VLAN的IP
- 开启ARP代理
- 配置客户机IP地址及网关
- 测试

## 0x01 创建VLAN聚合的VLAN

```
<Huawei>sys

[Huawei]vlan batch 10 20 30
```

注：vlan的个数必须相同

## 0x02 设置VLAN聚合所需要的trunk链路

```
[Huawei]int g0/0/1

[Huawei-GigabitEthernet0/0/1]port link-type trunk

[Huawei-GigabitEthernet0/0/1]port trunk allow-pass vlan 10 20

[Huawei]port-group group-member e0/0/1 e0/0/2

[Huawei-port-group]port link-type trunk

[Huawei-port-group]port trunk allow-pass vlan 10 20
```

注：Trunk链路不需要allow Vlan聚合的vlan

## 0x03 划分VLAN

```
[Huawei-GigabitEthernet0/0/1]int g0/0/2

[Huawei-GigabitEthernet0/0/2]port link-type access

[Huawei-GigabitEthernet0/0/2]port default vlan 10

[Huawei-GigabitEthernet0/0/2]int g0/0/3

[Huawei-GigabitEthernet0/0/3]port link-type access

[Huawei-GigabitEthernet0/0/3]port default vlan 20
```

## 0x04 配置三层交换机的VLAN聚合

```
[Huawei]vlan 30

[Huawei-vlan30]aggregate-vlan

[Huawei-vlan30]access-vlan 10 20

[Huawei-Vlanif30]ip address 192.168.0.100 16

[Huawei-Vlanif30]arp-proxy inner-sub-vlan-proxy enable
```

剩下的5~7步省略

## 0x05 测试

- IP:192.168.0.1
- getway:255.255.255.0
- GW:192.168.0.100
- PING 192.168.0.100

[![enter description here](./images/01.webp)](https://images.payloads.online/d260be86-4f5e-11ec-ac86-00d861bf4abb.png)

Ping 192.168.2.1

[![enter description here](./images/02.webp)](https://images.payloads.online/d29e50e8-4f5e-11ec-a9c0-00d861bf4abb.png)

实验链接：http://pan.baidu.com/s/1mgix2h6 密码：1gz2

[←华为交换机Telnet远程登录](https://payloads.online/archivers/2015-11-20/1/)[华为路由OSPF被动接口配置→](https://payloads.online/archivers/2015-11-20/3/)
