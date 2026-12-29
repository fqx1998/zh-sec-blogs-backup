---
title: RSA中的个人奇思妙想
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2023/03/rsa-thoughts
published_at: '2023-03-04'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Fun
- math
- crypto
summary: 公钥加密就私钥解密 私钥加密就公钥解密
license: 版权归原作者所有
content_hash: sha256:9881f2fb165e85e7db2b4ae5018a261aaa736d16d6e037f267cadda13d98d412
---

> **原文标题**：RSA中的个人奇思妙想
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2023/03/rsa-thoughts>
> **发布日期**：2023-03-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

March 4, 2023

[#Fun](/tags/Fun/)
[#math](/tags/math/)
[#crypto](/tags/crypto/)

1 min read

目录

## 公钥加密就私钥解密 私钥加密就公钥解密

![](./images/01.webp)

使用蛋老师的视频中的数据测试一下（取最后一个字母的加密后的值方便计算）

![](./images/02.webp)

![](./images/03.webp)

可以看到标题是正确的
原因很简单，我们知道RSA在生成ed时，ed互为乘法逆元

[#Fun](/tags/Fun/)
[#math](/tags/math/)
[#crypto](/tags/crypto/)

### Similar articles:

- [Diffie-Hellman](/2023/02/diffie-hellman/)
- [VNctf2023 Crypto方向赛题复现](/2023/02/vnctf2023-crypto/)
- [Coppersmith -- 相关消息攻击](/2023/02/copper/)
- [LLL格基约化算法](/2023/02/lll/)
- [密码学的数学基础](/2023/02/crypto-math-basic/)
