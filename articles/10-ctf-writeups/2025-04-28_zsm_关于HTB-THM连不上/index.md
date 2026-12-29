---
title: 关于HTB-THM连不上
author: zsm
blog_name: Zsm's blog
blog_url: https://www.zhuangsanmeng.xyz/
source_url: https://www.zhuangsanmeng.xyz/posts/about_htb-thm
published_at: '2025-04-28'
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
summary: 如何解决HTB和THM的openvpn连接问题
license: 版权归原作者所有
content_hash: sha256:36dd85058da1c3ac64fd065116faf9cb2ce57c1163c969215c6f40c83d0c3c7e
---

> **原文标题**：关于HTB-THM连不上
> **作者 / 博客**：zsm（[Zsm's blog](https://www.zhuangsanmeng.xyz/)）
> **原文链接**：<https://www.zhuangsanmeng.xyz/posts/about_htb-thm>
> **发布日期**：2025-04-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

关于HTB-THM连不上

2025-04-28

[环境配置](/archive/?category=%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE)

/

 [HTB](/archive/?tag=HTB)

/

 [THM](/archive/?tag=THM)

254 字

1 分钟

## 主要问题

### 梯子配置

这里是mac系统，linux应该是类似的，win自己挂到linux虚拟机或者是梯子开局域网模式即可
`clash`or`v2rayN`都会有一个端口开放，我是直接暴露出去的，记得开系统代理即可

### .ovpn文件

tcp一般都能连上，但是只有htb的有，而且htb的联机模式还不是tcp

udp的问题一般在于连不上或者是机场不支持，机场不支持换一个就好了
连不上的话在.ovpn文件加入一句`socks-proxy 127.0.0.1 port`，端口就是梯子的端口

## 其他问题

全搞好了还不行？

1. mac推荐用orbstack，win推荐用wsl2，都直接走本机的环境，不用额外配置，缺点是没有ui
2. 非要虚拟机的话，里面下个梯子重复上面的操作，一般都不会有问题
3. 实在解决不了直接重装一个虚拟机得了xd，说不定是你以前把环境玩坏了

关于HTB-THM连不上

<https://www.zhuangsanmeng.xyz/posts/about_htb-thm/>

作者

zsm

发布于

2025-04-28

许可协议

MIT

部分信息可能已经过时

[五一长假vue3+nodejs全栈项目复盘](/posts/about51/) [关于靶场网络配置](/posts/network_with_htb/)

[豫ICP备2024048128号-1](https://beian.miit.gov.cn/)

NORMAL | © 2026 zsm |     main

utf-8 | astro  | [RSS](/rss/) [Atom](/atom/) [Sitemap](/sitemap-index.xml)
