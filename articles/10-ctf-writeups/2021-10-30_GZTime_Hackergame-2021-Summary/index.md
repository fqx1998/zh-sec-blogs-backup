---
title: Hackergame 2021 Summary
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2021/9f04efbd
published_at: '2021-10-30'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
summary: Hackergame 2021 参赛总结，拿了 Rank 4，好耶！
license: 版权归原作者所有
content_hash: sha256:69398acf944aa5a7bcfdde9612164f85aabeb4437d8510238f1c0bb0011c4f99
---

> **原文标题**：Hackergame 2021 Summary
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2021/9f04efbd>
> **发布日期**：2021-10-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 一纸总结

## Write Up

- [Hackergame 2021 Writeup 0x00](/posts/2021/c0688e30/)
  签到、进制十六——参上、去吧！追寻自由的电波、猫咪问答 Pro Max、卖瓜、
  透明的文件、旅行照片、FLAG 助力大红包、图之上的信息、加密的 U 盘、密码生成器
- [Hackergame 2021 Writeup 0x01](/posts/2021/b76fbea6/)
  Easy RSA、minecRaft、Micro World、卷王与野生的 GPA、p😭q、Amnesia、灯，等灯等灯 (1)、阵列恢复大师
- [Hackergame 2021 Writeup 0x02](/posts/2021/2e66ef1c/)
  助记词、Co-Program、马赛克、JUST BE FUN、fzuu、超 OI 的 Writeup 模拟器 (1, 2)

## Summary

说起来我是很久没更新博客了，现在到底怀念起深圳的生活了，感觉不会像现在这么杂乱。

现在是`2021-10-30`中午`12:49`，尚未吃饭，Hackergame2021 刚刚结束，今年有一些“进步”，得分 `6600`，总排名 `Rank 4`。

某种意义上这也许是我近几年每年最盼望、最令我兴奋的活动了。虽然今年也很多的不同，比如今年转专业之后是在实验室打比赛而不是宿舍了（到底什么时候六改四啊 orz），比如今年作为俱乐部和战队负责人与科大一起协办比赛了，再比如今年拉了 `TonyCrane` 入坑，他也玩的很开心，这里丢个他的 [WriteUp](https://blog.tonycrane.cc/p/c05d7b7c.html) ~~快去围观~~

`mcfx` 依旧杀疯，而话不多说直接 AK 走人，今年他也写了质量提升了很多的 [WriteUp](https://mcfx.us/posts/2021-10-30-hackergame-2021-writeup/) ~~终于不是超 OI 的 Writeup 模拟器了~~

不过比起这些，一年下来因为上一届 Hackergame 的影响也甚多，包括现在作为战队负责人，这一年在 CTF 的路上越走越远了，暑假时候因为国赛去了哈尔滨，还去了趟北京，某天半夜十一点面基了 `NanoApe` ~~好小一只（bushi~~，前段时间的祥云杯也顺道见了 `mcfx`，颇有种追星的感觉，到底是觉得很梦幻。

话题有点跑偏，Hackergame 的高质量、趣味性还是一如既往对我有着很强的吸引力，比赛时候也总是很上头，借用一位朋友的话：**Hackergame 跟吸 ~~drug~~ 似的**。唯一的遗憾是本来想抢一血，结果只拿到了 `minecRaft` 的二血……

这七天依旧是肝，但也的确是爽，接下来准备正式开篇，如往常一样，我不会仅限于题目解法，所以再次让我们进入 —— Hackergame 的世界。

这里是主办方的[官方 write up](https://github.com/ustc-hackergame/hackergame2021-writeups)，全部代码文件可见仓库：[Github](https://github.com/USTC-Hackergame/hackergame2021-writeups/tree/master/players/GZTime/scripts)
