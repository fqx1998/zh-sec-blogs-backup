---
title: Python-segno
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/15/Python-segno
published_at: '2023-10-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Python
summary: Python-segno安装12pip install segnopip install qrcode-artistic 基本使用123456789101112import segnoqr_code_message='...'qr=segno.make(qr_code_message)qr.save('*.png',s...
license: 版权归原作者所有
content_hash: sha256:a7d38f631c4583e964b7b49d291918f76d8d420460791177e85c7a437f978c9e
---

> **原文标题**：Python-segno
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/15/Python-segno>
> **发布日期**：2023-10-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 安装

```bash
pip install segno
pip install qrcode-artistic
```

## 基本使用

```python
import segno
qr_code_message='...'
qr=segno.make(qr_code_message)
qr.save('*.png',scale=10)
"""
    可选参数：
        border 边框大小
        dark 深色部分颜色
        light 浅色部分颜色
        finder_dark finder部分颜色
"""
qr.save('*.png',dark='red',light='#562396',scale=10,border=10,finder_dark='yellow')
```

## 背景图像上创建

```python
qrcode=segno.make('...',error='h')
qrcode.to_artistic(background='*.gif',target='*.gif',scale=8)
```
