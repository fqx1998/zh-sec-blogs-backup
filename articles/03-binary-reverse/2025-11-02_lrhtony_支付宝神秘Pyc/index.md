---
title: 支付宝神秘Pyc
author: lrhtony
blog_name: lrhtony 的小站
blog_url: https://lrhtony.cn/
source_url: https://lrhtony.cn/2025/11/02/Alipay-bot-detect
published_at: '2025-11-02'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向
- 风控
summary: lrhtony的小站，记录一些技术和生活
license: 版权归原作者所有
content_hash: sha256:f4db5f7ea31511f1c81680b5ff79838259f62e176728740b28c9c78ccebeafb0
---

> **原文标题**：支付宝神秘Pyc
> **作者 / 博客**：lrhtony（[lrhtony 的小站](https://lrhtony.cn/)）
> **原文链接**：<https://lrhtony.cn/2025/11/02/Alipay-bot-detect>
> **发布日期**：2025-11-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![支付宝神秘Pyc](./images/01.webp)

2025年11月03日
145 字
大概 1 分钟

发现自己研究用的Pixel 6的支付宝Android文件目录下有一些神秘pyc文件还有xnn模型，明文可以看到有些点击检测的文字以及一些内网地址，遂全部提取。发现用的是Python2.7，使用uncompyle6就能全部反编译。文件编译的日期跨度挺大，2022年到2025.10的都有。

用的好像是内部的maipython库，里面有一些信息收集上报还有设备风控姿态识别的代码。xnn模型好像是内部代码库所以也测试不了

![image-20251110225358105](./images/02.webp)
