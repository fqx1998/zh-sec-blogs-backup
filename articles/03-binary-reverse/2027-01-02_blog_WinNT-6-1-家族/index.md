---
title: WinNT 6.1 家族
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/list/sort/MSNT-v6dot1-Family/1
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: （转载自无忧论坛）对比 Windows 7 2020 年 1 月月度汇总 KB4534310 与 2026 年 1 月月度汇总 KB5073695，整理出一批已被后者完整取代的历史更新，涵盖安全更新、非安全性热修复、驱动组件及系统功能更新等。
  文章重点记录了部分较为隐蔽、容易在系统整合或精简过程中遗漏的补丁，尤其包括...
license: 版权归原作者所有
content_hash: sha256:231410056081097ef28d127ff80da4cda90ad7624fa43165a5a7d5db39ae54b6
---

> **原文标题**：WinNT 6.1 家族
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/list/sort/MSNT-v6dot1-Family/1>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

（转载自无忧论坛）对比 Windows 7 2020 年 1 月月度汇总 KB4534310 与 2026 年 1 月月度汇总 KB5073695，整理出一批已被后者完整取代的历史更新，涵盖安全更新、非安全性热修复、驱动组件及系统功能更新等。
文章重点记录了部分较为隐蔽、容易在系统整合或精简过程中遗漏的补丁，尤其包括 NVMe 支持相关的 KB3087873、图形及系统组件更新，以及 AD LDS、Tablet PC、RDP、USB 存储等组件的历史更新，并结合实际文件替换与整合经验给出处理建议。
此外，针对 AD LDS 及 KB2918833 等特殊情况，本文进一步说明其被后续汇总更新取代后的文件处理方式，为 Windows 7 离线更新整合、系统封装及旧补丁清理提供参考。

[#SysOps-&-Maintenance](/post/list/tag/6730ce709a520efc41dc76ea/1)
