---
title: 手机控制电脑上的pi-agent
author: zsm
blog_name: Zsm's blog
blog_url: https://www.zhuangsanmeng.xyz/
source_url: https://www.zhuangsanmeng.xyz/posts/piremote
published_at: '2026-09-22'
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
- AI
summary: 用手机远程控制电脑上运行的 pi agent：在 Mac 上借助 herdr 等工具实现随时查看与操作 agent 任务。
license: 版权归原作者所有
content_hash: sha256:bdda69c1a31f0a17797cd1d4d987da77096844d743ce47253a60e60f2c6f1110
---

> **原文标题**：手机控制电脑上的pi-agent
> **作者 / 博客**：zsm（[Zsm's blog](https://www.zhuangsanmeng.xyz/)）
> **原文链接**：<https://www.zhuangsanmeng.xyz/posts/piremote>
> **发布日期**：2026-09-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

手机控制电脑上的pi-agent

2026-09-22

[AI](/archive/?category=AI)

/

 [AI](/archive/?tag=AI)

389 字

2 分钟

## 前言

上班太累了，最近总是需要熬到很晚，而且agent一直还在跑东西，可能是代码审计，也有可能是渗透，安全边界我做的很少，所以还是有点害怕的（，于是就研究了一下手机上远控电脑上pi的方法

## 配置

首先我本地是mac，如果不是mac的话，呃，哈哈()

[herdr](https://herdr.dev)是一个类似tmux的工具，不过更适配agent，这里安装直接就

> brew install herdr

基础配置就按照官网文档上面的走就行了，这里就不多写了(比较懒)。

我找了好几个手机远程控制的插件，最后选择了[heeler](https://github.com/ZingerLittleBee/Heeler)

> herdr plugin install ZingerLittleBee/Heeler/plugin —ref main —yes
> herdr plugin action invoke heeler.pair

如果你在一个局域网下，这样扫描一下二维码就够了，如果不在或者是出门也想远控的话，可以买一个vps

详细参考[文档](https://github.com/ZingerLittleBee/Heeler/blob/main/docs/guides/vps-jump-host-setup.md)

简而言之就是你在mac本机搞个身份key，在vps上面搞两个用户，一个给手机连接，一个内部转发流量，这样会安全一点点，然后直接用手机连接vps这个端口就行了

> 注：如果你用局域网连接过并且有记录保存，先把这个删除掉，要不然连接不上去

配置好后，在mac上面给ssh开个持久化，防止电脑熄屏后关闭连接

![image](./images/01.webp)

![image](./images/02.webp)

做好之后效果还是不错的

## 后话

后面也许会一步一步开源自己的pi配置了()

手机控制电脑上的pi-agent

<https://www.zhuangsanmeng.xyz/posts/piremote/>

作者

zsm

发布于

2026-09-22

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[pi代码审计](/posts/pidmsj/) [京津冀长城杯2026线下决赛](/posts/ccbjs/)

[豫ICP备2024048128号-1](https://beian.miit.gov.cn/)

NORMAL | © 2026 zsm |     main

utf-8 | astro  | [RSS](/rss/) [Atom](/atom/) [Sitemap](/sitemap-index.xml)
