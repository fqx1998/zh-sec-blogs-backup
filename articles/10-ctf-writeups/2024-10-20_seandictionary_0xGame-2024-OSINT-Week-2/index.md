---
title: 0xGame 2024-OSINT-Week 2
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/0xgame-2024-osint-week-2
published_at: '2024-10-20'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 0xGame
- OSINT
- WriteUp
summary: \ Week 2\ 互联网的一角 F12检视看见hint提示网站指向 用 DNS查询网站 https://dnschecker.org/ 检索CNAME记录 定位到OxG4me2024的Gayhub账号（doge 查看flag文件夹发现是假的
  查询commit history 得到修改前的内容 0xGame{W0w\
license: 版权归原作者所有
content_hash: sha256:ee8cf69966d41517bb6484f8e5055aff4b6442847cf9e23213c3c9b380159ffd
---

> **原文标题**：0xGame 2024-OSINT-Week 2
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/0xgame-2024-osint-week-2>
> **发布日期**：2024-10-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## [Week 2] 互联网的一角

- F12检视看见hint提示网站指向
- 用[DNS查询网站](https://dnschecker.org/)检索CNAME记录
- 定位到OxG4me2024的Gayhub账号（doge
- 查看flag文件夹发现是假的
- 查询commit history
- 得到修改前的内容
- 0xGame{W0w_u_kn0w_g1thub_p4ges!!}

## [Week 2] 给我干哪来了，这还是国内吗？？

- 图片有谷歌水印，选择查找谷歌街景地图
- 有用信息是一个餐馆，名字叫super st-bernard
- 直接在谷歌地图中搜索，第一个结果进入街景就发现一模一样
- 地址是`Bourg-Saint-Bernard 2, 1946 Bourg-Saint-Pierre, 瑞士`
- 0xGame{Switzerland_Valais_Entremont_Bourg-Saint-Pierre}
