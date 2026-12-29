---
title: 9 月, 2024
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2024/09
published_at: '2024-09-24'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Linux
- Windows
- 工具
- 渗透
- 脚本
- 日记
- 面试
- Golang
- MISC
- Web
summary: 月度归档： 2024 年 9 月 - 正汰的学习笔记
license: 版权归原作者所有
content_hash: sha256:c118306b1b1475d4bf95f9069d4937605f2c96680424af71fb6c4dfd8ba86758
---

> **原文标题**：9 月, 2024
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2024/09>
> **发布日期**：2024-09-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

tailscale是一款基于Wireguard的开源组网软件，可以通过服务器实现中继或打洞 打洞成功后可以直接走P2P，避免浪费服务器带宽 但是在某些情况下，使用官方服务器打洞成功率较低，而且在恶劣网络情况下，官方服务器的中继效果较差，所以我自己部署了多个derp，以实现高可用的打洞和中继服务。 官方对DerpServer的介绍 如何自定义自己的Derp 但是在这里我使用docker方便快速部署，因为机器有点多，懒得一个去装XD Derp部署 version: '3.7' services: derper: image: fredliang/derper ports: - "60080:80" - "60443:443" - "3478:34…
