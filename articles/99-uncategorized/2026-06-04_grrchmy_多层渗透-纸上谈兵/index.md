---
title: 多层渗透-纸上谈兵
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/06/04/duo-ceng-shen-tou-zhi-shang-tan-bing
published_at: '2026-06-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 多层渗透-纸上谈兵 初测探测，检查端口： ┌──(kali㉿kali)-[~/D…
license: 版权归原作者所有
content_hash: sha256:809f11056961d219980cb506de76a47da6192fb823d5057023f39ec023e2a499
---

> **原文标题**：多层渗透-纸上谈兵
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/06/04/duo-ceng-shen-tou-zhi-shang-tan-bing>
> **发布日期**：2026-06-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年6月4日2026年6月4日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# 多层渗透-纸上谈兵

初测探测，检查端口：

```bash
┌──(kali㉿kali)-[~/Desktop]
└─$ sudo nmap --min-rate 10000 -p- 8.147.70.79 -oA nmap_output/ports
Starting Nmap 7.95 ( https://nmap.org ) at 2026-06-04 14:46 CST
Nmap scan report for 8.147.70.79
Host is up (0.079s latency).
Not shown: 65521 closed tcp ports (reset)
PORT     STATE    SERVICE
22/tcp   open     ssh
80/tcp   open     http
135/tcp  filtered msrpc
137/tcp  filtered netbios-ns
138/tcp  filtered netbios-dgm
139/tcp  filtered netbios-ssn
445/tcp  filtered microsoft-ds
593/tcp  filtered http-rpc-epmap
3127/tcp filtered ctx-bridge
4444/tcp filtered krb524
5554/tcp filtered sgi-esphttp
5800/tcp filtered vnc-http
5900/tcp filtered vnc
8080/tcp open     http-proxy

Nmap done: 1 IP address (1 host up) scanned in 8.74 seconds
```

```bash
PORT     STATE    SERVICE
22/tcp   open     ssh
80/tcp   open     http
135/tcp  filtered msrpc
137/tcp  filtered netbios-ns
138/tcp  filtered netbios-dgm
139/tcp  filtered netbios-ssn
445/tcp  filtered microsoft-ds
593/tcp  filtered http-rpc-epmap
3127/tcp filtered ctx-bridge
4444/tcp filtered krb524
5554/tcp filtered sgi-esphttp
5800/tcp filtered vnc-http
5900/tcp filtered vnc
8080/tcp open     http-proxy
```

拿到的端口是：22，80，135，137，138，139，445，593，3127，4444，5554，5800，5900，8080；

进行漏洞脚本扫描：

```bash
sudo nmap --script=vuln -p22,80,135,138,139,445,593,3127,4444,5554,5800,5900,8080 8.147.70.79 -oA nmap_output/vuln

http://8.147.70.79/

PORT     STATE    SERVICE
22/tcp   open     ssh
80/tcp   open     http
|_http-dombased-xss: Couldn't find any DOM based XSS.
|_http-stored-xss: Couldn't find any stored XSS vulnerabilities.
| http-csrf:
| Spidering limited to: maxdepth=3; maxpagecount=20; withinhost=8.147.70.79
|   Found the following possible CSRF vulnerabilities:
|
|     Path: http://8.147.70.79:80/
|     Form id:
|     Form action: #
|
|     Path: http://8.147.70.79:80/index.html
|     Form id:
|_    Form action: #
| http-internal-ip-disclosure:
|_  Internal IP Leaked: 172.28.23.17
| http-sql-injection:
|   Possible sqli for queries:
|     http://8.147.70.79:80/js/?C=M%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=S%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=N%3BO%3DD%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=D%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=S%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=M%3BO%3DD%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=D%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=N%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=M%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=N%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=D%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=S%3BO%3DD%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=M%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=S%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=D%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=N%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=M%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=S%3BO%3DA%27%20OR%20sqlspider
|     http://8.147.70.79:80/js/?C=N%3BO%3DA%27%20OR%20sqlspider
|_    http://8.147.70.79:80/js/?C=D%3BO%3DD%27%20OR%20sqlspider
135/tcp  filtered msrpc
138/tcp  filtered netbios-dgm
139/tcp  filtered netbios-ssn
445/tcp  filtered microsoft-ds
593/tcp  filtered http-rpc-epmap
3127/tcp filtered ctx-bridge
4444/tcp filtered krb524
5554/tcp filtered sgi-esphttp
5800/tcp filtered vnc-http
5900/tcp filtered vnc
8080/tcp open     http-proxy
| http-enum:
|_  /robots.txt: Robots file

Nmap done: 1 IP address (1 host up) scanned in 75.71 seconds
```

提前进行目录扫描

```bash
===============================================================
Starting gobuster in directory enumeration mode
===============================================================
/images               (Status: 301) [Size: 311] [--> http://8.147.70.79/images/]
Progress: 2032 / 1102796 (0.18%)[ERROR] error on word www.zip: timeout occurred during the request
/css                  (Status: 301) [Size: 308] [--> http://8.147.70.79/css/]
/js                   (Status: 301) [Size: 307] [--> http://8.147.70.79/js/]
/fonts                (Status: 301) [Size: 310] [--> http://8.147.70.79/fonts/]
```

[多层渗透-纸上谈兵](https://grrchmy.cn/2026/06/04/duo-ceng-shen-tou-zhi-shang-tan-bing/)
<https://grrchmy.cn/2026/06/04/duo-ceng-shen-tou-zhi-shang-tan-bing/>

作者
:   清屿

发布于
:   2026年6月4日

更新于
:   2026年6月4日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际
