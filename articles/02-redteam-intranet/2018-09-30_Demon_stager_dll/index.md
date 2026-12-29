---
title: stager_dll
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/stager-dll.html
published_at: '2018-09-30'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- windows
- ATT&CK
- C2
summary: 感谢群友WBGlIl的帮助 <https://github.com/phackt/stager.dll>
license: 版权归原作者所有
content_hash: sha256:38aa30a270b8581e565c6a8b9eddf253c231cfbc379e6f5a4f19b8204809f987
---

> **原文标题**：stager_dll
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/stager-dll.html>
> **发布日期**：2018-09-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/IMG_20181001_021846.jpg)

## 视频演示：

感谢群友WBGlIl的帮助

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/DC814A0D08E615E520600828011FAA23.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1538332573224.jpg)

```bat
@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2017\Community\Common7\Tools\VsDevCmd.bat"
cl /LD /MT /EHa stager.cpp aes.cpp
```

<https://github.com/phackt/stager.dll>

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1538332708687.jpg)
