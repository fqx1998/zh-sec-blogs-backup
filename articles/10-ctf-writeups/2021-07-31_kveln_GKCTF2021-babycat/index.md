---
title: GKCTF2021 babycat→
author: kveln
blog_name: guokeya.github.io
blog_url: https://guokeya.github.io/
source_url: https://guokeya.github.io/post/LHcckATV-
published_at: '2021-07-31'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: 巅峰极客 eml管理系统&&一个python题
license: 版权归原作者所有
content_hash: sha256:9c750af4c0740ec8c4842f437456a5c13d6748a68eb1ff2b6a927e3d9873e7d6
---

> **原文标题**：GKCTF2021 babycat→
> **作者 / 博客**：kveln（[guokeya.github.io](https://guokeya.github.io/)）
> **原文链接**：<https://guokeya.github.io/post/LHcckATV->
> **发布日期**：2021-07-31 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**题！
**题！
**题！

这题有啥意思嘛。。无限套娃？？？

# 题解

首先在lib/func.class.php中有个变量覆盖

![](./images/01.webp)

其次。index.php包含了这个文件。继续审计。整个CMS没啥文件操作。就sql。
然后题目给了个SSRF的后门，但是靶机访问不了。猜测路径要通过其他方式获得。。。脑瘫。
以前也有题是sql注入拿到hint。然后去访问web。
随便找个注入点，得到路径,hint.txt是源码中给的

![](./images/02.webp)

然后读/proc/net/tcp，发现有5000端口，老ssti了，exp一把嗦

![](./images/03.webp)

简单说下python题。
就是wget的参数注入读文件->审计->pickleC指令配合backdoor->cat /proc/1/environ->flag
都是网上有的姿势。

下一篇：
[GKCTF2021 babycat→](https://guokeya.github.io/post/EDdJOsBGk/)

Copyright ©
[Powered by Gridea](https://github.com/getgridea/gridea)

[▲](#)
