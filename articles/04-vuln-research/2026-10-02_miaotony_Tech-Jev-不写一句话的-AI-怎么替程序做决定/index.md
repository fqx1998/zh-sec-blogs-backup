---
title: Tech | Jev：不写一句话的 AI，怎么替程序做决定？
author: miaotony
blog_name: MiaoTony's小窝
blog_url: https://miaotony.xyz/
source_url: https://miaotony.xyz/2026/10/03/Tech_Jev
published_at: '2026-10-02'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- Tech
- Jev：不写一句话的 AI
- 怎么替程序做决定？
- MiaoTony
- blog
summary: 从客服工单到浏览器操作，很多 AI 任务最终只需要一个选择。本文结合 5 分钟 4K 视频，拆解 Jev 的 Choice、Score、Noul、概率与校准，以及 Awesome Jev 里的真实应用和工程限制。
license: 版权归原作者所有
content_hash: sha256:4ecb40acb91f4dfa3562f0906f1c039c6e98802c76b3728c61a8e5edb41cdf0f
---

> **原文标题**：Tech | Jev：不写一句话的 AI，怎么替程序做决定？
> **作者 / 博客**：miaotony（[MiaoTony's小窝](https://miaotony.xyz/)）
> **原文链接**：<https://miaotony.xyz/2026/10/03/Tech_Jev>
> **发布日期**：2026-10-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026 年 10 月 21 日，#PHP 8.5.12 等版本紧急修复两个 CVSS 9.2 的未认证 RCE。本文从当晚半个互联网的停服现场说起，拆解 CVE-2026-109618 / 109619 的三条利用路径、可复用攻击原语，以及 9bie 在官方默认配置上跑通的纯 HTTP 武器化链，兼谈修复与检测。

2026-10-22

[Security](/categories/Security/)
