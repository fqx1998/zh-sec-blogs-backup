---
title: SSH代理轉socks5
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2016/12/25/ssh_proxy_to_socks5.html
published_at: '2016-12-25'
archived_at: '2027-01-02'
category: 02-redteam-intranet
tags:
- Virink
- 技术博客
- CTF
- Writeup
- 代码审计
- AUDIT
- mac
- socks
- ssh
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:82c8518cbc81b09c63c3c835ee635e98ec532432bb29b260c32bb678e9d054ef
---

> **原文标题**：SSH代理轉socks5
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2016/12/25/ssh_proxy_to_socks5.html>
> **发布日期**：2016-12-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Set up the SSH tunnel

```
ssh -D 1080 -f -C -q -N user@host
ssh -qTfnN -D 7070 -p 22 user@host
```

## Set up System Preferences

This is for Safari and other WebKit-based browsers.

Note: this will also affect Mail and other CFNetwork-based applications.

1. Select Apple > System Preferences
2. Click Network
3. Select the network interface you wish to use
4. Click Advanced
5. Click Proxies
6. Select Configure Proxies > Manually (onlynecessary on Leopard and earlier)
7. Check the box beside SOCKS Proxy
8. fill in ‘localhost’ and ‘1080’
9. Click OK or Click Apply

## Set up Firefox

1. Select Firefox > Preferences
2. Click Advanced
3. Click Network
4. Click Settings
5. Click ‘Manual proxy configuration’
6. Besides SOCKS Host, fill in ‘localhost’ and ‘8080’
7. Do not fill in any other fields, including ‘HTTP Proxy’
8. Click SOCKS v5
9. Click OK
