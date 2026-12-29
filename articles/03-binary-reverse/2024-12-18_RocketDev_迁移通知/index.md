---
title: 迁移通知
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2024/12/18/migrate
published_at: '2024-12-18'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- pwn
- non-ctf
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:d5613d97d5a219ba2afb2574ba0314e3cc17c96f10ee0deee972e56a6ec46f9f
---

> **原文标题**：迁移通知
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2024/12/18/migrate>
> **发布日期**：2024-12-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**本站已正式迁移至[https://rocketma.dev](https://rocketma.dev/)**

原先网站托管在GitHub Pages上，在国内部分地区直接无法访问，每次和别人分享博客地址，
需要别人开梯子又不太好意思，于是我将博客迁移到了Cloudflare Pages，再怎么说Cloudflare
在国内至少能打开。考虑到原来的网址还挺长的，我还在cf买了一个域名，这样一方面和我的GitHub
ID直接关联，另一方面短了也好输。

Cloudflare Pages部署起来还是很方便的，甚至比GitHub还方便。Cloudflare买域名也很方便，
价格也不是很高（虽然比国内高，但至少方便）。

`<head>`中插入了js代码，检测到是GitHub的域名就自动重定向到新域名，不用担心原域名失效。
