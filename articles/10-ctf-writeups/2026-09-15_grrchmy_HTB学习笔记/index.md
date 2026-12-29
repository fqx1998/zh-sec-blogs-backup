---
title: HTB学习笔记
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/09/15/htb-xue-xi-bi-ji
published_at: '2026-09-15'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: HTB学习笔记 漏洞研究与分析 信息收集 (Information Gather…
license: 版权归原作者所有
content_hash: sha256:4046dda6e6a7f33113791896a5e0fc80c17f98ec50769685f5c2304a03803159
---

> **原文标题**：HTB学习笔记
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/09/15/htb-xue-xi-bi-ji>
> **发布日期**：2026-09-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年9月15日2026年9月15日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# HTB学习笔记

## 漏洞研究与分析

`信息收集` (Information Gathering) 和 `漏洞研究` (Vulnerability Research) 可以被视为描述性分析的一部分。在这一步，我们识别正在调查的各个网络或系统组件。在 `漏洞研究` 中，我们寻找已发现和报告的已知漏洞、exploit 和安全漏洞。因此，如果我们通过信息收集识别了某个服务或应用程序的版本，并找到了一个对应的 [通用漏洞披露 (Common Vulnerabilities and Exposures, CVE)](https://www.cve.org/ResourcesSupport/FAQs)，那么这个漏洞很可能仍然存在。

我们可以使用许多不同的来源来查找每个组件的漏洞披露信息。这些来源包括但不限于：

|  |  |  |
| --- | --- | --- |
| [CVEdetails](https://www.cvedetails.com/) | [Exploit DB](https://www.exploit-db.com/) | [Vulners](https://vulners.com/) |
| [Packet Storm Security](https://packetstormsecurity.com/) | [NIST](https://nvd.nist.gov/vuln/search?execution=e2s1) |  |

这里就用到了 `诊断性分析` (Diagnostic Analysis) 和 `预测性分析` (Predictive Analysis)。一旦我们找到了像这样的已发布漏洞，我们就可以对其进行诊断，以确定导致或已经导致该漏洞的原因。在这里，我们必须尽可能地理解 `概念验证` (Proof-Of-Concept, `POC`) 代码或应用程序/服务本身的功能，因为管理员的许多手动配置都需要对 POC 进行一些定制。每个 POC 都是针对特定情况量身定制的，在大多数情况下，我们也需要根据我们的情况对其进行调整。

[HTB学习笔记](https://grrchmy.cn/2026/09/15/htb-xue-xi-bi-ji/)
<https://grrchmy.cn/2026/09/15/htb-xue-xi-bi-ji/>

作者
:   清屿

发布于
:   2026年9月15日

更新于
:   2026年9月15日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#HTB](https://grrchmy.cn/tag/htb/)
