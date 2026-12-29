---
title: devtunnel 微软的隧道工具 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/devtunnel-the-tunneling-tool-of-microsoft
published_at: '2023-09-01'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- devtunnel
- 隧道
- 工具
summary: 当我本地有个python起的web服务时，可以通过devtunnel转发出去。
license: 版权归原作者所有
content_hash: sha256:aa9e502533a5c6a4af0937ab307f1e19f21611a6a111e9742151dca791b44c84
---

> **原文标题**：devtunnel 微软的隧道工具 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/devtunnel-the-tunneling-tool-of-microsoft>
> **发布日期**：2023-09-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# devtunnel 微软的隧道工具

当我本地有个python起的web服务时，可以通过devtunnel转发出去。

Y4er2023年9月1日1 分钟阅读

[#devtunnel](/tags/devtunnel/)[#隧道](/tags/%E9%9A%A7%E9%81%93/)[#工具](/tags/%E5%B7%A5%E5%85%B7/)

文章目录

[基本使用](#基本使用)[优缺点](#优缺点)

## 基本使用

<https://learn.microsoft.com/zh-cn/azure/developer/dev-tunnels/get-started?tabs=windows>

下载 <https://aka.ms/TunnelsCliDownload/win-x64>

当我本地有个python起的web服务时，可以通过devtunnel转发出去

不过这玩意需要登录才能用

可以用GitHub和微软账户登录

![image.png](./images/01.webp)

打开[https://github.com/login/device输入设备码就绑定账号了](https://github.com/login/device%E8%BE%93%E5%85%A5%E8%AE%BE%E5%A4%87%E7%A0%81%E5%B0%B1%E7%BB%91%E5%AE%9A%E8%B4%A6%E5%8F%B7%E4%BA%86)

![image.png](./images/02.webp)

此时本地起一个web服务

```bash
python -m http.server --cgi 8000
```

然后转发

```bash
PS C:\Users\dd\Downloads> .\devtunnel host -p 8000
Hosting port: 8000
Connect via browser: https://3jbft79s.asse.devtunnels.ms:8000, https://3jbft79s-8000.asse.devtunnels.ms
Inspect network activity: https://3jbft79s-8000-inspect.asse.devtunnels.ms

Ready to accept connections for tunnel: 3jbft79s
```

这个时候打开 <https://3jbft79s.asse.devtunnels.ms:8000> 就能访问到localhost:8000的python web了

![image.png](./images/03.webp)

## 优缺点

优点

1. 微软签名
2. 微软可信域名
3. websocket协议

![image.png](./images/04.webp)

多地域分流

缺点：需要登录，不过GitHub随便注册，倒是无所谓。

流量限制

![image.png](./images/05.webp)

文档给出了这么多

![image.png](./images/06.webp)

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**LG Simple Editor 的几个RCE漏洞**](/posts/lg-simple-editor-rce/)

[下一篇 →**CVE-2023-39476 Inductive Automation Ignition JavaSerializationCodec Deserialization RCE**](/posts/cve-2023-394760-inductive-automation-ignition-javaserializationcodec-deserialization-rce/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年9月30日2 分钟阅读

## [梦游一次从jmx到rce](/posts/from-jmx-to-rce/)

service:jmx:rmi:///jndi/rmi://1.1.1.157:9003/jmxrmi jconsole连上去之后发现一些敏感的账号密码。

[#jmx](/tags/jmx/)[#RCE](/tags/RCE/)[#pentest](/tags/pentest/)

[→](/posts/from-jmx-to-rce/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年8月24日1 分钟阅读

## [Tomcat Upgrade Memshell](/posts/tomcat-upgrade-memshell/)

需要加一个Upgrade等于hello的头，并且Connection要为Upgrade。

[#Tomcat](/tags/Tomcat/)[#Java](/tags/Java/)[#shell](/tags/shell/)

[→](/posts/tomcat-upgrade-memshell/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年6月2日4 分钟阅读

## [Follina Microsoft Office RCE with MS-MSDT Protocol](/posts/follina-microsoft-office-rce-with-ms-msdt-protocol/)

前言 看推特发了一个好玩的office rce。最早应该是起源于naosec的推特。

[#office](/tags/office/)[#msdt](/tags/msdt/)[#RCE](/tags/RCE/)[#Follina](/tags/Follina/)

[→](/posts/follina-microsoft-office-rce-with-ms-msdt-protocol/)
