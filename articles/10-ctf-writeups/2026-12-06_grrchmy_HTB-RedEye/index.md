---
title: HTB RedEye
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/12/06/htb-redeye
published_at: '2026-12-06'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: HTB RedEye About 信息收集 sudo nmap --min-ra…
license: 版权归原作者所有
content_hash: sha256:cd1dedae411485c8f9634023e189721ca3a97733fc121d633dbfd50750901559
---

> **原文标题**：HTB RedEye
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/12/06/htb-redeye>
> **发布日期**：2026-12-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年12月6日2026年12月6日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# HTB RedEye

## About

![image-20261203205254626](./images/02.webp)

## 信息收集

```bash
sudo nmap --min-rate 10000 -p- 10.129.202.71
```

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap --min-rate 10000 -p- 10.129.202.71
[sudo] password for qingshu:
Starting Nmap 7.99 ( https://nmap.org ) at 2026-12-03 20:53 +0800
Nmap scan report for 10.129.202.71
Host is up (0.83s latency).
Not shown: 65532 filtered tcp ports (no-response)
PORT    STATE SERVICE
22/tcp  open  ssh
80/tcp  open  http
443/tcp open  https

Nmap done: 1 IP address (1 host up) scanned in 18.03 seconds
```

![image-20261203205430701](./images/03.webp)

只开放22，80和443

80一般放置http服务，多扫描几遍：

![image-20261203210451587](./images/04.webp)

扫描了三遍，最后确定是4个端口开放

详细信息扫描：

```bash
sudo nmap -sT -sC -sV -O -p22,80,443,3000
```

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap -sT -sV -sC -O -p22,80,443,3000 10.129.202.71
Starting Nmap 7.99 ( https://nmap.org ) at 2026-12-03 21:06 +0800
Nmap scan report for 10.129.202.71
Host is up (0.53s latency).

PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 10.0p2 Debian 7+deb13u4 (protocol 2.0)
80/tcp   open  http    nginx
|_http-title: Did not follow redirect to http://geo.airways.htb/
443/tcp  open  https?
3000/tcp open  http    nginx
|_http-title: Did not follow redirect to https://10.129.202.71:3000/
Warning: OSScan results may be unreliable because we could not find at least 1 open and 1 closed port
Device type: general purpose
Running (JUST GUESSING): Microsoft Windows 2022 (87%)
OS CPE: cpe:/o:microsoft:windows_server_2022
Aggressive OS guesses: Microsoft Windows Server 2022 (87%)
No exact OS matches for host (test conditions non-ideal).
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 97.78 seconds
```

有重定向:geo.airways.htb

系统版本大概率是Microsoft Windows Server 2022

漏洞脚本扫描可能给的供给面不是很多。

```bash
┌──(qingshu㉿localhost)-[~]
└─$ sudo nmap --script=vuln -p22,80,3000,443 10.129.202.233
Starting Nmap 7.99 ( https://nmap.org ) at 2026-12-04 10:07 +0800
Nmap scan report for 10.129.202.233
Host is up (0.65s latency).

PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
|_http-csrf: Couldn't find any CSRF vulnerabilities.
|_http-stored-xss: Couldn't find any stored XSS vulnerabilities.
|_http-dombased-xss: Couldn't find any DOM based XSS.
443/tcp  open  https
|_http-vuln-cve2014-3704: ERROR: Script execution failed (use -d to debug)
|_ssl-ccs-injection: No reply from server (TIMEOUT)
|_http-stored-xss: Couldn't find any stored XSS vulnerabilities.
|_http-aspnet-debug: ERROR: Script execution failed (use -d to debug)
|_http-csrf: Couldn't find any CSRF vulnerabilities.
|_http-dombased-xss: Couldn't find any DOM based XSS.
3000/tcp open  ppp

Nmap done: 1 IP address (1 host up) scanned in 133.88 seconds

┌──(qin
```

![image-20261204102057514](./images/05.webp)

可能还有其它子域名。

尝试扫描一下：

```bash
 SX  C\
 \
```

[HTB RedEye](https://grrchmy.cn/2026/12/06/htb-redeye/)
<https://grrchmy.cn/2026/12/06/htb-redeye/>

作者
:   清屿

发布于
:   2026年12月6日

更新于
:   2026年12月6日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#HTB](https://grrchmy.cn/tag/htb/)
