---
title: Python pip 临时使用代理服务器
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/use-pip-with-proxy
published_at: '2024-09-03'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 如果想要pip用代理服务器的话,加上--proxy即可(使用socks代理的话,可能会需要 pysocks这个包)例如:pipinstallrequests--proxy="http://<代理服务器主机名>:<端口>"或pipinstallrequests--proxy="socks://<代理服务器主机名>:<端口...
license: 版权归原作者所有
content_hash: sha256:9537385a8311a0c1724c986706c64ed842a1084c2cfbb5d9452db0567049b011
---

> **原文标题**：Python pip 临时使用代理服务器
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/use-pip-with-proxy>
> **发布日期**：2024-09-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

如果想要 pip 用代理服务器的话, 加上 --proxy 即可 (使用socks代理的话, 可能会需要  `pysocks` 这个包)

例如: `pip install requests --proxy="http://<代理服务器主机名>:<端口>"` 或 `pip install requests --proxy="socks://<代理服务器主机名>:<端口>"`
