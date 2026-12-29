---
title: 2024 强网杯决赛 - st
author: weyung
blog_name: 首页 | weyung's Blog
blog_url: https://blog.weyung.cc/
source_url: https://blog.weyung.cc/posts/959feb0f
published_at: '2024-12-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: SB 题
license: 版权归原作者所有
content_hash: sha256:0712947d33a13d71bfee7d323bdae0ffadcf02c885d42ed86227cad8ed11983f
---

> **原文标题**：2024 强网杯决赛 - st
> **作者 / 博客**：weyung（[首页 | weyung's Blog](https://blog.weyung.cc/)）
> **原文链接**：<https://blog.weyung.cc/posts/959feb0f>
> **发布日期**：2024-12-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

misc 搞一搞变成 re，然后塞到 crypto 里面，啥卵出题人的嘛嘛炸了。

### 题目

给一个 `encrypt` 和生成的密文 `data.bin`，然后让你解。

### 分析

首先 IDA 打开看一下，哎您猜怎么着，依托答辩，除了一开始的 MT19937 能瞪出来，后面一堆迷惑操作根本不知道在搞什么飞机
这时需要选手稍微顿悟一下，猜出这是隐写算法 [Syndrome-Trellis Codes](http://dde.binghamton.edu/download/syndrome/)

Gao 了半天没 Gao 出来，我符号表都快还原到最底层了也没瞪出来他除了参数 `h` 还改了什么，有空再补。

标签[CTF](/tags/ctf/)[Crypto](/tags/crypto/)

日期2024 年 12 月 9 日

分类[CTF](/categories/ctf/)

文章作者weyung

文章链接<https://blog.weyung.cc/posts/959feb0f/>

许可协议[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
