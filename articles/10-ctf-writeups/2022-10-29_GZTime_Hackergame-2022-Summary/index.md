---
title: Hackergame 2022 Summary
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2022/a689d378
published_at: '2022-10-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
summary: Hackergame 2022 参赛总结
license: 版权归原作者所有
content_hash: sha256:ef3a40981ae6543552f967898ea8a22b5a65ab1474c4f05d0aaa1972146425a7
---

> **原文标题**：Hackergame 2022 Summary
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2022/a689d378>
> **发布日期**：2022-10-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 一纸总结

## Write Up

- [Hackergame 2022 Writeup 0x00](/posts/2022/165b722b/)
  签到、猫咪问答喵、家目录里的秘密、HeiLang、Xcaptcha、旅行照片 2.0、
  猜数字、LaTeX 机器人、线路板、蒙特卡罗轮盘赌、Flag 的痕迹、光与影
- [Hackergame 2022 Writeup 0x01](/posts/2022/615c42bd/)
  量子藏宝图、片上系统 (部分)、链上记忆大师 (部分)、企鹅拼盘 (部分)、杯窗鹅影、置换魔群 (部分)、
  RoboGame、Flag 自动机、安全的在线测评、微积分计算小练习、火眼金睛的小 E(部分)
- [Hackergame 2022 Writeup 0x02](/posts/2022/f8551307/)
  传达不到的文件、惜字如金、二次元神经网络、看不见的彼方、你先别急、不可加密的异世界
- [Hackergame 2022 Writeup 0x03](/posts/2022/aff61fe9/)
  evilCallback

## Summary

Hackergame 已经算是成为我每年生日后的最尽兴的一次狂欢了，今年因为时间安排原因 Writeup 没有很快更新，不过我也会尽快的。

今年比赛也算是让我暂时跳脱出闹心的琐事，把办校赛和学业内的一系列破事抛到脑后，半学期的 TCP 抓包分析的枯燥计网实验哪里有研究 v8 的洞怎么利用有意思（

今年的题目趣味性一如既往的高，不过题目难度也是上升了不少……虽然今年大家也确实卷啊……去年 `6600` 能到 Rank 4，今年 `8250` 分也才 Rank 7，不过今年 mcfx 没成功 AK，一直和 4 老师缠缠绵绵纠缠于第一第二名。

也算是传统行为让大家图一乐，我日常开始囤 flag（继承 NanoApe 的意志），今年一共交了 `42` 个 flag，其中 38 个是囤着一起交的，因为当时想着「攒够 7000 分就交」，然后在大约 6800 的地方卡了蛮久。

到底是交了之后让大家精神了一次，然后就看到「刘大爷」（其实不知道是谁）直接冲了榜一，给 mcfx 顶破了，再来了一个无签到题的嘲讽（

不过为了方便给大家带来各种不同的思路，~~同时也为了引流~~，这里放几个朋友们的题解：[mcfx 的](https://mcfx.us/posts/2022-10-29-hackergame-2022-writeup/)，[TonyCrane 的](https://blog.tonycrane.cc/p/630bfdd5.html) 以及建议去 [官方仓库](https://github.com/USTC-Hackergame/hackergame2022-writeups) 查看更多人及官方的题解。

因为这两年自己也学了不少东西，最后写出来的题解可能不会再像前两年那么**新人友好**，有些概念、方法可能站在目前自己的角度只是提一句的东西，但实际可能会需要一段时间的学习才能理解，如果阅读门槛略高的话，可以移步前两年的题解入门，再来看看今年的题解，这样也能更好的理解今年的题目。（这句是 copilot 说的）

不过也有比较失望的地方，就是这次题目里没有关于 esolang 的内容，想起来前两年手搓 `brainfuck` 和用 Excel 写三维代码的日子，到觉得有些怀念了。

好啦，那就敬请扶好站稳，我们启程 —— Hackergame 2022！

![](./images/01.webp)
