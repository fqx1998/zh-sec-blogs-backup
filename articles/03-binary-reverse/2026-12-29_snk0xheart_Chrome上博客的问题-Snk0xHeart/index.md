---
title: Chrome上博客的问题 – Snk0xHeart
author: snk0xheart
blog_name: Snk0xHeart
blog_url: https://snk0xheart.top/
source_url: https://snk0xheart.top/shuoshuo/chrome%E4%B8%8A%E5%8D%9A%E5%AE%A2%E5%BE%88%E5%8D%A1%E7%9A%84%E6%83%85%E5%86%B5
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 网络安全
- 信息安全
- 二进制安全
- 漏洞挖掘
- 逆向工程
- 渗透测试
- 应急响应
- 安全研究
- CTF
- Pwn
- Reverse
- 个人成长
summary: 老早之前去别人的博客查资料的时候就有点不对劲了，为什么他的博客我看篇文章会这么卡，在其他地方都没有过，于是我就…
license: 版权归原作者所有
content_hash: sha256:30a35b5e42d2ac6053114f3373fae7eeb33280b46714dc323197938892a83d61
---

> **原文标题**：Chrome上博客的问题 – Snk0xHeart
> **作者 / 博客**：snk0xheart（[Snk0xHeart](https://snk0xheart.top/)）
> **原文链接**：<https://snk0xheart.top/shuoshuo/chrome%E4%B8%8A%E5%8D%9A%E5%AE%A2%E5%BE%88%E5%8D%A1%E7%9A%84%E6%83%85%E5%86%B5>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Chrome上博客的问题](https://snk0xheart.top/shuoshuo/chrome%e4%b8%8a%e5%8d%9a%e5%ae%a2%e5%be%88%e5%8d%a1%e7%9a%84%e6%83%85%e5%86%b5/)

老早之前去别人的博客查资料的时候就有点不对劲了，为什么他的博客我看篇文章会这么卡，在其他地方都没有过，于是我就把它归结于他博客代码优化差/这个主题优化的太差

然后直到今天，我更新我的博客的时候发现——我看我的文章也很卡，这就有点不对劲了，一度以为是这个主题太垃圾

但是我上虚拟机看就不会有这种情况，于是我开始怀疑，然后用edge（我用的是Chrome一般）访问了一下，发现居然一点都不卡，然后跑去问GPT，在尝试了诸多情况后发现——Chrome图形加速开了，关闭即可

但是，后面又发现了突然很卡，Chrome图形加速也关了，看板娘和歌不知为何也不见了，然后在一翻尝试下，重新打开了图形加速…然后一切都回来了，我服了

解决办法：在用其他浏览器/用虚拟机看不会的如此之卡的情况下，去Chrome-设置-系统-使用图形加速-关闭，然后重启浏览器即可解决（如果平时是关的，重新打开然后重启浏览器即可）

[评论](https://snk0xheart.top/shuoshuo/chrome%e4%b8%8a%e5%8d%9a%e5%ae%a2%e5%be%88%e5%8d%a1%e7%9a%84%e6%83%85%e5%86%b5/#post_comment)

18
