---
title: 神人题目——三相之力
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/ctf/%E7%A5%9E%E4%BA%BA%E9%A2%98%E7%9B%AE%E2%80%94%E2%80%94%E4%B8%89%E7%9B%B8%E4%B9%8B%E5%8A%9B.html
published_at: '2026-10-08'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Writeup
- Misc
- CTF
summary: 题干： 你说的对，但是《三相之力》是由 Muscer 自主研发的一款全新杂项套娃题。……中间忘了……。总之你将扮演一位名为「Misc手」的神秘角色，在小小的附件中邂逅「Reversed」、「Gopher esolang」、「Bitmap
  RGBA」，找回失散的flag碎片——同时，逐步发掘「套娃」的真相。 解题 需要从...
license: 版权归原作者所有
content_hash: sha256:7067983feccdbc9575dbe50e1ea122461efa00c244bbd5233cd916183e5623f1
---

> **原文标题**：神人题目——三相之力
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/ctf/%E7%A5%9E%E4%BA%BA%E9%A2%98%E7%9B%AE%E2%80%94%E2%80%94%E4%B8%89%E7%9B%B8%E4%B9%8B%E5%8A%9B.html>
> **发布日期**：2026-10-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/10/8大约 1 分钟CTFWriteupMiscCTFMiscWriteup

---

##

你说的对，但是《三相之力》是由 Muscer 自主研发的一款全新杂项套娃题。……中间忘了……。总之你将扮演一位名为「Misc手」的神秘角色，在小小的附件中邂逅「Reversed」、「Gopher esolang」、「Bitmap RGBA」，找回失散的flag碎片——同时，逐步发掘「套娃」的真相。

##

需要从RGB四个通道的最低位提取信息。R通道能提取出一个png格式的图片（题目给出的reversed提示在这里用到），内容为一张二维码，扫码结果：

```
key_part1:0d000721_114514_1919810_
```

G通道能提取出一个压缩包，有密码的，经测试是真加密。联想到前面二维码解码结果，猜测可能是压缩包密码的一部分。

B通道似乎没有什么东西存在，但当用stegsolve查看B通道的最低位时，能看到一大堆条码。但这些条码并非真正可以扫描出结果的条码，需要导出为bin文件，加上BMP的文件头。位深为32位（题目提示Bitmap RGBA）。提取出来的bin文件经清洗有40000字节可用，结合位图大小计算公式 长x宽x（位深度/8），可以暴力破解得到长宽为100x100的位图，内容为一个二维码，解码得到第二部分的key。

```
key_part2:089d7147-6786-42b5-b81e-3b7e050304a6
```

两部分key组合起来，正是压缩包的密码。解压得到一个txt文件，用gopher esolang解码即可得到flag。

最近更新: 2026/12/23 14:20

贡献者: NAC_PROMIX,kanaDE

[上一页

单片机和偷摸零](/ctf/%E5%8D%95%E7%89%87%E6%9C%BA%E5%92%8C%E5%81%B7%E6%91%B8%E9%9B%B6.html)[下一页

第九届御网杯部分wp](/ctf/%E7%AC%AC%E4%B9%9D%E5%B1%8A%E5%BE%A1%E7%BD%91%E6%9D%AF%E9%83%A8%E5%88%86wp.html)
