---
title: Real World CTF 5th writeup // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/RWCTF-5th-Writeup.html
published_at: '2023-05-16'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Know it then hack it!
license: 版权归原作者所有
content_hash: sha256:6b03a8479885a2f0cca8becb65a1866925cfc6ff39df35102806ceebf31c2fba
---

> **原文标题**：Real World CTF 5th writeup // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/RWCTF-5th-Writeup.html>
> **发布日期**：2023-05-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20230517

TL;DR

这次 RWCTF 比赛我一共出了两个题: 「Printer2」 和 「Hardened Redis」。至于为什么今天才在博客更新这个Writeup一个原因就是 Pritner2 相关的漏洞今天终于发布了正式补丁。

## Printer2

这是 `OpenPrinting` 项目中 `cups-filters` 模块下的 Backend Error Handler（简称 beh）存在的漏洞。这里是关于 [beh](https://wiki.linuxfoundation.org/openprinting/database/backenderrorhandler) 的介绍

漏洞点位于 [cups-filters/backed/beh.c#L288](https://github.com/OpenPrinting/cups-filters/blob/5c9498a57d3b331d9b1aa59df206b26a9510f335/backend/beh.c#L288)

```c
 // (context: argv = beh <job-id> <user> <title> <copies> <options> [file])
  snprintf(cmdline, sizeof(cmdline),
  "%s/backend/%s '%s' '%s' '%s' '%s' '%s' %s",
  cups_serverbin, scheme, argv[1], argv[2], argv[3],
        ...
  (argc == 6 ? "1" : argv[4]),
  argv[5], filename);
        ...
retval = system(cmdline) >> 8;
```

可以看到这里有一个明显的命令注入， 当用户控制 user 或者 title 字段的时候可以造成任意命令执行。更详细的细节可以看我提交给官方的报告：

[report a command inject Vulnerabilities in cups-filters](https://github.com/OpenPrinting/cups-filters/security/advisories/GHSA-gpxc-v2m8-fr3x)

## Hardened Redis

这是题目考点是在较高版本的情况下在有访问 `Redis` 的情况下如何获取 `Redis` 所在系统 shell 权限。 在高版本的 Redis 已经不能使用主从复制来获取 shell了（印象中），另外我也禁用了一些 `Redis` 的方法。 但是由于对 Redis 的熟知程度不够， 其次也是去年参加 CTF 少了， 被 [2022 Spring GoN Open Qual CTF](https://hackmd.io/@Xion/goq_22s_authors_writeup) 的一个 `Redis` 题的解法非预期了。

下次有机会可以和大家详细分享下这个解法。

这里接着讲我的预期解法，讲到 `Redis` ， 如果大家有印象，应该会想到 `CVE-2022-0543` 。 当时这个漏洞影响了 Debian 系列的 Linux 发行版系统的包管理器所安装的 `Redis` 。因为 Debian 系列由于打包问题，Redis在Lua解析器初始化后，package变量没有被正确清除，导致攻击者可以利用它来进行Lua沙箱逃逸，从而执行任意系统命令。

这个时候我们注意到了这 Debian 系列用的 `Redis` （即使用 apt 安装 ) 所使用的 lua 解析器是 lua 5.1 ， 而且是存在一个 2015 年漏洞的 lua 解析器，虽然这个漏洞在 2015 年就被 [`Redis`官方修复了](https://github.com/redis/redis/commit/49efe300af258e83f377cd8142d2c67d66fc2e3a)， 但是 lua 5.1 解析器并没有修复。

`apt` 命令安装的redis使用的是单独的 liblua5.1.so.0

[![image-20230524155200264](./images/01.webp)](https://sw-blog.oss-cn-hongkong.aliyuncs.com/img/2023-05-24-b443c11f82ebe41d313bbaf1c058f8b8-87e7f8.png "image-20230524155200264")

2015 年这个漏洞是 `CVE-2015-4335`， 另外 HN 评论区当时也提到了这个问题，

[![](./images/02.webp)](https://sw-blog.oss-cn-hongkong.aliyuncs.com/img/2023-05-18-7d5da9fdabc3b657f586d9f14af353b8-7a3f85.png)

[I think this is still ‘broken’ because Redis have applied custom patches to the )](https://news.ycombinator.com/item?id=30617641)

虽然当时我也给 ubuntu 和 Debian 发了邮件提醒了这件事，但是他们的回复看起来是不是很想单独修复。

[![image-20230518002900794](./images/03.webp)](https://sw-blog.oss-cn-hongkong.aliyuncs.com/img/2023-05-18-e8eca39e1e8091cb3cd4123d47d5736a-1bc0a2.png "image-20230518002900794")

进一步的漏洞利用与分析可以参考我 chu 师父 的博客， [Redis CVE-2015-4335分析](https://mp.weixin.qq.com/s/JxZC5pqi92xEOUT3BKdyWg) ， 我就不赘述了。 没想到隔了这么久还是依然能受到 chu 师父的照顾。

## Reference link

[cups-filters/backed/beh.c#L288](https://github.com/OpenPrinting/cups-filters/blob/5c9498a57d3b331d9b1aa59df206b26a9510f335/backend/beh.c#L288)

[report a command inject Vulnerabilities in cups-filters](https://github.com/OpenPrinting/cups-filters/security/advisories/GHSA-gpxc-v2m8-fr3x)

[2022 Spring GoN Open Qual CTF](https://hackmd.io/@Xion/goq_22s_authors_writeup)

[I think this is still ‘broken’ because Redis have applied custom patches to the … | Hacker News (ycombinator.com)](https://news.ycombinator.com/item?id=30617641)

[disable loading lua bytecode](https://github.com/redis/redis/commit/49efe300af258e83f377cd8142d2c67d66fc2e3a)

[Redis CVE-2015-4335分析](https://mp.weixin.qq.com/s/JxZC5pqi92xEOUT3BKdyWg)

EOFCHECKSUM_OK
