---
title: PDF加密解密
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/13/PDF%E5%8A%A0%E5%AF%86%E8%A7%A3%E5%AF%86
published_at: '2024-01-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 渗透测试
summary: 'PDF加密解密给文件添加密码： 1pdftk kali.pdf output out.pdf user_pw 666666 #kali.pdf加密为out.pdf 密码为666666 暴力破解： 1pdfcrack -f out.pdf
  -n 6 -m 8 -c 0123456789 #-f要破解的文件 -n最短多少字...'
license: 版权归原作者所有
content_hash: sha256:0aad230d000262168e7332cbc8d68272b846cbd0b0158de5cc0193da5e03bdb3
---

> **原文标题**：PDF加密解密
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/13/PDF%E5%8A%A0%E5%AF%86%E8%A7%A3%E5%AF%86>
> **发布日期**：2024-01-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

给文件添加密码：

```bash
pdftk kali.pdf output out.pdf user_pw 666666 #kali.pdf加密为out.pdf 密码为666666
```

暴力破解：

```bash
pdfcrack -f out.pdf -n 6 -m 8 -c 0123456789 #-f要破解的文件 -n最短多少字符 -m 最长多少字符 -c使用的字符集
```

支持字典：

```bash
pdfcrack -f out.pdf -w pass.txt
```
