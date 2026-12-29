---
title: 2025 RCTF题解
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/2025-rctf-wp
published_at: '2025-11-18'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- 技术
- 题解
summary: 原来已经25年RCTF了。24RCTF记得我还在福州的地铁上打了一两个 把我做了的放上来吧。 chal.1 She only wanted to sing, but her voice was hidden in silence.
  What is this email trying to tell you? Look...
license: 版权归原作者所有
content_hash: sha256:0310c67b4e12af2d1cf37a31399b2cf19aa153b5e3155e8ba8e5a095820a8387
---

> **原文标题**：2025 RCTF题解
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/2025-rctf-wp>
> **发布日期**：2025-11-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

原来已经25年RCTF了。24RCTF记得我还在福州的地铁上打了一两个

把我做了的放上来吧。

### Wanna feel love

**chal.1** She only wanted to sing, but her voice was hidden in silence. What is this email trying to tell you? Look beyond what you hear — seek the whispers in the shadows, the comments that were never meant to be seen.

给了个eml，看着没有实际意义的，尝试用spammimic解码就有。

![](./images/01.webp)

**chal.2** She wants to tell you something, encoded in melodies. Within the digital symphony, her true voice emerges. What is the hidden message found in the XM file? The words she longed to sing, the feeling she wanted to share.

附件里有一个xm文件，找个支持声轨的软件打开听感觉是morse，但并不是。发现刚好是8的倍数，于是转了下

![](./images/02.webp)

**chal.3** She just feels love, and her legend once spread across YouTube. Her song touched hearts, but the original video on the YouTube platform has been removed — deleted, re-uploaded, distorted, like memories fading with time. Through the fragments of public records, find where her voice first echoed: the original video ID, upload date (YYYY-MM-DD), and the one who first shared her song.

不懂然后问了下gpt。真的会被取代掉吧。

![](./images/03.webp)

**chal.4** Her creator captured her voice, preserved in a 15-minute audio/video DVD. She only wanted to sing, and he gave her that chance. If you wish to purchase her album, to hear her songs of love, which link should you visit? After purchasing, who is the sender? And what is the actual creation year when these musical compositions first came to life?

![](./images/04.webp)

对了一大半，最后这个名字寄件人是网站页脚的

![](./images/05.webp)

**chal.5** Some called her creator a murderer, others said he built her out of love. She only wanted to sing. She wants to tell you. She just feels love. The truth lies in older archives — an obituary, a quiet memorial, where the story of her creator rests in digital silence. Find the developer's digital grave. (URL, no trailing slash)

还是能秒。

![](./images/06.webp)

后记：对着一个诡异女机器人搜东西真的很吓人

### **Asgard Fallen Down**

![](./images/07.webp)

Chal.1 What was the first command Loki executed after his agent established connection?

![](./images/08.webp)

![](./images/09.webp)

Chal.2 How many seconds passed between each heartbeat of Loki's agent?

![](./images/10.webp)

盲猜10

Chal.3 What processor model powers Thor's machine?

![](./images/11.webp)

![](./images/12.webp)

![](./images/13.webp)

![](./images/14.webp)

Chal.4 According to the screenshot Loki exfiltrated, which vulnerability scanning tool was Thor running at that moment?

![](./images/15.webp)

![](./images/16.webp)

![](./images/17.webp)

全复制进来

![](./images/18.webp)

![](./images/19.webp)

![](./images/20.webp)

![](./images/21.webp)

### Shadows of Asgard

Chal.1 What is the name of the company Loki used as camouflage on his C2 server's front page?

![](./images/22.webp)

Chal.2 Identify the complete file path where Loki's C2 agent was running.

![](./images/23.webp)

![](./images/24.webp)

![](./images/25.webp)

Chal.3 What is the taskId for the pwd command that Loki executed?

![](./images/26.webp)

![](./images/27.webp)

Chal.4 When was Thor's C: drive created?

![](./images/28.webp)

![](./images/29.webp)

![](./images/30.webp)

![](./images/31.webp)

Chal.5 What secret message did Loki hide in the file he uploaded?

![](./images/32.webp)

![](./images/33.webp)

![](./images/34.webp)

![](./images/35.webp)
