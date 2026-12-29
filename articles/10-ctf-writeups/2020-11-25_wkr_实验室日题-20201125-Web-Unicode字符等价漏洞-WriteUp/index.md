---
title: '[实验室日题][20201125][Web]Unicode字符等价漏洞 WriteUp'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/dayattack/376.html
published_at: '2020-11-25'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- Unicode字符等价漏洞
- Web
- WriteUp
- 日题
summary: WriteUp 这题刚开始一脸懵逼，似乎只有id为4的时候才有用，然后学长说价格只能单个字符，且大于1337，这下就更懵逼了。 之前碰到过php弱比较绕过数字大小比较的，但是这题限制了1字符，应该不是这种手法。 随便测试，发现输入空格
  提交时能够使页面报错，然…
license: 版权归原作者所有
content_hash: sha256:f783818712436f3ebbfb00e8df73183689252a229699b3ff2bc9a5e2582d1e54
---

> **原文标题**：[实验室日题][20201125][Web]Unicode字符等价漏洞 WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/dayattack/376.html>
> **发布日期**：2020-11-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## WriteUp

这题刚开始一脸懵逼，似乎只有id为`4`的时候才有用，然后学长说价格只能单个字符，且大于`1337`，这下就更懵逼了。

之前碰到过php弱比较绕过数字大小比较的，但是这题限制了1字符，应该不是这种手法。

随便测试，发现输入空格提交时能够使页面报错，然后顺着报错显示的部分代码找到了GitHub上的原题，查了一下这题的wp，知道了Unicode还有字符等价定义和数值化定义这种神奇的规范。

大致就是`unicodedata.numeric`函数能够转换字符为其本身等价的数值，比如说`①`、`一`、`1`、`¹`、`₁`、`㈠`、`⒈`、`⑴`、`ⅰ`、`Ⅰ`都可以当作数值`1`处理。（没具体测试，部分可能不行）

那么这题想要单个字符的数值化后大于`1337`，其实就挺好解了，比如`万`、`亿`、`兆`这种常用计量字符都可以当作payload（还有一堆特殊符号也都可以实现）。

## flag

> `flag{aha_Y0u_G0t_Th14_F1a9!}`
