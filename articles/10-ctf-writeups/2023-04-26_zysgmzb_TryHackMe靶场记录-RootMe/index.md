---
title: TryHackMe靶场记录–RootMe
author: zysgmzb
blog_name: zysgmzb's BLOG - zys的小站
blog_url: https://zysgmzb.club/
source_url: https://zysgmzb.club/index.php/archives/194
published_at: '2023-04-26'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 学习文章
summary: RootMe Task2 Scan the machine, how many ports are open? 2 What version of Apach
license: 版权归原作者所有
content_hash: sha256:d25a556f4953a69ccfc63c35730ddfbbcb0dfae4d30a84108e1c3872cf9d5dc2
---

> **原文标题**：TryHackMe靶场记录–RootMe
> **作者 / 博客**：zysgmzb（[zysgmzb's BLOG - zys的小站](https://zysgmzb.club/)）
> **原文链接**：<https://zysgmzb.club/index.php/archives/194>
> **发布日期**：2023-04-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# RootMe

## Task2

Scan the machine, how many ports are open?

![](./images/01.webp)

```
2
```

What version of Apache is running?

```
2.4.29
```

What service is running on port 22?

```
ssh
```

Find directories on the web server using the GoBuster tool.

![](./images/02.webp)

What is the hidden directory?

```
/panel/
```

## Task3

user.txt

Apache2.4.29版本有个文件解析的洞，直接传一个一句话，文件名为xxx.php.\就连上了

![](./images/03.webp)

```
THM{y0u_g0t_a_sh3ll}
```

## Task4

Search for files with SUID permission, which file is weird?

![](./images/04.webp)

一眼丁真

```
/usr/bin/python
```

Find a form to escalate your privileges.

root.txt

<https://gtfobins.github.io/#这里面找个python的suid提权>

本来使用的蚁剑，后来发现蚁剑的shell多少有点问题，又换了弹shell

反弹shell的php脚本 --> <https://github.com/pentestmonkey/php-reverse-shell/blob/master/php-reverse-shell.php>

![](./images/05.webp)

```
THM{pr1v1l3g3_3sc4l4t10n}
```

> md，忍不了了，网络质量太差了，之后再去看看春秋云境吧
