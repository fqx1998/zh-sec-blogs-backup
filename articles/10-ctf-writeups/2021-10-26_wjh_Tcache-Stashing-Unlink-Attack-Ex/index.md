---
title: Tcache Stashing Unlink Attack Ex
author: wjh
blog_name: WJH's Blog
blog_url: https://blog.wjhwjhn.com/
source_url: https://blog.wjhwjhn.com/posts/tcache-stashing-unlink-attack-ex
published_at: '2021-10-26'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Pwn
- CTF
summary: 为了准备省赛的决赛，准备复习一下即将遗忘的一种重要的攻击技巧 Tcache Stashing Unlink Attack。 尝试着来做一下这道经典例题 HITCON CTF 2019 one punch man，在巧合间发现实际上这题可以不使用后门函数来攻击，如果直接利用
  Tcache Stashing Unlink...
license: 版权归原作者所有
content_hash: sha256:3b5b388b804cf651f40b7b5126448c73da8c076e6abe8c63f2781262fe6ae489
---

> **原文标题**：Tcache Stashing Unlink Attack Ex
> **作者 / 博客**：wjh（[WJH's Blog](https://blog.wjhwjhn.com/)）
> **原文链接**：<https://blog.wjhwjhn.com/posts/tcache-stashing-unlink-attack-ex>
> **发布日期**：2021-10-26 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![wjh](./images/01.webp)

 wjh 收录于  [Pwn](/categories/pwn/ "分类 - Pwn")  [CTF](/categories/ctf/ "分类 - CTF")

2021-10-26 2024-02-12 约 300 字 预计阅读 1 分钟
- 次阅读

- 条评论

![decryptor loading](./images/02.svg)

 进入
 重新加密
