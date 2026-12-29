---
title: 华为RIP协议
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2015-11-20/2
published_at: '2018-03-16'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 网络工程
summary: 本文记录一下华为RIP协议的简单配置
license: 版权归原作者所有
content_hash: sha256:00fa6af2e4fb23e1e61682c4f740f096a56640f1556d6e70f89c27874b38a73a
---

> **原文标题**：华为RIP协议
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2015-11-20/2>
> **发布日期**：2018-03-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2018.03.16·
倾旋

本文记录一下华为RIP协议的简单配置

**CLINET1：**

IP：192.168.1.10

掩码：255.255.255.0

网关：192.168.1.1

**CLINET2：**

IP：192.168.2.10

掩码：255.255.255.0

网关：192.168.2.1

用到的网段有：

- 192.168.1.0/24
- 192.168.2.0/24
- 192.168.5.0/24
- 192.168.6.0/24

[![enter description here](./images/01.webp)](https://images.payloads.online/1f46cca4-4f5f-11ec-8296-00d861bf4abb.png)

**配置接口IP:**

> [AR1]配置命令如下——————————————————————- »

```
<Huawei>sys

Enter system view, return user view with Ctrl+Z.

[Huawei]sysname AR1

[AR1]int

Nov? 6 2015 11:33:00-05:13 AR1 %%01IFPDT/4/IF_STATE(l)[0]:Interface GigabitEthern

et0/0/1 has turned into UP state.

[AR1]int G0/0/0

[AR1-GigabitEthernet0/0/0]ip add 192.168.1.1 24

[AR1-GigabitEthernet0/0/0]

Nov? 6 2015 11:33:27-05:13 AR1 %%01IFNET/4/LINK_STATE(l)[1]:The line protocol IP

on the interface GigabitEthernet0/0/0 has entered the UP state.

[AR1-GigabitEthernet0/0/0]int g0/0/1

[AR1-GigabitEthernet0/0/1]ip add 192.168.5.1 24

[AR1-GigabitEthernet0/0/1]

Nov? 6 2015 11:34:19-05:13 AR1 %%01IFNET/4/LINK_STATE(l)[2]:The line protocol IP

on the interface GigabitEthernet0/0/1 has entered the UP state.

[AR1-GigabitEthernet0/0/1]

[AR1-GigabitEthernet0/0/1]q

[AR1]rip

[AR1-rip-1]version 1

[AR1-rip-1]network 192.168.5.0

[AR1-rip-1]network 192.168.1.0
```

> [AR2]配置命令如下——————————————————————- »

```
<Huawei>sys

Enter system view, return user view with Ctrl+Z.

[Huawei]sysname AR2

[AR2]int g0/0/0

[AR2-GigabitEthernet0/0/0]ip add 192.168.5.2 24

[AR2-GigabitEthernet0/0/0]

Nov? 6 2015 11:34:41-05:13 AR2 %%01IFNET/4/LINK_STATE(l)[0]:The line protocol IP

on the interface GigabitEthernet0/0/0 has entered the UP state.

[AR2-GigabitEthernet0/0/0]int g0/0/1

[AR2-GigabitEthernet0/0/1]ip add 192.168.6.1 24

[AR2-GigabitEthernet0/0/1]

Nov? 6 2015 11:34:54-05:13 AR2 %%01IFNET/4/LINK_STATE(l)[1]:The line protocol IP

on the interface GigabitEthernet0/0/1 has entered the UP state.

[AR2-GigabitEthernet0/0/1]

[AR2-GigabitEthernet0/0/1]q

[AR2-rip-1]version 1

[AR2-rip-1]network 192.168.5.0

[AR2-rip-1]network 192.168.6.0
```

> [AR3]配置命令如下——————————————————————- »

```
<Huawei>sys

Enter system view, return user view with Ctrl+Z.

[Huawei]sysname AR3

[AR3]int G0/0/0

[AR3-GigabitEthernet0/0/0]ip add 192.168.6.2 24

[AR3-GigabitEthernet0/0/0]

Nov? 6 2015 11:35:20-05:13 AR3 %%01IFNET/4/LINK_STATE(l)[0]:The line protocol IP

on the interface GigabitEthernet0/0/0 has entered the UP state.

[AR3-GigabitEthernet0/0/0]int G0/0/1

[AR3-GigabitEthernet0/0/1]ip add 192.168.2.1 24

[AR3]rip

[AR3-rip-1]version 1

[AR3-rip-1]network 192.168.6.0

[AR3-rip-1]

[AR3-rip-1]network 192.168.2.0
```

**配置结果：**

[![enter description here](./images/02.webp)](https://images.payloads.online/1f7e0ea8-4f5f-11ec-962f-00d861bf4abb.png)

实验链接：http://pan.baidu.com/s/1dDhVMxj 密码：xfnv

[←渗透测试中使用Ubuntu的一些小技巧](https://payloads.online/archivers/2018-03-18/1/)[使用C语言发送伪造源IP的UDP请求及DRDOS拒绝服务攻击原理剖析→](https://payloads.online/archivers/2018-03-04/1/)
