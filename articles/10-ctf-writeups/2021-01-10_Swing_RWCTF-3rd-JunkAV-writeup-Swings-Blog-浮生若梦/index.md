---
title: RWCTF-3rd JunkAV writeup // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/RWCTF-3rd-writeup.html
published_at: '2021-01-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Know it then hack it!
license: 版权归原作者所有
content_hash: sha256:d81cff536bb2c44c07b4169379f1b8de01e72a11980c4d07fca45d8eb110854a
---

> **原文标题**：RWCTF-3rd JunkAV writeup // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/RWCTF-3rd-writeup.html>
> **发布日期**：2021-01-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20210111

I made a challenge name [JunkAV](https://github.com/chaitin/Real-World-CTF-3rd-Challenge-Attachments/tree/main/JunkAV) for RWCTF 3rd . This is an oob write vulnerability caused by a upx processing PE program. Congratulations to CodeR00t and 217 who solved it during the game.
> Thank [@leommxj](https://twitter.com/leommxj) for contributing to this challenge

### Details

Vulnerability is in the PeFile::rebuildRelocs function of pefile.cpp in upx 3.96 .

[![](./images/01.webp)](https://sw-blog.oss-cn-hongkong.aliyuncs.com/img/20210111152651.png)

When calling the unoptimizeReloc function

[![](./images/02.webp)](https://sw-blog.oss-cn-hongkong.aliyuncs.com/img/20210111152714.png)

1. The size of the relocn can be controlled by the user, so the allocation size can be controlled.
2. The 1024-1033 guild will flip the data.
3. When the data is flipped later, the `jc` variable on line 1021 becomes controllable, and finally the oob write is completed on line 1023

### Exploit

- generated upx compressed program :

  ​ <http://bestwing.me/attachments/rwctf-3rd/JunkAV/gen_exploit_bin.py>
- ibuf_mod :

  ​ <http://bestwing.me/attachments/rwctf-3rd/JunkAV/ibuf_mod>
- IO script:

  ​ <http://bestwing.me/attachments/rwctf-3rd/JunkAV/exploit.py>

[![](./images/03.webp)](https://sw-blog.oss-cn-hongkong.aliyuncs.com/img/20210111155913.png)

### Reference

<https://landave.io/2020/11/bitdefender-upx-unpacking-featuring-ten-memory-corruptions/>

EOFCHECKSUM_OK
