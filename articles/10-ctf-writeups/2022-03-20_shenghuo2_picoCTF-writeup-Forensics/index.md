---
title: picoCTF writeup Forensics
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/93
published_at: '2022-03-20'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Hugo
- FixIt
- Writeup
summary: Enhance!是一个svg文件用cat打印 flag在文件尾 picoCTF{3nh4nc3d_6ae42bba} Lookey heretxt文件 打开搜索picoCTF即可 picoCTF{gr3p_15_@w3s0m3_c91a291d}
  Packets Primer流量包分析 翻一翻就有 picoCTF{p4...
license: 版权归原作者所有
content_hash: sha256:96dae0466dfcbaf7f523d5716029dcbb0988cad888c99e907a300c3bb756f9b2
---

> **原文标题**：picoCTF writeup Forensics
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/93>
> **发布日期**：2022-03-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

## Enhance!是一个svg文件

用cat打印 flag在文件尾

`picoCTF{3nh4nc3d_6ae42bba}`

## Lookey here

txt文件 打开搜索picoCTF即可

`picoCTF{gr3p_15_@w3s0m3_c91a291d}`

## Packets Primer

流量包分析

翻一翻就有

`picoCTF{p4ck37_5h4rk_2edd7e58}`

## Redaction gone wrong

一部分被涂黑的pdf

全选复制粘贴即可

`picoCTF{C4n_Y0u_S33_m3_fully}`

## Eavesdrop

流量包分析

分析tcp流能得到一段对话

```
Hey, how do you decrypt this file again?
You're serious?
Yeah, I'm serious
*sigh* openssl des3 -d -salt -in file.des3 -out file.txt -k supersecretpassword123
Ok, great, thanks.
Let's use Discord next time, it's more secure.
C'mon, no one knows we use this program like this!
Whatever.
Hey.
Yeah?
Could you transfer the file to me again?
Oh great. Ok, over 9002?
Yeah, listening.
Sent it
Got it.
You're unbelievable
```

根据对话将9002端口传输的salt开头的数据保存为文件

然后在linux里面用openssl解出来文件

`picoCTF{nc_73115_411_91361db5}`

## St3g0

一个png 用zsteg一扫就出了

`picoCTF{7h3r3_15_n0_5p00n_4706df81}`
