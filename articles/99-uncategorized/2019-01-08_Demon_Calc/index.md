---
title: Calc
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/calc.html
published_at: '2019-01-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- windows
- ATT&CK
summary: ''
license: 版权归原作者所有
content_hash: sha256:3545292c522c76e1b3e2e56d1e9062e6adf9b4eb3bf2dba97f3d7e22c0675a65
---

> **原文标题**：Calc
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/calc.html>
> **发布日期**：2019-01-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/IMG_20190108_135030.jpg)

```stylus
C:\>powershell C:\??*?\*3?\c?lc.?x? calc
C:\>powershell C:\*\*2\n??e*d.* notepad
C:\>powershell C:\*\*2\t?s*r.* taskmgr
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1546926283868.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/3A6F8188505CC4F70FD853497A78F883.jpg)

```stylus
doskey /exename=cmd.exe dir=calc.exe
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1546927004106.jpg)

```stylus
$cmd = "start-process calc"
Invoke-Expression $cmd
$cmd | iex
iex $cmd
.'iex' $cmd
$t = [scriptblock]::Create($cmd)
$t.Invoke()
$t.InvokeReturnAsIs(@())
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1546927137211.jpg)
