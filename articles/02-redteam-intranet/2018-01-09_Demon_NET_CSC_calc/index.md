---
title: .NET_CSC_calc
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/NET-CS-calc.html
published_at: '2018-01-09'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- windows
- ATT&CK
- C2
summary: <https://docs.microsoft.com/zh-cn/dotnet/csharp/language-reference/compiler-options/command-line-building-with-csc-exe>
license: 版权归原作者所有
content_hash: sha256:9dc337218c8b522806e1bed90f8c51a9ce3cd3e6fb28bc205d633533326e10d4
---

> **原文标题**：.NET_CSC_calc
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/NET-CS-calc.html>
> **发布日期**：2018-01-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/74AECD274FD87CA84354DE01CC5BCFB5.jpg)

## 视频演示

```stylus
c:\Windows\Microsoft.NET\Framework\v4.0.30319\csc.exe demon.cs
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1515495219353.jpg)

```stylus
using System;
namespace HelloWorld
{
    class Program
    {
        static void Main(string[] args)
        {
         System.Diagnostics.Process.Start("calc.exe");
        }
    }
}
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1515495242360.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1515495313615.jpg)

<https://docs.microsoft.com/zh-cn/dotnet/csharp/language-reference/compiler-options/command-line-building-with-csc-exe>
