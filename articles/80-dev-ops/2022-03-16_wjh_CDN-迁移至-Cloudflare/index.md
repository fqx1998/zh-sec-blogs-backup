---
title: CDN 迁移至 Cloudflare
author: wjh
blog_name: WJH's Blog
blog_url: https://blog.wjhwjhn.com/
source_url: https://blog.wjhwjhn.com/posts/cdn-%E8%BF%81%E7%A7%BB%E8%87%B3-cloudflare
published_at: '2022-03-16'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Default
summary: 由于全站开启 https 的需要，把本博客的 DNS 解析以及 CDN 服务迁移到了 Cloudflare 上，相对以往网站在国内的加载速度可能会有所降低。
license: 版权归原作者所有
content_hash: sha256:07c811ade6b113205f0b4ac30f21b6ece40300546846f420f61f035d41235317
---

> **原文标题**：CDN 迁移至 Cloudflare
> **作者 / 博客**：wjh（[WJH's Blog](https://blog.wjhwjhn.com/)）
> **原文链接**：<https://blog.wjhwjhn.com/posts/cdn-%E8%BF%81%E7%A7%BB%E8%87%B3-cloudflare>
> **发布日期**：2022-03-16 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2022-03-23，文中内容可能已过时。

由于全站开启 https 的需要，把本博客的 DNS 解析以及 CDN 服务迁移到了 Cloudflare 上，相对以往网站在国内的加载速度可能会有所降低。
