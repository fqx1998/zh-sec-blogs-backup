---
title: XCTF攻防世界-Mobile_wp
author: purecall
blog_name: vct的演算纸
blog_url: https://purecall.github.io/
source_url: https://purecall.github.io/2019/02/17/XCTF%E6%94%BB%E9%98%B2%E4%B8%96%E7%95%8C-Mobile-wp
published_at: '2019-02-17'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- RE
summary: 新手练习app1JEB打开，但是点击变量不会像IDA一样跳转过去，只能慢慢找… 解密代码： 12345678>>> enc = "X<cP[?PHNB<P?aj">>> flag = "">>> for i in enc:...
  flag.append(chr(ord(i)^15))>>> for i i
license: 版权归原作者所有
content_hash: sha256:c8df2f386f2980bcb658fcb75aec7c142e9a3800ce4defe8a50fa2b206e1a786
---

> **原文标题**：XCTF攻防世界-Mobile_wp
> **作者 / 博客**：purecall（[vct的演算纸](https://purecall.github.io/)）
> **原文链接**：<https://purecall.github.io/2019/02/17/XCTF%E6%94%BB%E9%98%B2%E4%B8%96%E7%95%8C-Mobile-wp>
> **发布日期**：2019-02-17 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 新手练习

## app1

JEB打开，但是点击变量不会像IDA一样跳转过去，只能慢慢找…

![1](./images/01.webp)

解密代码：

```python
>>> enc = "X<cP[?PHNB<P?aj"
>>> flag = ""
>>> for i in enc:
...     flag.append(chr(ord(i)^15))
>>> for i in enc:
...     flag+=(chr(ord(i)^15))
>>> flag
'W3l_T0_GAM3_0ne'
```
