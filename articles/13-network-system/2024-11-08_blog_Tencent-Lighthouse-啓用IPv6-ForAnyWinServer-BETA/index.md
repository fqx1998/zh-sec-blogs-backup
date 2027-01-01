---
title: Tencent Lighthouse 啓用IPv6(ForAnyWinServer) [BETA]
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/page/enable-ipv6-on-tencent-lighthouse-for-winserver
published_at: '2024-11-08'
archived_at: '2027-01-02'
category: 13-network-system
tags: []
summary: 在確認區域狀態和進行系統快照後，切換到支持的作業系統如Debian，啓用IPv6，記錄IP位址和路由表，然後恢復到WindowsServer，在控制面板設置IPv6並填寫Lighthouse的IPv6位址，最後進行連通性測試。
license: 版权归原作者所有
content_hash: sha256:c672d98a4bada059a6a4be1873152364b4ed3e7249ede75ed10211576e1caa7b
---

> **原文标题**：Tencent Lighthouse 啓用IPv6(ForAnyWinServer) [BETA]
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/page/enable-ipv6-on-tencent-lighthouse-for-winserver>
> **发布日期**：2024-11-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

1. 確保處於BETA/已推廣區域

2. 已對當前作業系統進行Snapshot

3. 切換到受支援的作業系統 (例如Debian)

4. 在控制臺啓用IPv6

5. 進入系統執行指令 `ip addr` 記錄下你的IP位址, 以及 `ip -6 route` 記錄下當前系統路由表

6. 恢復為先前的WindowsServer, 然後打開ControlPanel

7. 進入網絡與Internet > 網絡與共享中心 > 更改適配器屬性 > 雙擊以太網卡, 點擊屬性 > IPv6

8. 填入分配給Lighthouse的IPv6(不出意外的話前綴填128即可, 具體參照ip addr的結果來填寫)

9. 測試連通性 直接在Lighthouse打開鏈接: [IPv6Test](https://test-ipv6.com/) / [ipw.cn](https://ipw.cn?from=hanahime.online) or [IPCheck.ing](https://ipcheck.ing?from=hanahime.online) 或者執行 `curl https://6.ipw.cn`
