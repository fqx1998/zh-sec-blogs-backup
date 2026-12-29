---
title: 11 月, 2023
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/11
published_at: '2024-03-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- VPN
- 工具
- 渗透
- 脚本
summary: 月度归档： 2023 年 11 月 - 正汰的学习笔记
license: 版权归原作者所有
content_hash: sha256:bca23c02b1da011a297a6f15d577434d6e74344ac3ee391089f654c426c40268
---

> **原文标题**：11 月, 2023
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/11>
> **发布日期**：2024-03-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

首先我们要搞清楚一个问题，Wireguard和OpenVPN的区别在哪里 Wireguard基于UDP协议，继承于内核中，由于加密协议简单（但安全），开销较小，性能较高 OpenVPN基于TCP或UDP协议，由SSL/TLS实现身份加密，没有Wireguard效率高，但是支持多种管理方式 在实际使用上，TCP和UDP也有较大区别 TCP：可以提供更可靠的连接，因为它具有确认和重传机制，能够处理丢包和错误。适用于对数据完整性和可靠性要求较高的场景。 UDP：UDP可以提供更快的速度和较低的延迟，适用于实时应用程序和视频流等对延迟敏感的情况。UDP模式还可以避免TCP拥塞控制的限制，适用于高带宽环境 UDP在实际使用上可能会被QOS限速，但是在长…
