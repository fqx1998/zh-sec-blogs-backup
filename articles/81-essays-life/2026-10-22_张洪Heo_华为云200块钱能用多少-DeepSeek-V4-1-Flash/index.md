---
title: 华为云200块钱能用多少 DeepSeek-V4.1-Flash ？
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/ij44odfx.html
published_at: '2026-10-22'
archived_at: '2027-01-02'
category: 81-essays-life
tags:
- 评测
- 软件
- AIGC
- OpenClaw
summary: 前些天得了华为云的200块钱无门槛券，很多人都说整服务器，我是感觉服务器这东西多了也没啥用。研究了一下发现支持AI模型调用，这可真是刚需，我一天怎么也得干进去5-8亿token（不算高强度开发的日常情况）。 用的时候就发现有个很坑的点。华为云限制了1分钟最多100wtoken。
  因为deepseek的速度都比较快，这个...
license: 版权归原作者所有
content_hash: sha256:6c8adff06d4bf0130bee085113a4197619607da6417e64e3cd7f4e59b726a91a
---

> **原文标题**：华为云200块钱能用多少 DeepSeek-V4.1-Flash ？
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/ij44odfx.html>
> **发布日期**：2026-10-22 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前些天得了华为云的200块钱无门槛券，很多人都说整服务器，我是感觉服务器这东西多了也没啥用。研究了一下发现支持AI模型调用，这可真是刚需，我一天怎么也得干进去5-8亿token（不算高强度开发的日常情况）。

用的时候就发现有个很坑的点。华为云限制了1分钟最多100wtoken。

![限制token速度](./images/01.webp)

因为deepseek的速度都比较快，这个100wtoken的限额很容易就能达成。导致即使我单线程任务，也会因为这个限速总在断。

开始折磨了。

为了避免用超，我本次测试用了193.97元费用

![费用明细](./images/02.webp)

调用情况

![token情况](./images/03.webp)

2亿5千万token就干了我200多块，我的天呐。

![22%的失败率](./images/04.webp)

22%的超高失败率得益于token的限额。问了ai客服，解除限额需要提交工单？

![提交工单](./images/05.webp)

不过已经花完了，就不打算改配额了。感觉这么基础的问题都没人发现吗。

另外缓存命中率低到离谱，可能这也是超高价格的原因吧。不知道他这个缓存机制是怎么来的。我平常用OpenClaw和zcode，缓存基本上应该95以上啊。

![缓存命中率](./images/06.webp)

不过按照计费，即使全峰值，也应该才不到170。

![计费计算](./images/07.webp)

不过直接干api确实挺贵的，这只是我一天半的用量，看来还是得挂tokenplan。

## 总结

华为云调用DeepSeek api需要手动去开工单申请增加限额，否则一直限速一直断。

华为云的缓存率特别低。

华为云的DeepSeek调用价格偏高。

所以没有优惠的话，DeepSeek还是直连官方，或者用opencode等第三方tokenplan跑吧，要不真太贵了。
