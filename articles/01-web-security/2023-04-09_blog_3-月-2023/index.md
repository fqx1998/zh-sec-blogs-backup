---
title: 3 月, 2023
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/03
published_at: '2023-04-09'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- OSCP
- 渗透
- Linux
- 脚本
- Web
- 工具
summary: 月度归档： 2023 年 3 月 - 正汰的学习笔记
license: 版权归原作者所有
content_hash: sha256:84eb19de91146a10b3655553f0ac7611c02156d29e2950e4e4cb8eaf4af7e95f
---

> **原文标题**：3 月, 2023
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/03>
> **发布日期**：2023-04-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

NATCAT(NC) TCP/UDP连接和数据传输工具 nc [-nv连接-nvlp监听] [-e '/bin/bash'/'cmd.exe'远程shell] [HOST] [-p {PORT}监听] -l：监听模式，用于创建一个服务器端口并等待客户端连接。 -u：使用UDP协议而不是TCP协议。 -z：扫描模式，只扫描开放的端口，不发送任何数据。 -v：详细模式，显示更多的信息。 -w：超时时间，设置连接或读写操作的超时时间（秒）。 -n：不进行DNS解析，直接使用IP地址。 -e：执行命令，将输入和输出重定向到指定的命令。 -p：源端口号，指定本地主机的源端口号。 -s：源IP地址，指定本地主机的源IP地址。 Socat 加密shell，…
