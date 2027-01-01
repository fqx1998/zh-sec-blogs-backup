---
title: HMVM-Coolpg
author: xyaxxya
blog_name: Yiyi
blog_url: https://xyaxxya.github.io/
source_url: https://xyaxxya.github.io/posts/3d3db288.html
published_at: '2026-02-10'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- 渗透
summary: F12 直接提示支持union select 手动测试一下 直接sqlmap跑了 ssh连接 简单看一眼 看一下suid然后sudo -l发现个脚本 有点容易的过头了
license: 版权归原作者所有
content_hash: sha256:0f36fa3c388161dce0b97019d3ff1cfd2203f1d04b6279de4cd63cddd7ab425c
---

> **原文标题**：HMVM-Coolpg
> **作者 / 博客**：xyaxxya（[Yiyi](https://xyaxxya.github.io/)）
> **原文链接**：<https://xyaxxya.github.io/posts/3d3db288.html>
> **发布日期**：2026-02-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![image-20260210115145632](./images/01.webp)

![image-20260210125601909](./images/02.webp)

![image-20260210130551239](./images/03.png)

F12

![image-20260210130716089](./images/04.webp)

bash复制

```bash
┌──(root㉿kali)-[~]
└─# echo "192.168.56.125 coolpgi.hmv">> /etc/hosts

┌──(root㉿kali)-[~]
└─# cat /etc/hosts
192.168.56.125 coolpgi.hmv

┌──(root㉿kali)-[~]
└─# ping coolpgi.hmv
PING coolpgi.hmv (192.168.56.125) 56(84) bytes of data.
64 bytes from coolpgi.hmv (192.168.56.125): icmp_seq=1 ttl=64 time=2.04 ms
64 bytes from coolpgi.hmv (192.168.56.125): icmp_seq=2 ttl=64 time=0.373 ms
^Z
zsh: suspended  ping coolpgi.hmv

┌──(root㉿kali)-[~]
└─# ffuf -u http://coolpgi.hmv/FUZZ -w /usr/share/wordlists/dirb/common.txt -fs 1323

        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v2.1.0-dev
________________________________________________

 :: Method           : GET
 :: URL              : http://coolpgi.hmv/FUZZ
 :: Wordlist         : FUZZ: /usr/share/wordlists/dirb/common.txt
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200-299,301,302,307,401,403,405,500
 :: Filter           : Response size: 1323
________________________________________________

login                   [Status: 302, Size: 189, Words: 18, Lines: 6, Duration: 52ms]
panel                   [Status: 200, Size: 1273, Words: 196, Lines: 34, Duration: 5ms]
search                  [Status: 200, Size: 944, Words: 146, Lines: 30, Duration: 23ms]
:: Progress: [4614/4614] :: Job [1/1] :: 956 req/sec :: Duration: [0:00:05] :: Errors: 0 ::
```

![image-20260210131621250](./images/05.webp)

直接提示支持union select

手动测试一下

![image-20260210132106346](./images/06.webp)

直接sqlmap跑了

![image-20260210132348361](./images/07.png)

ssh连接

![image-20260210132455900](./images/08.webp)

简单看一眼

看一下suid然后sudo -l发现个脚本

有点容易的过头了

![image-20260210132635229](./images/09.webp)
