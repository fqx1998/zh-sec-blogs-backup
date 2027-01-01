---
title: 建立私有 RustDesk 服務 [社區版]
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/setting-up-rustdesk-server
published_at: '2024-10-22'
archived_at: '2027-01-01'
category: 13-network-system
tags: []
summary: 設立私人 RustDesk 伺服器的簡單步驟。 首先下載並解壓伺服端和客戶端的檔案，接著生成密匙對，然後啓動 RustDesk 中繼和ID 服務，記得按指引設定相關通訊埠。最後，設定 RustDesk 客戶端，填寫 ID 伺服器和中繼伺服器的資訊以及密匙。
license: 版权归原作者所有
content_hash: sha256:3f30533be829944d7031320eef85761d072c3798b1e9a9af20d1dd84dc28eda1
---

> **原文标题**：建立私有 RustDesk 服務 [社區版]
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/setting-up-rustdesk-server>
> **发布日期**：2024-10-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 設立私人 RustDesk 伺服器

本喵強烈建議先查閱[相關RustDesk文檔](https://rustdesk.com/docs/en/self-host/), 不理解或出現問題時再回來查看此文章.

準備: [RustDesk [伺服端]](https://github.com/rustdesk/rustdesk-server/releases) + [RustDesk [客戶端]](https://github.com/rustdesk/rustdesk/releases/latest)

先提前說明: 這是告知你如何建立單伺服服務, 如果需要單獨建立 中繼服務[hbbr] 或者 ID服務[hbbs], 請自行節選觀看

操作步驟 I

下載對應你伺服器平臺的壓縮檔並解開它們, 如果爲 Linux 務必記得要給予它們執行文件哦~

操作步驟 II

生成密匙對(請務必妥善保管): `rustdesk-utils genkeypair`

```bash
root@localhost:~# rustdesk-utils genkeypair
Public Key:  plMiag4tzUlra5SpLQlYL6b2SPhqWvKijVBGCtdrYQs=
Secret Key:  k/JV1kWEajdXYz9AOKsIvlxMt8WiSRLU29MULGrTrtWmUyJqDi3NSWtrlKktCVgvpvZI+Gpa8qKNUEYK12thCw==
```

啓動RustDesk中繼: `hbbr --key "<genkeypair產生的Secret Key>" --port 21117`

```bash
root@localhost:~# hbbr --key "k/JV1kWEajdXYz9AOKsIvlxMt8WiSRLU29MULGrTrtWmUyJqDi3NSWtrlKktCVgvpvZI+Gpa8qKNUEYK12thCw==" --port 21117
[2024-10-22 16:35:18.056201 +08:00] INFO [src/relay_server.rs:571] The key is a crypto private key
[2024-10-22 16:35:18.056215 +08:00] INFO [src/relay_server.rs:582] Key: plMiag4tzUlra5SpLQlYL6b2SPhqWvKijVBGCtdrYQs=
[2024-10-22 16:35:18.056229 +08:00] INFO [src/relay_server.rs:61] #blacklist(blacklist.txt): 0
[2024-10-22 16:35:18.056236 +08:00] INFO [src/relay_server.rs:76] #blocklist(blocklist.txt): 0
[2024-10-22 16:35:18.056239 +08:00] INFO [src/relay_server.rs:82] Listening on tcp :21117
[2024-10-22 16:35:18.056241 +08:00] INFO [src/relay_server.rs:84] Listening on websocket :21119
[2024-10-22 16:35:18.056258 +08:00] INFO [src/relay_server.rs:87] Start
[2024-10-22 16:35:18.056306 +08:00] INFO [src/relay_server.rs:105] DOWNGRADE_THRESHOLD: 0.66
[2024-10-22 16:35:18.056310 +08:00] INFO [src/relay_server.rs:115] DOWNGRADE_START_CHECK: 1800s
[2024-10-22 16:35:18.056313 +08:00] INFO [src/relay_server.rs:125] LIMIT_SPEED: 4Mb/s
[2024-10-22 16:35:18.056315 +08:00] INFO [src/relay_server.rs:136] TOTAL_BANDWIDTH: 1024Mb/s
[2024-10-22 16:35:18.056318 +08:00] INFO [src/relay_server.rs:146] SINGLE_BANDWIDTH: 16Mb/s
```

啓動RustDesk主(ID)服務: `hbbs --key "<genkeypair產生的Secret Key>" --port "21116" --relay-servers "<RELAY_HOST>:<PORT>" (如果有多個中繼,使用逗號分開它們)`

```
root@localhost:~# hbbs --key "k/JV1kWEajdXYz9AOKsIvlxMt8WiSRLU29MULGrTrtWmUyJqDi3NSWtrlKktCVgvpvZI+Gpa8qKNUEYK12thCw==" --port "21116"
[2024-10-22 16:53:12.661027 +08:00] INFO [src/rendezvous_server.rs:1188] The key is a crypto private key
[2024-10-22 16:53:12.661188 +08:00] INFO [src/rendezvous_server.rs:1205] Key: plMiag4tzUlra5SpLQlYL6b2SPhqWvKijVBGCtdrYQs=
[2024-10-22 16:53:12.661197 +08:00] INFO [src/peer.rs:84] DB_URL=./db_v2.sqlite3
[2024-10-22 16:53:12.690668 +08:00] INFO [src/rendezvous_server.rs:99] serial=0
[2024-10-22 16:53:12.690692 +08:00] INFO [src/common.rs:46] rendezvous-servers=[]
[2024-10-22 16:53:12.690695 +08:00] INFO [src/rendezvous_server.rs:101] Listening on tcp/udp :21116
[2024-10-22 16:53:12.690698 +08:00] INFO [src/rendezvous_server.rs:102] Listening on tcp :21115, extra port for NAT test
[2024-10-22 16:53:12.690700 +08:00] INFO [src/rendezvous_server.rs:103] Listening on websocket :21118
[2024-10-22 16:53:12.691865 +08:00] INFO [libs/hbb_common/src/udp.rs:36] Receive buf size of udp [::]:21116: Ok(212992)
[2024-10-22 16:53:12.691943 +08:00] INFO [src/rendezvous_server.rs:138] mask: None
[2024-10-22 16:53:12.691947 +08:00] INFO [src/rendezvous_server.rs:139] local-ip: ""
[2024-10-22 16:53:12.691955 +08:00] INFO [src/common.rs:46] relay-servers=["<PUBLIC_RELAY>:<PORT>", "<Slave_PUBLIC_RELAY>:<PORT>"]
[2024-10-22 16:53:12.692017 +08:00] INFO [src/rendezvous_server.rs:153] ALWAYS_USE_RELAY=N
[2024-10-22 16:53:12.692064 +08:00] INFO [src/rendezvous_server.rs:185] Start
[2024-10-22 16:53:12.692102 +08:00] INFO [libs/hbb_common/src/udp.rs:36] Receive buf size of udp [::]:0: Ok(212992)
```

Tips: 設置環境變數 ALWAYS_USE_RELAY=Y 可以指示始終使用中繼(不推薦)

操作步驟 III

放行以下通訊:

| 通訊埠 | 用途 |
| --- | --- |
| TCP/21115 | hbbs NAT類型偵測服務 (非必須) |
| TCP/21116 | hbbs 穿孔服務 |
| UDP/21116 | hbbs ID服務 |
| TCP/21117 | hbbr 中繼服務 |

啓動RustDesk客戶端, 然後填寫以下資訊:

| 名稱 | 填寫內容 |
| --- | --- |
| ID Server | <ID_HOST>:<PORT(通常爲21116)> |
| Relay Server | <RELAY>:<PORT(通常爲21117)> [可選] |
| Key | <genkeypair產生的Public Key> |

確認主控與被控的RustDesk客戶端設置一切無誤後輸入設備ID後點擊連接即可.
