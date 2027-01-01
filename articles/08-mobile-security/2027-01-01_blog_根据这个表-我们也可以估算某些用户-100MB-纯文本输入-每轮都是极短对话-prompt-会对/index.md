---
title: 根据这个表，我们也可以估算某些用户 100MB 纯文本输入 + 每轮都是极短对话 prompt 会对集群造成什么样的影响。100MB 纯文本算它 2000 万…
author: blog
blog_name: y11han's icu
blog_url: https://blog.y11han.top/
source_url: https://blog.y11han.top/notes/149
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- 博客
- 技术
- 分享
- 个人
- 安全
- 运维
- Linux
- Arch
- Android
- 搞机
- 哲学
- 原神
summary: 根据这个表，我们也可以估算某些用户 100MB 纯文本输入 + 每轮都是极短对话 prompt 会对集群造成什么样的影响。100MB 纯文本算它 2000 万 tokens，直接打爆窗口后还 0% 缓存命中，还有超短输出。 基本就是拿着
  950DT 最昂贵且稀缺的 Prefill 能力在虐，这个场
license: 版权归原作者所有
content_hash: sha256:207edef0f3ce3fb0ca2852d0638bb0186d21f3a65214afdde9dfd6c0b3a710e5
---

> **原文标题**：根据这个表，我们也可以估算某些用户 100MB 纯文本输入 + 每轮都是极短对话 prompt 会对集群造成什么样的影响。100MB 纯文本算它 2000 万…
> **作者 / 博客**：blog（[y11han's icu](https://blog.y11han.top/)）
> **原文链接**：<https://blog.y11han.top/notes/149>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

根据这个表，我们也可以估算某些用户 100MB 纯文本输入 + 每轮都是极短对话 prompt 会对集群造成什么样的影响。100MB 纯文本算它 2000 万 tokens，直接打爆窗口后还 0% 缓存命中，还有超短输出。

基本就是拿着 950DT 最昂贵且稀缺的 Prefill 能力在虐，这个场景差不多能让 950DT 的每卡营收跌掉 30%，并且与竞品拉到 3x 以上——此时梁叔叔还得多付 1.5x 的电费和 3x 的机柜。这谁遭得住啊？

梁叔叔有善心，但梁叔叔不是来做慈善的。
