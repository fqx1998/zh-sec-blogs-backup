---
title: RCTF2025misc题解
author: MetaVi
blog_name: MetaVi
blog_url: https://metaviii.github.io/
source_url: https://metaviii.github.io/2025/11/RCTF2025misc%E9%A2%98%E8%A7%A3
published_at: '2025-11-17'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- WP
summary: 前言上号稍微看了一下，简单的nk基本都做了，所以这次就写了一道题（绝对不是我想偷懒） 这道还是蛮有意思，探究古早互联网恐怖迷因视频，让我想起来失传媒体goforapunch，有种相似性吧 做的时候真挺吓人的。。 Wanna Feel
  Love打开发现是一个eml文件，利用qq邮箱发给自己 第一问让我们发现邮件说了什么。...
license: 版权归原作者所有
content_hash: sha256:30cb1d265a67384ec54683329ddcfc3fa553428a223f911a2adf0789a187f59c
---

> **原文标题**：RCTF2025misc题解
> **作者 / 博客**：MetaVi（[MetaVi](https://metaviii.github.io/)）
> **原文链接**：<https://metaviii.github.io/2025/11/RCTF2025misc%E9%A2%98%E8%A7%A3>
> **发布日期**：2025-11-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

上号稍微看了一下，简单的`nk`基本都做了，所以这次就写了一道题~~（绝对不是我想偷懒）~~

这道还是蛮有意思，探究古早互联网恐怖迷因视频，让我想起来失传媒体`goforapunch`，有种相似性吧

做的时候真挺吓人的。。

# Wanna Feel Love

打开发现是一个eml文件，利用qq邮箱发给自己

![1763300573120](./images/01.webp)

第一问让我们发现邮件说了什么。

猜测是垃圾邮件隐写，解密：[spammimic - hide a message in spam](https://www.spammimic.com/)

得到：Don’t just listen to the sound; this file is hiding an ‘old relic.’ Try looking for the ‘comments’ that the player isn’t supposed to see.

第一问结束。

第二问让我们找XM文件中隐藏的信息。

我们看这个xm文件，用openMPT打开，发现

comments：They say if you trace the peaks carefully enough, it spells a sentence that was never meant to be heard.

以及：Instrument Name Can Anybody Extract The urban Legend Information About “Feel” From this XM file。

feel里看到：

![1763300826917](./images/02.webp)

一开始以为是摩斯密码，但是怎么也不对，直到试了二进制就对了

二进制串（这个图比较严谨，可以利用间距估算0和1的个数）：

```
0100100100100000010001100110010101100101011011000010000001000110011000010110111001110100011000010111001101110100011010010110001100100000011010000110010101111001011010000110010101111001011010000110010101111001
```

解码得到

![1763300971537](./images/03.webp)

I Feel Fantastic heyheyhey

这是第二问的答案，第二问结束。

第三问是社工，让我们找到视频ID，发布人和上传日期。

我们搜索I Feel Fantastic，发现是模因恐怖视频

![1763301106366](./images/04.webp)

我们需要找视频和发布人和日期，然后我们可以找到这个连接：[I Feel Fantastic | Know Your Meme](https://knowyourmeme.com/memes/i-feel-fantastic)

![1763301189476](./images/05.webp)

发布人：Creepyblog 日期：2009-04-15

我们在wikipedia（[I Feel Fantastic - Wikipedia](https://en.wikipedia.org/wiki/I_Feel_Fantastic)）下面可以找到这个引用：[“我感到太棒了”、会唱歌的安卓机器人塔拉和约翰·伯格隆背后的故事 | 作者：伊兹·利特 | 媒体 — The story behind “I Feel Fantastic,” Tara The Singing Android, and John Bergeron | by Yitzi Litt | Medium](https://yitzilitt.medium.com/the-story-behind-i-feel-fantastic-tara-the-singing-android-and-john-bergeron-fc83de9e8f36)

![1763301354774](./images/06.webp)

这篇文章很有用！

这里有原视频，但是youtube已经删除了，所以也进不了连接，但是我们在F12里面可以看到原本的连接：

![1763301935122](./images/07.webp)

```
<a class="ytp-title-link yt-uix-sessionlink" target="_blank" data-sessionlink="feature=player-title" tabindex="0" href="https://www.youtube.com/watch?v=rLy-AwdCOmI"></a>
```

可以看到原本的连接的id是rLy-AwdCOmI

第三问也就结束了。

第四问要购买连接，发送人和制造年份

购买连接我们可以在这篇文章里找到：

![1763302145548](./images/08.webp)

<https://androidworld.com/prod68.htm>

我们接着往下看，可以看到作者买了这个DVD，并且收到了包裹，还拍了个照片。

![1763302252705](./images/09.webp)

我们仔细看这个照片就能看到发送人：

![1763302306741](./images/10.webp)

Chris Willis

接下来就很容易看到制造年份：

![1763302449972](./images/11.webp)

2004

第四问结束。

第五问问我们电子墓碑，这个我直接问ai问出来的：

![1763302597363](./images/12.png)

或者我们仍旧可以在这篇文章的最底下评论看到电子墓碑：

![1763302734908](./images/13.webp)

得到：<https://www.findagrave.com/memorial/63520325/john-louis-bergeron>

（如果用gpt给的连接记得统一`_`和`-`）

第五问结束。

拿到flag：

![1763302875734](./images/14.webp)
