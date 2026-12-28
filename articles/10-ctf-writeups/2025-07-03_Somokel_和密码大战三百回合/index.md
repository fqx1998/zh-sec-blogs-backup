---
title: 和密码大战三百回合
author: Somokel
blog_name: 温婳霂
blog_url: https://somokel.github.io/
source_url: https://somokel.github.io/2025/07/03/%E5%92%8C%E5%AF%86%E7%A0%81%E5%A4%A7%E6%88%98%E4%B8%89%E7%99%BE%E5%9B%9E%E5%90%88
published_at: '2025-07-03'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- Crypto
summary: 老大，真的学不会密码……
license: 版权归原作者所有
content_hash: sha256:1d7e06df1f93d200a66ffa5acb3ba86b817255cbf795aeac899449f50a1b84a3
---

> **原文标题**：和密码大战三百回合
> **作者 / 博客**：Somokel（[温婳霂](https://somokel.github.io/)）
> **原文链接**：<https://somokel.github.io/2025/07/03/%E5%92%8C%E5%AF%86%E7%A0%81%E5%A4%A7%E6%88%98%E4%B8%89%E7%99%BE%E5%9B%9E%E5%90%88>
> **发布日期**：2025-07-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[CTF](/tags/CTF/)[Crypto](/tags/Crypto/)

[![cover of previous post](./images/01.webp)

上一篇

再学点渗透

信息收集旁站->...](/2025/07/05/%E5%86%8D%E5%AD%A6%E7%82%B9%E6%B8%97%E9%80%8F/ "再学点渗透")[![cover of next post](./images/01.webp)

下一篇

学学渗透

misc手没出路啊……学点渗透向c3看齐。](/2025/07/02/%E5%AD%A6%E5%AD%A6%E6%B8%97%E9%80%8F/ "学学渗透")

相关推荐

[![cover](./images/02.webp)

2024-12-03

Misc大乱炖

好像所有的misc手都有一个自己的all in one笔记，于是乱炖一通](/2024/12/03/Misc%E5%A4%A7%E4%B9%B1%E7%82%96/ "Misc大乱炖")[![cover](./images/01.webp)

2026-03-29

学点web

我学web……？真的假的。](/2026/03/29/%E5%AD%A6%E7%82%B9web/ "学点web")[![cover](./images/02.webp)

2025-07-14

L3Hctf2025misc题解

...](/2025/07/14/L3Hctf2025misc%E9%A2%98%E8%A7%A3/ "L3Hctf2025misc题解")[![cover](./images/01.webp)

2025-07-06

应急响应哇

这里是一些刷玄机时留下的笔记。 linux异常端口1.netstat网络连接命令，可以分析可疑端口、IP、PID 1234netstat...](/2025/07/06/%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E5%93%87/ "应急响应哇")[![cover](./images/01.webp)

2025-07-02

学学渗透

misc手没出路啊……学点渗透向c3看齐。](/2025/07/02/%E5%AD%A6%E5%AD%A6%E6%B8%97%E9%80%8F/ "学学渗透")[![cover](./images/02.webp)

2025-04-26

我要学提权.jpg

原谅我一点都不会提权。](/2025/04/26/%E6%88%91%E8%A6%81%E5%AD%A6%E6%8F%90%E6%9D%83-jpg/ "我要学提权.jpg")

![avatar](./images/03.webp)

Somokel

你要在这里认识我吗？

[文章

17](/archives/)[标签

12](/tags/)[分类

1](/categories/)

[Find Me](https://github.com/Somokel)

公告

悲喜交替，无有终点。

最新文章

[![学点web](./images/01.webp)](/2026/03/29/%E5%AD%A6%E7%82%B9web/ "学点web")

[学点web](/2026/03/29/%E5%AD%A6%E7%82%B9web/ "学点web")2026-03-29

[![写给明天。](./images/04.webp)](/2026/03/29/%E5%86%99%E7%BB%99%E6%98%8E%E5%A4%A9/ "写给明天。")

[写给明天。](/2026/03/29/%E5%86%99%E7%BB%99%E6%98%8E%E5%A4%A9/ "写给明天。")2026-03-29

[![学点密码](./images/01.webp)](/2025/10/29/%E5%AD%A6%E7%82%B9%E5%AF%86%E7%A0%81/ "学点密码")

[学点密码](/2025/10/29/%E5%AD%A6%E7%82%B9%E5%AF%86%E7%A0%81/ "学点密码")2025-10-29

[![L3Hctf2025misc题解](./images/02.webp)](/2025/07/14/L3Hctf2025misc%E9%A2%98%E8%A7%A3/ "L3Hctf2025misc题解")

[L3Hctf2025misc题解](/2025/07/14/L3Hctf2025misc%E9%A2%98%E8%A7%A3/ "L3Hctf2025misc题解")2025-07-14

[![玄机应急响应啊啊啊](./images/02.webp)](/2025/07/06/%E2%80%9C%E7%8E%84%E6%9C%BA%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E5%95%8A%E5%95%8A%E5%95%8A%E2%80%9D/ "玄机应急响应啊啊啊")

[玄机应急响应啊啊啊](/2025/07/06/%E2%80%9C%E7%8E%84%E6%9C%BA%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E5%95%8A%E5%95%8A%E5%95%8A%E2%80%9D/ "玄机应急响应啊啊啊")2025-07-06
