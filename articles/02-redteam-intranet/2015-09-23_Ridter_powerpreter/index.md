---
title: powerpreter
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/powerpreter.html
published_at: '2015-09-23'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Powershell
summary: powerpreter下载：1PS F:\powerpreter> (new-object System.Net.WebClient).DownloadFile("https://raw.githubusercontent.com/samratashok/nishang/master/powerpreter/Power...
license: 版权归原作者所有
content_hash: sha256:189095c3cdb2a23cb065630cf836c4d5201c5d0fcb650b88ca15c391b330a822
---

> **原文标题**：powerpreter
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/powerpreter.html>
> **发布日期**：2015-09-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

下载：

```stylus
PS F:\powerpreter> (new-object System.Net.WebClient).DownloadFile("https://raw.githubusercontent.com/samratashok/nishang/master/powerpreter/Powerpreter.psm1","powerpreter.psm1")
```

加载：

```coq
PS F:\powerpreter> Import-Module .\powerpreter.psm1
```

列出导入的模块中的方法：

```mathematica
PS F:\powerpreter> Get-Command -Module powerpreter
```

查看模块帮助信息

```sql
help Check-VM -full
```
