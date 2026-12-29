---
title: 滥用 Cloudflare ZeroTrust WARP 科学上网 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/cloudflare-zerotrust-proxy
published_at: '2022-11-06'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Cloudflare
- Zero Trust
- WARP
summary: 前言 之前写过用cloudflare零信任功能的tunnel功能做内网穿透。然后这几天又看了看文档，发现cf的零信任需要装一个warp的客户端。
license: 版权归原作者所有
content_hash: sha256:431996b438c204704976d35434792ac0aef3eb9d73ccf648a745e4820d6b8ccf
---

> **原文标题**：滥用 Cloudflare ZeroTrust WARP 科学上网 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/cloudflare-zerotrust-proxy>
> **发布日期**：2022-11-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)

# 滥用 Cloudflare ZeroTrust WARP 科学上网

前言 之前写过用cloudflare零信任功能的tunnel功能做内网穿透。然后这几天又看了看文档，发现cf的零信任需要装一个warp的客户端。

Y4er2022年11月6日3 分钟阅读

[#Cloudflare](/tags/Cloudflare/)[#Zero Trust](/tags/Zero%20Trust/)[#WARP](/tags/WARP/)

文章目录

[前言](#前言)[原理](#原理)[全局代理配置](#全局代理配置)[单端口Proxy模式](#单端口proxy模式)[优缺点](#优缺点)[抛弃官方客户端](#抛弃官方客户端)[真实IP和地理位置](#真实ip和地理位置)

折腾了一下cf的零信任，发现了很多好玩的。虽然hostloc的mjj们应该都玩过了，我还是在这里记录一下。

关键字：cloudflare、warp、vpn。

## 前言

之前写过用cloudflare零信任功能的tunnel功能做内网穿透。然后这几天又看了看文档，发现cf的零信任需要装一个warp的客户端。

## 原理

和tunnel的原理差不多，都是cf用自己的cdn节点做代理访问。

## 全局代理配置

客户端直接从<https://1.1.1.1/> 这里下载对应平台的软件即可。

需要一个cloudflare账号，最好不要用自己的域名邮箱，用gmail，不然会让验证付款方式。

![image.png](./images/01.webp)

登陆进去点零信任的按钮。进去后会让你填你的组织名，随便填记住就行。然后填信用卡的地方跳过（这个地方有风控，最好用老账号）。

然后setting-authentication

![image.png](./images/02.webp)

如下配置

![image.png](./images/03.webp)

App Launcher中是配置谁可以访问主页的地方，点击Rule-Add Rule

![image.png](./images/04.webp)

然后点击warp client 配置客户端 `settings/devices/edit`

![image.png](./images/05.webp)

配置谁可以登陆零信任客户端

![image.png](./images/06.webp)

![image.png](./images/07.webp)

然后warp客户端中登陆零信任账户

![image.png](./images/08.webp)

输入你的组织名后会弹一个链接在浏览器

![image.png](./images/09.webp)

这里要输入和你上面warp client规则匹配的邮箱，输入验证码登陆即可。

![image.png](./images/10.webp)

验证成功后让你打开warp客户端，此时warp变成了这个样子

![image.png](./images/11.webp)

直接点链接就可以了。

测速

![image.png](./images/12.webp)

## 单端口Proxy模式

settings/devices 这个地方设置单端口监听。

![image.png](./images/13.webp)

因为是零信任team模式，这个监听策略会下发到客户端。

浏览器这个插件得配socks4

![image.png](./images/14.webp)

其他配socks5也可以，玄学。

## 优缺点

优点不用说，快就是优点，而且cf节点可能会被一些厂商认为是原生IP，懂得都懂。

缺点有一些网站可能会屏蔽cf的cdn节点，比如奈飞。

还有就是这个东西是可以换IP的，有cf的IP池在，不过需要折腾一下咯，关键词：`cloudflare warp 解锁`。

## 抛弃官方客户端

warp原理就是wireguard协议

所以用 <https://github.com/ViRb3/wgcf> 导出wireguard配置用wireGuard客户端链接就行了。

## 真实IP和地理位置

根据官方文档 <https://developers.cloudflare.com/warp-client/known-issues-and-faq/> 说的是，warp不会泄露用户IP地址，实测也确实没有泄露用户地址。

在社区讨论中 <https://community.cloudflare.com/t/beware-cloudflare-warp-does-not-always-hide-your-ip/425348/14> 提到，泄露IP地址应该是个BUG，在最新版已经修复了。

但是最重要的一点就是，虽然不会泄露真实IP，但是会泄露你的地理位置。这个原意是为了你在北京点外卖不给你定位到美国去，文档翻译回来如图

![image.png](./images/15.webp)

因为cf会给你路由到离你最近的cf节点上，比如我是北京市的IP，那么访问baidu.com时，baidu虽然不会收到我的真实IP，但是他会收到同为北京市的cf节点的IP，而这个IP是离你最近的CF节点的IP。所以这东西不适合用来日站。

并且节点发送给目标服务器的http请求中，有cf的特征，如图。

![image.png](./images/16.webp)

全是特征啊…

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**对ZDI公布的InfraSuite Device Master一揽子漏洞的分析**](/posts/infrasuite-device-master-cves/)

[下一篇 →**CVE-2022-41828 Amazon Redshift JDBC Driver RCE**](/posts/cve-2022-41828-amazon-redshift-jdbc-driver-rce/)

Continue reading

## 相关文章

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)2022年9月30日4 分钟阅读

## [Cloudflare Tunnel 内网穿透](/posts/cloudflare-tunnel/)

打开它提示的url用你的cloudflare账号登录，选择域名后会生成一个cert.pem鉴权文件。

[#Cloudflare](/tags/Cloudflare/)[#Tunnel](/tags/Tunnel/)[#内网穿透](/tags/%E5%86%85%E7%BD%91%E7%A9%BF%E9%80%8F/)

[→](/posts/cloudflare-tunnel/)

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)2023年1月4日3 分钟阅读

## [Tailscale 异地组网/P2P内网穿透](/posts/tailscale/)

前言 疫情居家办公期间，折腾了一段时间的cloudflare tunnel，但是网速时好时坏，rdp卡成ppt，向日葵在mac上也不好用，后来在v2ex上发现了Tailscale和ZeroTier两款点对点穿透工具，折腾一下发现比cf tunnel好用一万倍，nat打洞成功之后ping只有5ms…

[#内网穿透](/tags/%E5%86%85%E7%BD%91%E7%A9%BF%E9%80%8F/)[#p2p](/tags/p2p/)[#tailscale](/tags/tailscale/)

[→](/posts/tailscale/)

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)2021年3月20日6 分钟阅读

## [使用serverless实现动态添加水印](/posts/using-serverless-add-watermark/)

之前自己使用的cloudflare的防火墙规则拦住了一些垃圾爬虫，但是发现cloudflare再牛还是拦不住一些盗文章偷图的人，与其防不胜防，干脆直接给自己的图片加上水印拉到。

[#serverless](/tags/serverless/)

[→](/posts/using-serverless-add-watermark/)
