---
title: – -和Wireshark Live Support Bot 的对话，最后凌乱了有木有。。。
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/%E5%92%8Cwireshark-live-support-bot-%E7%9A%84%E5%AF%B9%E8%AF%9D%EF%BC%8C%E6%9C%80%E5%90%8E%E5%87%8C%E4%B9%B1%E4%BA%86%E6%9C%89%E6%9C%A8%E6%9C%89%E3%80%82%E3%80%82%E3%80%82
published_at: '2011-10-09'
archived_at: '2026-12-29'
category: 13-network-system
tags: []
summary: 先请达人们解答下wireshark里面udp.proc filter是怎么用的。。。 quark回答我说和udp options里面的collect process flow information有关，但他也告诉我开了这个选项也没法用。。。也的确是这样的。。。于是就不知道怎么回事了。。。…
license: 版权归原作者所有
content_hash: sha256:e59ef6487bd200e7eca517ff11b5ab2b8d2a162ad3f1bb850ffac348beb5b2b8
---

> **原文标题**：– -和Wireshark Live Support Bot 的对话，最后凌乱了有木有。。。
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/%E5%92%8Cwireshark-live-support-bot-%E7%9A%84%E5%AF%B9%E8%AF%9D%EF%BC%8C%E6%9C%80%E5%90%8E%E5%87%8C%E4%B9%B1%E4%BA%86%E6%9C%89%E6%9C%A8%E6%9C%89%E3%80%82%E3%80%82%E3%80%82>
> **发布日期**：2011-10-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

先请达人们解答下wireshark里面udp.proc filter是怎么用的。。。 quark回答我说和udp options里面的collect process flow information有关，但他也告诉我开了这个选项也没法用。。。也的确是这样的。。。于是就不知道怎么回事了。。。

我去wireshark live support上问，似乎是个”Expert assisted Bot”在回答，*号是我问的内容，>后面是他的回答 [http://www.wireshark.org/tools/helpdesk.html](http://rrurl.cn/j3APqC)
*How can I use udp.proc.srcpid filter? For example, I choose a process which is sending UDP packets, its pid is 1234, then I write udp.proc.srcpid==1234 but it shows nothing. I tried other filters of udp.proc but still nothing works. I’m confused about the usage of udp.proc filters. Thanks for your help!
> Not supported in Windows, without special drivers
* Er…I tried under Archlinux but still nothing works.
> What’s your FreeBSD version?
* Archlinux 3.0//(第一次凌乱。。。Archlinux哪有版本号这一说。。。只好先弄个3.0上去)
> …Tell me more
*Archlinux …
> …OK,you ask me “how can you use udp.proc.srcpid filter? For example, you choose a process which is sending UDP packets, its pid is 1234, then you write udp.proc.srcpid==1234 but it shows nothing. you tried other filters of udp.proc but still nothing works. You’re confused about the usage of udp.proc filters. Thanks for my help!”,tell me more
* I tried it under all platforms but nothing happens
> What speed is your frame relay connection?
* 100Mbps
> Tell me more…
* Is it something collect process flow information?
> I see.
* Is it something about collect process flow information?
> Say, do you have any psychological problems?

!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
* ….I bs you…
> Oh… ?

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/%e5%92%8cwireshark-live-support-bot-%e7%9a%84%e5%af%b9%e8%af%9d%ef%bc%8c%e6%9c%80%e5%90%8e%e5%87%8c%e4%b9%b1%e4%ba%86%e6%9c%89%e6%9c%a8%e6%9c%89%e3%80%82%e3%80%82%e3%80%82/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/%e5%92%8cwireshark-live-support-bot-%e7%9a%84%e5%af%b9%e8%af%9d%ef%bc%8c%e6%9c%80%e5%90%8e%e5%87%8c%e4%b9%b1%e4%ba%86%e6%9c%89%e6%9c%a8%e6%9c%89%e3%80%82%e3%80%82%e3%80%82/?share=facebook "Click to share on Facebook")
