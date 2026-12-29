---
title: TAMUctf 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/TAMUctf2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 'TAMUctf 2025 Forensics writeup: Exploiting ZipCrypto Deflate via known-plaintext attack on .git/HEAD, using bkcrack
  to recover keys and decrypt the archive for...'
license: 版权归原作者所有
content_hash: sha256:18af919e8afe70a12c844421c2df56acafc6d221d80b0c47903b124845d04397
---

> **原文标题**：TAMUctf 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/TAMUctf2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[TAMUctf](https://tamuctf.com/)
>
> 比赛时间：29 Mar 2025 06:00 CST - 31 Mar 2025 06:00 CST

# Start here!

## Howdy World

### Challenge

> Howdy World
>
> Welcome to TAMUctf 2025!
>
> Please enter the flag from [tamuctf.com](https://tamuctf.com/) to prove that you are a real person :)
>
> The flag format is `gigem{.*}` unless otherwise specified

### Solution

签到题

flag

```
🚩gigem{welcome!}
```

---

# Forensics

## Deflated

### Challenge

> Deflated
>
> Author: `flocto`
>
> I heard ZipCrypto Store has a vulnerability, so I’ve used ZipCrypto Deflate instead. Can you still get the flag?
>
> Notes
>
> - Flag matches regex `gigem{[A-Z0-9_]+}`.
> - Do not try to brute force the password. It is not in any password list.
>
> [deflated.tar.gz](https://ctfd.tamuctf.com/files/ed85d401641e07f057a7bf28f033bb18/deflated.tar.gz?token=eyJ1c2VyX2lkIjoyMzQsInRlYW1faWQiOjEyNSwiZmlsZV9pZCI6MzJ9.Z-lyeA.Is2LnHT6aQbQt3OIjdSEO7Rlp7o)

### Solution

附件是一个经过加密的压缩包

题目说不要爆破，但试了一下也不是伪加密，此时打开压缩包发现里面有一个`.git`目录

`.git`目录内有部分内容是有固定格式的，这就意味着有极大概率是知道部分明文的内容的，再加上压缩包用的是`ZipCrypto Deflate`，这一切线索都指向了明文攻击

![TAMUctf2025-1](./images/01.webp)

在 Git 中，`.git/HEAD` 文件通常存储当前所在的分支（或直接指向某个 commit）

默认情况下，它的内容格式如下

text

```
1ref: refs/heads/<branch-name>
```

因此先从`.git/HEAD`入手，构造一个明文文件`plain.txt`（至于为什么是main，是因为现在大多默认分支都是main，我一试就成功了）

text

```
1ref: refs/heads/main
```

然后利用bkcrack进行明文攻击获取密钥

bash

```bash
1bkcrack -C encrypted.zip -c .git/HEAD -p plain.txt -o 0
```

输出如下

text

```
1bkcrack 1.7.1 - 2024-12-21
2[00:21:03] Z reduction using 13 bytes of known plaintext
3100.0 % (13 / 13)
4[00:21:03] Attack on 535195 Z values at index 6
5Keys: f2635bca a91bec3a ec81bdf9
69.0 % (48070 / 535195)
7Found a solution. Stopping.
8You may resume the attack with the option: --continue-attack 48070
9[00:22:37] Keys
10f2635bca a91bec3a ec81bdf9
```

然后利用密钥`f2635bca a91bec3a ec81bdf9`可以生成一个无密码的新 ZIP 文件

text

```
1bkcrack -C encrypted.zip -k f2635bca a91bec3a ec81bdf9 -D decrypted.zip
```

输出如下

text

```
1bkcrack 1.7.1 - 2024-12-21
2[00:48:04] Writing decrypted archive decrypted.zip
3100.0 % (16 / 16)
```

解压之后用VSCode打开，在`源代码管理`能找到一条commit记录

![TAMUctf2025-2](./images/02.webp)

把它签出得到之前提交的代码，运行一下就能看到flag了

![TAMUctf2025-3](./images/03.webp)

flag

```
🚩gigem{DONT_FEEL_2_DEFLATED}
```
