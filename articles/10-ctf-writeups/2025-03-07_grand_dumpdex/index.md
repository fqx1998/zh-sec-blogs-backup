---
title: dumpdex
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/03/08/dumpdex
published_at: '2025-03-07'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: dumpdexxyctf的trustme 加壳 使用frida-dexdump实现脱壳 1frida-dexdump -U -f com.swdd.trustme
license: 版权归原作者所有
content_hash: sha256:7ab774ddc0ad7bd1c4119fea41d17fda2c6304f3bcf595653841c2464a05ed83
---

> **原文标题**：dumpdex
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/03/08/dumpdex>
> **发布日期**：2025-03-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-03-082025-03-15

# dumpdex

xyctf的trustme

![image-20250301145606408](./images/01.webp)

加壳

使用frida-dexdump实现脱壳

```
frida-dexdump -U -f com.swdd.trustme
```

![image-20250301151729039](./images/02.webp)
