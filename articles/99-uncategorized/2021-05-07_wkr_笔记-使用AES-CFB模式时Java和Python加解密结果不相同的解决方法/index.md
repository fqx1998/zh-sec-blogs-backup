---
title: '[笔记]使用AES/CFB模式时Java和Python加解密结果不相同的解决方法'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/514.html
published_at: '2021-05-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 学习
- 笔记
summary: 解决方法 以Java为标准，对Python进行改造 增加segment_size=128 AES.new(key=key, mode=AES.MODE_CFB, iv=iv, segment_size=128) 以Python为标准，对Java进行改造
  使用CFB8 Cipher.getInstance("AES/CF...
license: 版权归原作者所有
content_hash: sha256:6fb1a08216c94d383293a2f4d43d9f903964c8379d39de413f44321575680800
---

> **原文标题**：[笔记]使用AES/CFB模式时Java和Python加解密结果不相同的解决方法
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/514.html>
> **发布日期**：2021-05-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 解决方法

1. 以Java为标准，对Python进行改造
   增加`segment_size=128`

   ```python
   AES.new(key=key, mode=AES.MODE_CFB, iv=iv, segment_size=128)
   ```
2. 以Python为标准，对Java进行改造
   使用`CFB8`

   ```java
   Cipher.getInstance("AES/CFB8/NoPadding");
   ```

## 详细解释

见采纳答案：[Encrypt in python and decrypt in Java with AES-CFB - Stack Overflow](https://stackoverflow.com/questions/40004858/encrypt-in-python-and-decrypt-in-java-with-aes-cfb "Encrypt in python and decrypt in Java with AES-CFB - Stack Overflow")
