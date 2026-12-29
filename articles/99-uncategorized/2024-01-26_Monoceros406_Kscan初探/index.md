---
title: Kscan初探
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/26/Kscan%E5%88%9D%E6%8E%A2
published_at: '2024-01-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 渗透测试
summary: Kscan初探端口扫描： 1kscan -t 192.168.217.1/24 存活网段探测： 1kscan --spy FOFA检索： 1kscan -f 'title="后台管理"' --fofa-size 15 暴力破解：
  1kscan -t 127.0.0.1 --hydra CDN识别： 1kscan -t...
license: 版权归原作者所有
content_hash: sha256:776eae45f7a30a540ca63ae2259119f525b085e4237ef4e18c6deb06f9574992
---

> **原文标题**：Kscan初探
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/26/Kscan%E5%88%9D%E6%8E%A2>
> **发布日期**：2024-01-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

端口扫描：

```bash
kscan -t 192.168.217.1/24
```

存活网段探测：

```bash
kscan --spy
```

FOFA检索：

```bash
kscan -f 'title="后台管理"' --fofa-size 15
```

暴力破解：

```bash
kscan -t 127.0.0.1 --hydra
```

CDN识别：

```bash
kscan -t www.iywaobt.cn
```
