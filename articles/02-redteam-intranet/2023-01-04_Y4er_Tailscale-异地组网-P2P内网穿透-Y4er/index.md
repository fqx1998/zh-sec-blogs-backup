---
title: Tailscale 异地组网/P2P内网穿透 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/tailscale
published_at: '2023-01-04'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 内网穿透
- p2p
- tailscale
summary: 前言 疫情居家办公期间，折腾了一段时间的cloudflare tunnel，但是网速时好时坏，rdp卡成ppt，向日葵在mac上也不好用，后来在v2ex上发现了Tailscale和ZeroTier两款点对点穿透工具，折腾一下发现比cf
  tunnel好用一万倍，nat打洞成功之后ping只有5ms…
license: 版权归原作者所有
content_hash: sha256:6a89e66e2bb4c0dc58b28eead5bf72f850447c73fff3bf1df75bd33cd49b7458
---

> **原文标题**：Tailscale 异地组网/P2P内网穿透 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/tailscale>
> **发布日期**：2023-01-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)

# Tailscale 异地组网/P2P内网穿透

前言 疫情居家办公期间，折腾了一段时间的cloudflare tunnel，但是网速时好时坏，rdp卡成ppt，向日葵在mac上也不好用，后来在v2ex上发现了Tailscale和ZeroTier两款点对点穿透工具，折腾一下发现比cf tunnel好用一万倍，nat打洞成功之后ping只有5ms…

Y4er2023年1月4日3 分钟阅读

[#内网穿透](/tags/%E5%86%85%E7%BD%91%E7%A9%BF%E9%80%8F/)[#p2p](/tags/p2p/)[#tailscale](/tags/tailscale/)

文章目录

[前言](#前言)[注册](#注册)[原理](#原理)[配置](#配置)[MagicDNS](#magicdns)[延迟](#延迟)[exit node](#exit-node)[Subnet routers](#subnet-routers)[中继服务器](#中继服务器)[竞品](#竞品)[参考](#参考)

## 前言

疫情居家办公期间，折腾了一段时间的cloudflare tunnel，但是网速时好时坏，rdp卡成ppt，向日葵在mac上也不好用，后来在v2ex上发现了Tailscale和ZeroTier两款点对点穿透工具，折腾一下发现比cf tunnel好用一万倍，nat打洞成功之后ping只有5ms，这里记录下折腾的笔记。

## 注册

用GitHub账号登录就行

## 原理

传统的vpn结构如图

![image.png](./images/01.webp)

Tailscale的网络结构如图

![image.png](./images/02.webp)

就近原则

两台机器链接如果可以穿透nat打洞成功，那么就是直连，否则就是走Tailscale的中继服务器（derp）。

两台机器其实都是基于wireguard的实现，链接上Tailscale的机器会加一个网卡用于wireguard链接。

![image.png](./images/03.webp)

更详细的原理见官方的博客 <https://tailscale.com/blog/how-nat-traversal-works/>

## 配置

没啥好讲的，安装对应的客户端，然后登录账号就行了。

## MagicDNS

Tailscale提供了一个类似内网dns的服务，将所有加入到Tailscale网络中的节点分配一个对应的ip和dns，这样用户不需要记ip了。

## 延迟

![image.png](./images/04.png)

自动打洞，work机器和poop机器在同一局域网，所以打洞用的192的段，我测试公司电脑和家里电脑同城打洞成功后只有5ms延迟，没打洞成功就是走的图中的中继DERP服务器了。

## exit node

tailscale可以实现FQ，需要先开启ip转发 <https://tailscale.com/kb/1103/exit-nodes/#enable-ip-forwarding>

```bash
If your Linux system has a /etc/sysctl.d directory, use:

echo 'net.ipv4.ip_forward = 1' | sudo tee -a /etc/sysctl.d/99-tailscale.conf
echo 'net.ipv6.conf.all.forwarding = 1' | sudo tee -a /etc/sysctl.d/99-tailscale.conf
sudo sysctl -p /etc/sysctl.d/99-tailscale.conf

Otherwise, use:

echo 'net.ipv4.ip_forward = 1' | sudo tee -a /etc/sysctl.conf
echo 'net.ipv6.conf.all.forwarding = 1' | sudo tee -a /etc/sysctl.conf
sudo sysctl -p /etc/sysctl.conf
If your Linux node uses firewalld, you may need to also allow masquerading due to a known issue. As a workaround, you can allow masquerading with this command:

firewall-cmd --permanent --add-masquerade
```

通过在国外vps上运行

```
sudo tailscale up --advertise-exit-node
```

然后网页控制台中这个节点点击`Edit route settings`开启此功能

![image.png](./images/05.webp)

然后在windows的托盘图标中，可以选择本机所有流量走出口节点

![image.png](./images/06.webp)

## Subnet routers

因为每个账号只有20台设备数，所以可能会遇到需要开放一整个网段192.168.1.1/24的情况，我还没遇到，读者看文档自己配置吧。

<https://tailscale.com/kb/1019/subnets/>

## 中继服务器

打洞成功率和网络情况有关系，所以为了链接成功率和保证低延迟，可以自建derp中继服务器，我不需要，所以读者移步 <https://icloudnative.io/posts/custom-derp-servers/>

## 竞品

向日葵、蒲公英、anydesk、todesk什么的都不考虑

1. parsec
2. n2n
3. Nebula
4. ZeroTier
5. tinc

相对来说tailscale界面好看，功能也不差，主要是稳定。

## 参考

1. <https://icloudnative.io/posts/custom-derp-servers/>
2. <https://tailscale.com/kb/>
3. <https://tailscale.com/blog/how-nat-traversal-works/>

这篇文章更多是记录一下自己折腾的东西，水文。

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**Java静态分析框架Tai-e的简单使用**](/posts/simple-use-of-the-java-static-analysis-framework-tai-e/)

[下一篇 →**dotnet host startup hook**](/posts/dotnet-host-startup-hook/)

Continue reading

## 相关文章

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)2022年9月30日4 分钟阅读

## [Cloudflare Tunnel 内网穿透](/posts/cloudflare-tunnel/)

打开它提示的url用你的cloudflare账号登录，选择域名后会生成一个cert.pem鉴权文件。

[#Cloudflare](/tags/Cloudflare/)[#Tunnel](/tags/Tunnel/)[#内网穿透](/tags/%E5%86%85%E7%BD%91%E7%A9%BF%E9%80%8F/)

[→](/posts/cloudflare-tunnel/)

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)2022年11月6日3 分钟阅读

## [滥用 Cloudflare ZeroTrust WARP 科学上网](/posts/cloudflare-zerotrust-proxy/)

前言 之前写过用cloudflare零信任功能的tunnel功能做内网穿透。然后这几天又看了看文档，发现cf的零信任需要装一个warp的客户端。

[#Cloudflare](/tags/Cloudflare/)[#Zero Trust](/tags/Zero%20Trust/)[#WARP](/tags/WARP/)

[→](/posts/cloudflare-zerotrust-proxy/)

[瞎折腾](/categories/%E7%9E%8E%E6%8A%98%E8%85%BE/)2021年3月20日6 分钟阅读

## [使用serverless实现动态添加水印](/posts/using-serverless-add-watermark/)

之前自己使用的cloudflare的防火墙规则拦住了一些垃圾爬虫，但是发现cloudflare再牛还是拦不住一些盗文章偷图的人，与其防不胜防，干脆直接给自己的图片加上水印拉到。

[#serverless](/tags/serverless/)

[→](/posts/using-serverless-add-watermark/)
