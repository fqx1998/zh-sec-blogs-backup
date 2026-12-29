---
title: 关于靶场网络配置
author: zsm
blog_name: Zsm's blog
blog_url: https://www.zhuangsanmeng.xyz/
source_url: https://www.zhuangsanmeng.xyz/posts/network_with_htb
published_at: '2025-04-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- zsm
- CTF
- Crypto
- 密码学
- Web安全
- 渗透测试
- writeup
- 开发笔记
- HTB
- THM
summary: 解决 HTB / THM 靶场网络连接问题：本机代理下的 OpenVPN 配置，以及 OrbStack、WSL、虚拟机中的网络设置。
license: 版权归原作者所有
content_hash: sha256:219eb4b3d9026b8d70f602f31fc09f58042ee9a0e2e541be4a92b29731561221
---

> **原文标题**：关于靶场网络配置
> **作者 / 博客**：zsm（[Zsm's blog](https://www.zhuangsanmeng.xyz/)）
> **原文链接**：<https://www.zhuangsanmeng.xyz/posts/network_with_htb>
> **发布日期**：2025-04-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

关于靶场网络配置

2025-04-23

[环境配置](/archive/?category=%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE)

/

 [HTB](/archive/?tag=HTB)

/

 [THM](/archive/?tag=THM)

352 字

2 分钟

## 前言

闲的无聊，看群友遇到这种问题，想到以后学弟学妹有可能也有这种问题，那就写一下吧～

## 本机配置

我这里本地是mac，代理挂黑猫

1. 黑猫挂上系统代理，把端口记录下来，开局域网连接
2. 把这个端口露出去
3. 在htb&thm下载`.ovpn`文件，这里只说`udp`文件的配置
4. vim添加进去`socks-proxy 127.0.0.1 port`

## 虚拟机配置

### orbstack&wsl

我目前使用orbstack的，可以直接吃到本地配置，朋友用的wsl2也可以，所以不用额外配置的xd，还是太全面了

### pd&vm

虚拟机我一般开的`桥接`，要么虚拟机里面下个黑猫重复上面的操作，要么去吃本机代理

这里更推荐吃本机
设置里面直接去配置代理，把本机的ip和代理端口加进去，然后ping一下google什么的，能通就行了
虚拟机里面下个`.ovpn`运行一下，这个时候应该是可以通的

## 本地靶机相关

推荐virtualbox去当靶机容器，原因是好用
网络记得开桥接，攻击机也开桥接，但是有的时候弹shell不成功，一般是虚拟机容器的问题，这个时候我一般弹本机上，可以去解决这个问题

## 靶场相关

在线的推荐htb,thm
离线推荐vulnhub,hmv

关于靶场网络配置

<https://www.zhuangsanmeng.xyz/posts/network_with_htb/>

作者

zsm

发布于

2025-04-23

许可协议

MIT

部分信息可能已经过时

[关于HTB-THM连不上](/posts/about_htb-thm/) [能源大赛2025](/posts/ny2025/)

[豫ICP备2024048128号-1](https://beian.miit.gov.cn/)

NORMAL | © 2026 zsm |     main

utf-8 | astro  | [RSS](/rss/) [Atom](/atom/) [Sitemap](/sitemap-index.xml)
