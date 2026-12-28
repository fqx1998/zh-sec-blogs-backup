---
title: 如何给Wireshark添加LTE和NR支持
author: Lunatic
blog_name: Lunatic BLOG
blog_url: https://goodlunatic.github.io/
source_url: https://goodlunatic.github.io/posts/4c7a04a
published_at: '2025-07-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Research
- Skills
summary: 最近在研究LTE和NR的空口流量分析，发现Wireshark默认是不支持解析这两种协议的 因此需要我们手动进行一些操作来支持WIreshark对LTE和NR空口流量的解析
license: 版权归原作者所有
content_hash: sha256:1d38b5f8b68fedaa7e7b25cf0be3286d3ef3431727559a3f99be200dc796ec3a
---

> **原文标题**：如何给Wireshark添加LTE和NR支持
> **作者 / 博客**：Lunatic（[Lunatic BLOG](https://goodlunatic.github.io/)）
> **原文链接**：<https://goodlunatic.github.io/posts/4c7a04a>
> **发布日期**：2025-07-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**最近在研究LTE和NR的空口流量分析，发现Wireshark默认是不支持解析这两种协议的**

**因此需要我们手动进行一些操作来支持WIreshark对LTE和NR空口流量的解析**

首先需要依次点击 首选项(Preference) -> 协议(Protocols) -> DLT User

然后在 User DLTs Table 中添加如下内容

![/posts/4c7a04a/imgs/image-20250705004417359.png](./images/01.webp)

完成以上操作后依次点击 分析 -> 启用的协议

启用 MAC-LTE 和 MAC-NR 条目下的所有协议

![/posts/4c7a04a/imgs/image-20250705004550677.png](./images/02.webp)

![/posts/4c7a04a/imgs/image-20250705004603293.png](./images/03.webp)

完成以上操作后，我们就能用Wireshark解析pcap格式的空口流量包了

![/posts/4c7a04a/imgs/image-20250705010948183.png](./images/04.webp)

参考连接：

<https://docs.srsran.com/projects/4g/en/latest/general/source/4_troubleshooting.html#examining-pcaps-with-wireshark>
