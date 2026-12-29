---
title: 华为MSTP协议
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2015-11-20/6
published_at: '2015-11-20'
archived_at: '2026-12-29'
category: 13-network-system
tags:
- 网络工程
summary: 本文记录一下华为MSTP协议配置 1.创建四个VLAN在四个交换机上,分别是 10 20 30 40。 2.分别设置trunk链路 3.进入STP配置视图 4.设置域名和修订级别 5.创建两个实例 6.激活实例 7.设置实例的优先级别，指定实例的根桥
  0x01 创建四个VLAN <Huawei>sys [Huawei]...
license: 版权归原作者所有
content_hash: sha256:227a311031229cb2754d8e5fbddce9dec1f5e3ad5e559e8b0cc092bff2281492
---

> **原文标题**：华为MSTP协议
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2015-11-20/6>
> **发布日期**：2015-11-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2015.11.20·
倾旋

本文记录一下华为MSTP协议配置

- 1.创建四个VLAN在四个交换机上,分别是 10 20 30 40。
- 2.分别设置trunk链路
- 3.进入STP配置视图
- 4.设置域名和修订级别
- 5.创建两个实例
- 6.激活实例
- 7.设置实例的优先级别，指定实例的根桥

## 0x01 创建四个VLAN

```
<Huawei>sys

[Huawei]vlan batch 10 20 30 40
```

## 0x02 分别设置trunk链路

```
[Huawei]port-group group-member e 0/0/1 to e 0/0/2

[Huawei-port-group]port link-type trunk

[Huawei-port-group]port trunk allow-pass vlan all
```

说明：在每个交换机都要创建四个VLAN、并且都设置trunk链路

## 0x03 进入STP配置视图

```
[Huawei]stp region-configuration
```

## 0x04 创建域名以及修订级别

```
[Huawei-mst-region]region-name xinhua

[Huawei-mst-region]revision-level 1
```

## 0x05 创建两个实例分别加入vlan

```
[Huawei-mst-region]instance 1 vlan 10 20

[Huawei-mst-region]instance 2 vlan 30 40
```

## 0x06 激活实例

```
[Huawei-mst-region]active region-configuration
```

## 0x07 设置实例的优先级别、指定实例根桥

首先查看一下LSW3：

[![enter description here](https://images.payloads.online/d0ac8340-4f5e-11ec-9dfc-00d861bf4abb.png)](https://images.payloads.online/d0ac8340-4f5e-11ec-9dfc-00d861bf4abb.png)

[![enter description here](./images/01.png)](https://images.payloads.online/d0ed7756-4f5e-11ec-976e-00d861bf4abb.png)

可以看到LSW3是总根桥

在LSW4查看STP：

[![enter description here](./images/02.webp)](https://images.payloads.online/d12b80be-4f5e-11ec-a128-00d861bf4abb.png)

然后设置实例2的优先级别为0

`[Huawei]stp instance 2 priority 0`

[![enter description here](./images/03.png)](https://images.payloads.online/d169a1fa-4f5e-11ec-a89a-00d861bf4abb.png)

实验文件链接：http://pan.baidu.com/s/1pJpcY1P 密码：1vp9

[←思科路由](https://payloads.online/archivers/2015-11-23/1/)[华为交换机MUX-VLAN→](https://payloads.online/archivers/2015-11-20/5/)
