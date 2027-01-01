---
title: Thinkphp3.2.3&xyhcms 反序列化漏洞分析
author: syunaht
blog_name: 远离尘世的幻想乡
blog_url: https://syunaht.com/
source_url: https://syunaht.com/p/2149696715.html
published_at: '2023-01-06'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- Thinkphp3.2.3&xyhcms 反序列化漏洞分析
- 远离尘世的幻想乡
summary: 分析先搜索unserialize( 直接找/App/Common/Common/function.php 找一下usages，找到个loginChk，看起来像是登录验证。 正好抓包也发现类似的登录验证请求。 找到位置后，接下来就是
license: 版权归原作者所有
content_hash: sha256:9b4dd925a9b752e437f302527f5e9669045c53594186f3d65016ed72e34c736b
---

> **原文标题**：Thinkphp3.2.3&xyhcms 反序列化漏洞分析
> **作者 / 博客**：syunaht（[远离尘世的幻想乡](https://syunaht.com/)）
> **原文链接**：<https://syunaht.com/p/2149696715.html>
> **发布日期**：2023-01-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本篇

[![Thinkphp3.2.3&xyhcms 反序列化漏洞分析](./images/01.webp)

Thinkphp3.2.3&xyhcms 反序列化漏洞分析](/p/2149696715.html)

2023-01-06

[Web](/categories/Web/)

[代码审计](/tags/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)
[PHP](/tags/PHP/)
[Thinkphp](/tags/Thinkphp/)

下一篇

[![Nmap抓包分析与绕过Windows防火墙扫内网存活主机](./images/02.webp)

Nmap抓包分析与绕过Windows防火墙扫内网存活主机](/p/1247290297.html)

2022-10-11

[渗透](/categories/%E6%B8%97%E9%80%8F/)

[Nmap](/tags/Nmap/)
[端口扫描](/tags/%E7%AB%AF%E5%8F%A3%E6%89%AB%E6%8F%8F/)
