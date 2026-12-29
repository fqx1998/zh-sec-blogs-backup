---
title: wmic妙用
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/wmic.html
published_at: '2018-05-29'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- windows
- ATT&CK
summary: 12wmic process call create “calc.exe”wmic process where name=”calc.exe” call terminate https://www.andreafortuna.org/dfir/windows-command-line-cheatsheet-part-2...
license: 版权归原作者所有
content_hash: sha256:446a3694e85c6f2c14dbc3a6d3ae207846bb6593ae5db0f29263d64ba62f3f8f
---

> **原文标题**：wmic妙用
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/wmic.html>
> **发布日期**：2018-05-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```sql
wmic process call create “calc.exe”
wmic process where name=”calc.exe” call terminate
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/0FDF0B66760E3CA08B8AD7E8E1AC0B34.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/D004AFD6EDAA82D40E564022D034B7E0.jpg)

<https://www.andreafortuna.org/dfir/windows-command-line-cheatsheet-part-2-wmic/>
