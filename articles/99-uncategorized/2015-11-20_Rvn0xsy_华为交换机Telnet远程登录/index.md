---
title: 华为交换机Telnet远程登录
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2015-11-20/1
published_at: '2015-11-20'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 网络工程
summary: 本文记录一下华为交换机Telnet远程登录的简单配置 交换机： <Huawei>sys [Huawei]user-interface vty 0 4 [Huawei-ui-vty0-4]authentication-mode
  aaa [Huawei-ui-vty0-4]q [Huawei-aaa]local-user...
license: 版权归原作者所有
content_hash: sha256:7a51cf711e00643a932f413781ddaf334af4295a7e73670e146cdd0221b99dfa
---

> **原文标题**：华为交换机Telnet远程登录
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2015-11-20/1>
> **发布日期**：2015-11-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2015.11.20·
倾旋

本文记录一下华为交换机Telnet远程登录的简单配置

[![enter description here](./images/01.webp)](https://images.payloads.online/d05697e6-4f5e-11ec-a083-00d861bf4abb.png)

交换机：

```
<Huawei>sys

[Huawei]user-interface vty 0 4

[Huawei-ui-vty0-4]authentication-mode aaa

[Huawei-ui-vty0-4]q

[Huawei-aaa]local-user admin password simple?123456

[Huawei-aaa]local-user admin privilege? level 3

[Huawei-aaa]local-user admin service-type telnet

[Huawei-aaa]q

[Huawei]int vlan 1

[Huawei-Vlanif1]ip address 192.168.1.1 24
```

路由器：

```
<Huawei>sys

[Huawei]int G 0/0/0

[Huawei-GigabitEthernet0/0/0]ip add

[Huawei-GigabitEthernet0/0/0]ip address 192.168.1.2 24

<Huawei>telnet 192.168.1.1

Press CTRL_] to quit telnet mode

Trying 192.168.1.1 …

Connected to 192.168.1.1 …
```

[←华为交换机MUX-VLAN](https://payloads.online/archivers/2015-11-20/5/)[华为交换机VLAN聚合实例→](https://payloads.online/archivers/2015-11-20/4/)
