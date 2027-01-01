---
title: 强制让小米AOD只能亮五分钟的机型保持AOD常亮
author: blog
blog_name: '0xBACB'
blog_url: https://blog.binklac.com/
source_url: https://blog.binklac.com/2f586df9bdee
published_at: '2022-11-22'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 科普
- 信息安全
- Minecraft
- 安卓
- CSharp
summary: 威尔的博客
license: 版权归原作者所有
content_hash: sha256:5a75ffcae98882af86da1e0071758f8bc4fd98fa031ad267cf31788e657a67d7
---

> **原文标题**：强制让小米AOD只能亮五分钟的机型保持AOD常亮
> **作者 / 博客**：blog（[0xBACB](https://blog.binklac.com/)）
> **原文链接**：<https://blog.binklac.com/2f586df9bdee>
> **发布日期**：2022-11-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

为了轻薄买了个小米的Civi，然后发现AOD五分钟就灭了，你这ADO了个寄吧.jpg

解决方式也很简单，`adb shell` 进去, 执行

```
settings put secure aod_mode_time 2
```
