---
title: InfectPE
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/InfectPE.html
published_at: '2018-04-22'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- windows
- ATT&CK
summary: 依赖关系https://www.microsoft.com/en-us/download/details.aspx?id=53840 使用说明.\InfectPE.exe .\input.exe .\out.exe codeX代码被注入代码段，这种方法更隐蔽，但有时代码段中没有足够的空间。
  .\InfectPE.exe...
license: 版权归原作者所有
content_hash: sha256:334b9b051063cdbeec81416ba629eff6e02a411aa96128504b6caf35f2ea81b3
---

> **原文标题**：InfectPE
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/InfectPE.html>
> **发布日期**：2018-04-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 依赖关系

<https://www.microsoft.com/en-us/download/details.aspx?id=53840>

## 使用说明

.\InfectPE.exe .\input.exe .\out.exe code
X代码被注入代码段，这种方法更隐蔽，但有时代码段中没有足够的空间。

.\InfectPE.exe .\input.exe .\out.exe largest
X代码被注入到零个数最多的部分，使用这种方法可以注入更大的x代码。该方法修改了该部分的特征，并且更加可疑。

.\InfectPE.exe .\input.exe .\out.exe resize
展开代码段的大小并注入x代码。这种技术，就像“代码”一样，不太可疑，也可以注入更大的x代码。

.\InfectPE.exe .\input.exe .\out.exe new
创建一个新的部分并向其中注入x代码，该部分的硬编码名称是“.infect”

在补丁文件中，ASLR和NX被禁用，您可以分析VS项目的更多技术信息。

请不要使用打包或格式不正确的可执行文件。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/B6255317-B3BE-44A1-A454-00CF11F06358.png)

Github <https://github.com/secrary/InfectPE>
