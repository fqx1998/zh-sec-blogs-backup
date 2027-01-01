---
title: 从虎符线下CTF深入反序列化利用→
author: kveln
blog_name: guokeya.github.io
blog_url: https://guokeya.github.io/
source_url: https://guokeya.github.io/post/5IcFhBKyk
published_at: '2021-05-09'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- CTF
- Web安全
summary: 津门杯GoOSS 题解
license: 版权归原作者所有
content_hash: sha256:c804c107108381412a0fd8172e2d3f705f2da03462d28df54aaa418c92f09030
---

> **原文标题**：从虎符线下CTF深入反序列化利用→
> **作者 / 博客**：kveln（[guokeya.github.io](https://guokeya.github.io/)）
> **原文链接**：<https://guokeya.github.io/post/5IcFhBKyk>
> **发布日期**：2021-05-09 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

题目给了附件。goland直接本地跑

看源码。
index.php。服务在80端口，并且file=/flag时就能读到flag。
再看go的vul路由时一个必须以`http://127.0.0.1:1234/`开头的ssrf

![](./images/01.webp)

但是 client.Get会遵循302跳转。并且Client.Get的net/http库。之前爆出过一个CRLF的洞
那么这题就是个SSRF。并且源码中存在302
首先测了下CRLF。发现漏洞存在

![](./images/02.webp)

但是从这。一直测了几个小时。。死活绕不过Port的限制

最后无奈。换302思路做题
测了很久。

```
http://127.0.0.1:1234//a/../.

HTTP/1.1 302 Found
Content-Type: text/html; charset=utf-8
Location: //a/.././
Date: Sun, 09 May 2021 07:50:27 GMT
Content-Length: 32

<a href="//a/.././">Found</a>.
```

这里Location可以控制为//
而//就是省略HTTP协议的写法。至此。我们可以直接控制Host到VPS。然后VPS搭个302。变成SSRF->302->302->80 getflag

![](./images/03.webp)

下一篇：
[从虎符线下CTF深入反序列化利用→](https://guokeya.github.io/post/uxwHLckwx/)

Copyright ©
[Powered by Gridea](https://github.com/getgridea/gridea)

[▲](#)
