---
title: Windows驱动开发入门-NDIS小端口驱动
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/10/08/Windows%E9%A9%B1%E5%8A%A8%E5%BC%80%E5%8F%91%E5%85%A5%E9%97%A8-NDIS%E5%B0%8F%E7%AB%AF%E5%8F%A3%E9%A9%B1%E5%8A%A8
published_at: '2024-10-08'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Win驱动开发
summary: Windows驱动开发入门-NDIS小端口驱动碎碎念小端口驱动就是真正的网卡驱动，相对协议驱动而言，更贴近物理层。小端口驱动主要用于虚拟网卡，例如将通信接口由网络接口变为USB接口等。NDIS小端口驱动之一为ndisedge，使用WDF方式编码，是个虚拟网卡驱动，下层不通过任何物理设备，通过上节ndisprot协议驱动...
license: 版权归原作者所有
content_hash: sha256:895e9bfd0015f82c44a2ec93cf12dee0982695bba2618f70e431e9cf9f72dd83
---

> **原文标题**：Windows驱动开发入门-NDIS小端口驱动
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/10/08/Windows%E9%A9%B1%E5%8A%A8%E5%BC%80%E5%8F%91%E5%85%A5%E9%97%A8-NDIS%E5%B0%8F%E7%AB%AF%E5%8F%A3%E9%A9%B1%E5%8A%A8>
> **发布日期**：2024-10-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 碎碎念

小端口驱动就是真正的网卡驱动，相对协议驱动而言，更贴近物理层。小端口驱动主要用于虚拟网卡，例如将通信接口由网络接口变为USB接口等。NDIS小端口驱动之一为ndisedge，使用WDF方式编码，是个虚拟网卡驱动，下层不通过任何物理设备，通过上节ndisprot协议驱动进行收包和发包。

| NDIS体系 | 与上一层关系 |
| --- | --- |
| TCP/IP NDIS协议驱动 |  |
| ndisedge NDIS小端口驱动 | 通过NDIS接口 |
| ndisprot NDIS协议驱动 | 通过IRP的发送和完成 |
| 物理网卡驱动 NDIS小端口驱动 | 通过NDIS接口 |
| 网卡 硬件 | 通过IO和中断资源 |

本节我只找到Windows Vista之前的解决方案，最新解决方案为[https://learn.microsoft.com/zh-cn/windows-hardware/drivers/network/roadmap-for-developing-ndis-miniport-drivers但需要时间研究，先搁着。](https://learn.microsoft.com/zh-cn/windows-hardware/drivers/network/roadmap-for-developing-ndis-miniport-drivers%E4%BD%86%E9%9C%80%E8%A6%81%E6%97%B6%E9%97%B4%E7%A0%94%E7%A9%B6%EF%BC%8C%E5%85%88%E6%90%81%E7%9D%80%E3%80%82)
