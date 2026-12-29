---
title: 组合优于继承
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/rust/%E7%BB%84%E5%90%88%E4%BC%98%E4%BA%8E%E7%BB%A7%E6%89%BF.html
published_at: '2026-09-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Rust
summary: Rust一直有一个思想：“组合优于继承”。一直不理解到底是怎么一回事，现在终于弄明白了。 起因是：我想自写一个按钮组件，支持丰富的动画。作为懒省事的人，必然是能少写代码就尽量少写的。于是一个问题随之而来：按钮和动画，到底是什么关系？
  最开始想的是用Trait实现，但转念一想：按钮有各种子类，比如播放按钮、搜索按钮等。如...
license: 版权归原作者所有
content_hash: sha256:4f1ea62d1ec9027277bb6128ac863167bea39c3117169c165946a8398aa3a3a0
---

> **原文标题**：组合优于继承
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/rust/%E7%BB%84%E5%90%88%E4%BC%98%E4%BA%8E%E7%BB%A7%E6%89%BF.html>
> **发布日期**：2026-09-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/9/25小于 1 分钟RustRust

---

Rust一直有一个思想：“组合优于继承”。一直不理解到底是怎么一回事，现在终于弄明白了。

起因是：我想自写一个按钮组件，支持丰富的动画。作为懒省事的人，必然是能少写代码就尽量少写的。于是一个问题随之而来：按钮和动画，到底是什么关系？

最开始想的是用Trait实现，但转念一想：按钮有各种子类，比如播放按钮、搜索按钮等。如果用Trait，就必须为它们一个个实现动画方法，不划算。并且Trait与java的Interface类似，是契约式设计。它需要有实现者和消费者。既然按钮自己实现自己的动画，自己再消费掉自己的动画，那就没必要弄一个Trait了。约束+Animator struct即可。

最近更新: 2026/9/25 05:53

贡献者: NAC_PROMIX
