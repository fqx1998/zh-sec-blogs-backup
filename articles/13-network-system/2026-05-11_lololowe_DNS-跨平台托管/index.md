---
title: DNS 跨平台托管
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/posts/125a
published_at: '2026-05-11'
archived_at: '2027-01-01'
category: 13-network-system
tags:
- 计算机网络
- DNS
- lololowe
- 渗透测试
- 网络安全
summary: 这篇文章介绍了DNS跨平台托管的两种实现方式。第一种是通过子域委派，将特定子域名解析权委派给腾讯云，需要在主域名控制台添加TXT记录验证所有权，再添加NS记录完成委派。委派后该子域名的所有查询都将由腾讯云处理。第二种是区域传送方式，将Cloudflare设为主服务器，腾讯云设为从服务器，实现解析记录
license: 版权归原作者所有
content_hash: sha256:4ecc82329c04bb99b6bedc0b36e2e86b54f3ecdba516d0dce2561e31be145774
---

> **原文标题**：DNS 跨平台托管
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/posts/125a>
> **发布日期**：2026-05-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[计算机网络](/categories/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%BD%91%E7%BB%9C/)[环境配置](/categories/%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE/)[DNS](/tags/DNS/)lololowe2026-05-112026-05-11

# 1. 前言

本站域名目前托管在Cloudflare(简称CF)，因为CF的控制台直连速度太慢了，又不想直接修改NS记录将域名迁移到国内平台，便萌生了多服务商托管的想法，本文简单记录了两种跨平台托管域名到腾讯云的方法供参考。

# 2. 子域委派

腾讯云官方教程：[https://cloud.tencent.com/document/product/302/105665](/go.html?url=aHR0cHM6Ly9jbG91ZC50ZW5jZW50LmNvbS9kb2N1bWVudC9wcm9kdWN0LzMwMi8xMDU2NjU)

腾讯云的[DNS解析控制台](/go.html?url=aHR0cHM6Ly9jb25zb2xlLmNsb3VkLnRlbmNlbnQuY29tL2Nucw)中添加子域名(如 dnspod1.lololowe.com)，

![alt text](https://blog.lololowe.com/posts/125a/2026-05-11_10.png)

然后到主域名(如 lololowe.com)的主要DNS提供商(CF)的控制台中添加用于校域名所有者的TXT记录：

![alt text](https://blog.lololowe.com/posts/125a/2026-05-11_10_1.png)

TXT校验通过后，继续添加子域名的 NS 记录：

![alt text](https://blog.lololowe.com/posts/125a/2026-05-11_10_2.png)

验证通过后开启解析：

![alt text](https://blog.lololowe.com/posts/125a/2026-05-11_10_3.png)

微信扫描小程序二维码后便可启用解析。

注意：由于子域名(dnspod1.lololowe.com) 已经委派给腾讯云，因此所有子域名的的查询(*.dnspod1.lololowe.com)都只会去腾讯云的权威域名服务器查询，使用 `dig NS dnspod1.lololowe.com +trace` 命令可以看到查询过程中权威域名服务器从CF变成了dnspod

![alt text](https://blog.lololowe.com/posts/125a/2026-05-11_10_4.png)

如果在 CF 上添加 dnspod1.lololowe.com 的记录，将永远不会 CF 解析到。

# 3. 区域传送

如果把主域名(如lololowe.com)也托管到腾讯云，需要确保两者的解析记录一致，否则大陆用户使用腾讯云进行解析时，会由于记录找不到而返回 NXDOMAIN 。 此时可以用区域传送（Zone Transfer）实现自动同步记录，并将CF设为Primary，腾讯云设为Secondary。

CF官方教程：[https://developers.cloudflare.com/dns/zone-setups/zone-transfers/cloudflare-as-primary/setup/](/go.html?url=aHR0cHM6Ly9kZXZlbG9wZXJzLmNsb3VkZmxhcmUuY29tL2Rucy96b25lLXNldHVwcy96b25lLXRyYW5zZmVycy9jbG91ZGZsYXJlLWFzLXByaW1hcnkvc2V0dXAv)
腾讯云官方教程：[https://cloud.tencent.com/document/product/302/102587](/go.html?url=aHR0cHM6Ly9jbG91ZC50ZW5jZW50LmNvbS9kb2N1bWVudC9wcm9kdWN0LzMwMi8xMDI1ODc)

但是这需要CF的企业版订阅，并且备服务器（Secondary）上创建的记录不会同步回主服务器，因为区域传送是单向的。

不嫌麻烦的话手动同步也是可以的，但是记得开启CF的多提供商 DNS:

![alt text](https://blog.lololowe.com/posts/125a/2026-05-11_11.png)
