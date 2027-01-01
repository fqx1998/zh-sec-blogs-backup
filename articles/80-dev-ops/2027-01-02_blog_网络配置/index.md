---
title: 网络配置
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/list/sort/NetworkConfiguration/1
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 许多仅提供 IPv6 网络的服务器（如 Hetzner ）在使用 GitHub 时会遇到问题，因为 GitHub 的核心服务目前仍未公开 IPv6 AAAA 记录。这会导致 IPv6-ONLY 环境无法直接 git clone、访问
  API 或下载 release 资源。本文介绍了一种非常简单的解决方案：通过在客户端...
license: 版权归原作者所有
content_hash: sha256:3fa6681572fb9544605d38ed3fbdb072ce583221d750a606bcdff88d8a0bef72
---

> **原文标题**：网络配置
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/list/sort/NetworkConfiguration/1>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

许多仅提供 IPv6 网络的服务器（如 Hetzner ）在使用 GitHub 时会遇到问题，因为 GitHub 的核心服务目前仍未公开 IPv6 AAAA 记录。这会导致 IPv6-ONLY 环境无法直接 git clone、访问 API 或下载 release 资源。本文介绍了一种非常简单的解决方案：通过在客户端 hosts 中添加记录，将 GitHub 的几个关键域名指向一台双栈服务器，并在服务器端使用 Nginx stream 模块进行 TCP 转发...

在一些对网络性能要求比较高的场景里，单网卡可能就有点力不从心了。这时候，双网卡链路聚合（也叫网卡绑定）就派上用场啦～简单来说，它就是把两张或多张网卡“打包”成一个虚拟接口，一起工作，让网络表现更上一层楼。
它带来的好处有两个非常实用的点：
带宽叠加，速度更快：多块网卡同时跑流量，相当于开了多车道高速公路，传输大文件、跑高带宽业务都能更顺畅。
自动容错，更稳更可靠：如果一条链路出问题，系统会自动切到其他正常的线路，整个网络连接不会突然“扑街”，大大提升了稳定性。
简单总结一下，双网卡链路聚合是一种聪明又实用的方式，既能提升速度，也能保障稳定，特别适合服务器、NAS，或者有多重网络需求的小伙伴。

胶拟如何安装并设置Cloudflare Warp-Cli
