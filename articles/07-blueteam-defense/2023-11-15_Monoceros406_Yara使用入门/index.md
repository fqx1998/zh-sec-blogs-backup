---
title: Yara使用入门
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/11/15/Yara%E4%BD%BF%E7%94%A8%E5%85%A5%E9%97%A8
published_at: '2023-11-15'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- 恶意代码
summary: Yara使用入门安装Github上下载yara和yara-rules，放在同一目录下，配置环境变量。 index.yar引用了所有规则，使用时例如： 1yara index.yar 1.php 常用参数： -w关闭警告信息，-m设置输出meta信息，-s设置输出匹配字符串，-g设置输入标签信息。
  1yara -w -m...
license: 版权归原作者所有
content_hash: sha256:f2d148a1459e8810cbfb47e74c9b1ab018ce7008f2bb9c33fe4d70778102e6a5
---

> **原文标题**：Yara使用入门
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/11/15/Yara%E4%BD%BF%E7%94%A8%E5%85%A5%E9%97%A8>
> **发布日期**：2023-11-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 安装

Github上下载yara和yara-rules，放在同一目录下，配置环境变量。

index.yar引用了所有规则，使用时例如：

```bash
yara index.yar 1.php
```

常用参数：

-w关闭警告信息，-m设置输出meta信息，-s设置输出匹配字符串，-g设置输入标签信息。

```bash
yara -w -msg index.yar *.*
```
