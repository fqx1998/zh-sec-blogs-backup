---
title: 【CTFd】靶场安装与配置（同时支持Whale+Owl+AWD的Docker一键配置版v2）
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/05/%E3%80%90ctfd%E3%80%91%E9%9D%B6%E5%9C%BA%E5%AE%89%E8%A3%85%E4%B8%8E%E9%85%8D%E7%BD%AE%EF%BC%88%E5%90%8C%E6%97%B6%E6%94%AF%E6%8C%81whaleowlawd%E7%9A%84docker%E4%B8%80%E9%94%AE%E9%85%8D%E7%BD%AE
published_at: '2023-05-31'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTFd
- Docker
summary: V2更新了一些小东西 !!!NeedStar!!!Github-CTFd-docker 该版本的CTFd全部运…
license: 版权归原作者所有
content_hash: sha256:70f4990c501fb994b664c9debf301424bd26701d40090e949d488339e9424beb
---

> **原文标题**：【CTFd】靶场安装与配置（同时支持Whale+Owl+AWD的Docker一键配置版v2）
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/05/%E3%80%90ctfd%E3%80%91%E9%9D%B6%E5%9C%BA%E5%AE%89%E8%A3%85%E4%B8%8E%E9%85%8D%E7%BD%AE%EF%BC%88%E5%90%8C%E6%97%B6%E6%94%AF%E6%8C%81whaleowlawd%E7%9A%84docker%E4%B8%80%E9%94%AE%E9%85%8D%E7%BD%AE>
> **发布日期**：2023-05-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

V2更新了一些小东西
[!!!NeedStar!!!Github-CTFd-docker](https://github.com/huangzheng2016/CTFd-docker/)
该版本的CTFd全部运行在docker中，并且通过映射unix在docker里面控制宿主机的docker，以管理docker动态容器。使用该项目可以在5-10min之内构建出支持动态容器的靶场。
[旧的文章-【CTFd】靶场安装与配置（Docker一键配置版）](/2022/03/%E3%80%90ctfd%E3%80%91%E9%9D%B6%E5%9C%BA%E5%AE%89%E8%A3%85%E4%B8%8E%E9%85%8D%E7%BD%AE%EF%BC%88docker%E4%B8%80%E9%94%AE%E9%85%8D%E7%BD%AE%E7%89%88%EF%BC%89/)
前面一段时间，想基于CTFd进行二开一下。有不少前辈给CTFd写过插件，例如赵总的Whale，H1ve的Owl，和支持AWD的glowworm。
他们写的插件各有好处，Whale支持swarm的部署，Owl支持docker-compose（暂时不支持swarm，后面可以改，不过暂时没空），glowworm是目前唯一一个AWD插件。其中Whale和Owl都以来与Frp进行流量转发，通过不断重载frpc的配置实现，但是他们两个插件并不是增量刷新，而是以直接覆盖的形式进行。于是我整合了两个插件的内容和，让他们共用一个frps模块（现在才想到为什么不能用两个呢，但是这就要两个域名了不是吗）。
然而事情不是一帆风顺的，在修改了插件的目录结构后，整个插件都不能正常初始化了，还得对他们进行依赖的修改。然后对旧版的owl插件进行一定的修改，使用了新版的docker-compose工具以支持swarm的使用。
TODO: owl插件更新swarm支持（已更新）
另外作为一个安全平台，不更新到最新版本的CTFd内核总是有点不太合适，于是更新到了CTFd 3.5.2版本，也修改了不少安装流程，优化了安装体验，可以在docker-compose里面自定义域名等，也会自动生成密钥不容易被攻击。
[![](./images/01.webp)](/wp-content/uploads/2023/05/wp_editor_md_bcc53aed259c811881112883470a7344.jpg)
同时也测试了很多不同系统，也用该系统在本校新生赛中构建了一个全新的靶场，体验很棒。
小记而已，暂时就这样了。
