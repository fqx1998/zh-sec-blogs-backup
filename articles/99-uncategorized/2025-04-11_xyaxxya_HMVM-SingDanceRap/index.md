---
title: HMVM-SingDanceRap
author: xyaxxya
blog_name: Yiyi
blog_url: https://xyaxxya.github.io/
source_url: https://xyaxxya.github.io/posts/4ff635be.html
published_at: '2025-04-11'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- HMVM
summary: 端口扫描 目录扫描
license: 版权归原作者所有
content_hash: sha256:e4e3baa708623b042589915d288ea9bca990155dc94b6aecf2bcb9d8842dbc23
---

> **原文标题**：HMVM-SingDanceRap
> **作者 / 博客**：xyaxxya（[Yiyi](https://xyaxxya.github.io/)）
> **原文链接**：<https://xyaxxya.github.io/posts/4ff635be.html>
> **发布日期**：2025-04-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 端口扫描[#](#%E7%AB%AF%E5%8F%A3%E6%89%AB%E6%8F%8F)

![image-20250411160810204](./images/01.webp)

## 目录扫描[#](#%E7%9B%AE%E5%BD%95%E6%89%AB%E6%8F%8F)

bash复制

```bash
┌──(root㉿kali)-[~/yiyi/vshell_4.9.3/v_linux_amd64]
└─# feroxbuster -u http://192.168.56.123/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt --extensions php,html,js,txt

 ___  ___  __   __     __      __         __   ___
|__  |__  |__) |__) | /  `    /  \ \_/ | |  \ |__
|    |___ |  \ |  \ | \__,    \__/ / \ | |__/ |___
by Ben "epi" Risher 🤓                 ver: 2.11.0
───────────────────────────┬──────────────────────
 🎯  Target Url            │ http://192.168.56.123/
 🚀  Threads               │ 50
 📖  Wordlist              │ /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
 👌  Status Codes          │ All Status Codes!
 💥  Timeout (secs)        │ 7
 🦡  User-Agent            │ feroxbuster/2.11.0
 💉  Config File           │ /etc/feroxbuster/ferox-config.toml
 🔎  Extract Links         │ true
 💲  Extensions            │ [php, html, js, txt]
 🏁  HTTP methods          │ [GET]
 🔃  Recursion Depth       │ 4
───────────────────────────┴──────────────────────
 🏁  Press [ENTER] to use the Scan Management Menu™
──────────────────────────────────────────────────
404      GET        9l       31w      276c Auto-filtering found 404-like response and created new filter; toggle off with --dont-filter
403      GET        9l       28w      279c Auto-filtering found 404-like response and created new filter; toggle off with --dont-filter
200      GET       53l      108w     1301c http://192.168.56.123/news.php
200      GET       52l      128w     3118c http://192.168.56.123/index.html
200      GET      107l      204w     3200c http://192.168.56.123/styles.css
200      GET       52l      128w     3118c http://192.168.56.123/
301      GET        9l       28w      324c http://192.168.56.123/littlesecrets => http://192.168.56.123/littlesecrets/
200      GET       69l      142w     1983c http://192.168.56.123/littlesecrets/login.php
302      GET        0l        0w        0c http://192.168.56.123/littlesecrets/manager.php => login.php
[####################] - 3m   2205485/2205485 0s      found:7       errors:0
[####################] - 2m   1102730/1102730 8486/s  http://192.168.56.123/
[####################] - 2m   1102730/1102730 8381/s  http://192.168.56.123/littlesecrets/
```

![image-20250411160335268](./images/02.webp)
