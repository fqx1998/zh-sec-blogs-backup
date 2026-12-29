---
title: Web入门-类实战
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/03/17/Web%E5%85%A5%E9%97%A8-%E7%B1%BB%E5%AE%9E%E6%88%98
published_at: '2024-03-17'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web
summary: Web入门-类实战基础知识做题[GKCTF 2021]easycms扫网站发现admin.php后台，尝试弱口令admin/12345成功。 来到设计->导出主题->保存，开始下载一个压缩包，复制下载连接发现Base64编码部分为本地路径，尝试将“/flag”编码后加入URL。
  1node4.anna.nssctf.c...
license: 版权归原作者所有
content_hash: sha256:1b346775dc452194cadb5827f4b0c6706fd0c31f761a3e61223ef586cee904ba
---

> **原文标题**：Web入门-类实战
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/03/17/Web%E5%85%A5%E9%97%A8-%E7%B1%BB%E5%AE%9E%E6%88%98>
> **发布日期**：2024-03-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 基础知识

## 做题

### [GKCTF 2021]easycms

扫网站发现admin.php后台，尝试弱口令admin/12345成功。

来到设计->导出主题->保存，开始下载一个压缩包，复制下载连接发现Base64编码部分为本地路径，尝试将“/flag”编码后加入URL。

```
node4.anna.nssctf.cn:28980/admin.php?m=ui&f=downloadtheme&theme=L2ZsYWc=
```

成功下载。
