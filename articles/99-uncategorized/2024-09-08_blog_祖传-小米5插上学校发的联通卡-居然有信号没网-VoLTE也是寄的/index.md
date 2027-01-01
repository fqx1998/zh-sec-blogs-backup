---
title: “祖传”小米5插上学校发的联通卡，居然有信号没网，VoLTE也是寄的
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/china-unicom-can-not-edit-apn-settings
published_at: '2024-09-08'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: “祖传”小米5插上学校发的联通卡，居然有信号没网，VoLTE也是寄的；不过本喵给它把这个问题秒了 ：） 网上大佬说把有460 09的APN配置塞进去就行, 但本喵发现自己LineageOS是已经有这么几个项的, 但看到下面有一个
  ctnet 的APN配置写着 user_editable 和 user_visible均为...
license: 版权归原作者所有
content_hash: sha256:26245cedd7002eee809348f1680bdc7fdf82d54cf8be65d77c716c01a55a3e04
---

> **原文标题**：“祖传”小米5插上学校发的联通卡，居然有信号没网，VoLTE也是寄的
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/china-unicom-can-not-edit-apn-settings>
> **发布日期**：2024-09-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

“祖传”小米5插上学校发的联通卡，居然有信号没网，VoLTE也是寄的；不过本喵给它把这个问题秒了 ：）
网上大佬说把有460 09的APN配置塞进去就行, 但本喵发现自己LineageOS是已经有这么几个项的, 但看到下面有一个 ctnet 的APN配置写着 user_editable 和 user_visible均为 0 , 改为1之后点击重置默认设定就出好惹 (尚不清楚是什么原理)
