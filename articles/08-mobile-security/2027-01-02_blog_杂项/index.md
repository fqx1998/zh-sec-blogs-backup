---
title: 杂项
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/list/sort/Other/1
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 08-mobile-security
tags: []
summary: 本文記錄了利用 MIUI 系統服務 IMQSNative 的 RPC 鑑權漏洞，在未解鎖 Bootloader 的情況下實現「Live Root」的完整過程。透過 service call 注入指令、篡改只讀系統屬性（prop）並重啟
  adbd，成功在受限環境下獲取完整 Root Shell 並拉起臨時 Magisk...
license: 版权归原作者所有
content_hash: sha256:d2e0e4fe6343aab702fc888579e51ce07979cf16cdcbefb8ac64a612682c57f4
---

> **原文标题**：杂项
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/list/sort/Other/1>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文記錄了利用 MIUI 系統服務 IMQSNative 的 RPC 鑑權漏洞，在未解鎖 Bootloader 的情況下實現「Live Root」的完整過程。透過 service call 注入指令、篡改只讀系統屬性（prop）並重啟 adbd，成功在受限環境下獲取完整 Root Shell 並拉起臨時 Magisk 守護進程

設立私人 RustDesk 伺服器的簡單步驟。
首先下載並解壓伺服端和客戶端的檔案，接著生成密匙對，然後啓動 RustDesk 中繼和ID 服務，記得按指引設定相關通訊埠。最後，設定 RustDesk 客戶端，填寫 ID 伺服器和中繼伺服器的資訊以及密匙。

本喵希望在 GitBash / Windows控制台 和 VSCode 之间共用相同的Socks代理服务器。经过一番寻觅，本喵通过使用 connect.exe 成功配置了代理。希望这篇文章能帮助到同样遇到问题的小伙伴们喵~ 🐾
