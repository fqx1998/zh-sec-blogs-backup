---
title: mazesec-dvems
author: Yliken
blog_name: Yliken
blog_url: https://yliken.github.io/
source_url: https://yliken.github.io/2026/11/26/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-dvems
published_at: '2026-11-25'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Maze
summary: 红豆藏于南枝深处，红豆藏于南枝深处，相思缠绕心头不息，纵使山河阻隔千里，愿化清风伴君身侧
license: 版权归原作者所有
content_hash: sha256:b50e4640d5188c2c35c4a93e22895b47dd4967bde3fbbb2354d9a8240cd1d0f2
---

> **原文标题**：mazesec-dvems
> **作者 / 博客**：Yliken（[Yliken](https://yliken.github.io/)）
> **原文链接**：<https://yliken.github.io/2026/11/26/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-dvems>
> **发布日期**：2026-11-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Maze](/tags/Maze/)

[![cover of previous post](./images/01.webp)

上一篇

mazesec-Framebox

端口扫描123456789101112┌──(kali㉿kali)-[~]└─$ nmap -p- -T4 192.168.56.15 Starting Nmap 7.95 ( https://nmap.org ) at 2026-10-21 07:25 EDTNmap scan report for 192.168.56.15Host is up (0.00077s latency).Not shown: 65533 closed tcp ports (reset)PORT STATE SERVICE22/tcp open ssh80/tcp open httpMAC Address: 08:00:27:63:4C:34 (PCS Systemtechnik/Oracle VirtualBox virtual NIC)Nmap done: 1 IP address (1 host up) scanned in 15.12 seconds web靶机只开启了22端口和80...](/2026/10/21/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Framebox/ "mazesec-Framebox")

相关推荐

[![cover](./images/02.webp)

2025-11-09

mazesec-BabyShell

主机发现12345678910111213141516┌──(kali㉿kali)-[~]└─$ sudo arp-scan -I eth1 192.168.56.1/24[sudo] password for kali: Interface: eth1, type: EN10MB, MAC: 00:0c:29:34:da:f5, IPv4: 192.168.56.103WARNING: Cannot open MAC/Vendor file ieee-oui.txt: Permission deniedWARNING: Cannot open MAC/Vendor file mac-vendor.txt: Permission deniedWARNING: host part of 192.168.56.1/24 is non-zeroStarting arp-scan 1.10.0 with 256 hosts (https://github.com/royhills/arp-scan)192.168.56.1 0a:00:27:00:00:03 ...](/2025/11/09/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-BabyShell/ "mazesec-BabyShell")[![cover](./images/01.webp)

2026-10-21

mazesec-Framebox

端口扫描123456789101112┌──(kali㉿kali)-[~]└─$ nmap -p- -T4 192.168.56.15 Starting Nmap 7.95 ( https://nmap.org ) at 2026-10-21 07:25 EDTNmap scan report for 192.168.56.15Host is up (0.00077s latency).Not shown: 65533 closed tcp ports (reset)PORT STATE SERVICE22/tcp open ssh80/tcp open httpMAC Address: 08:00:27:63:4C:34 (PCS Systemtechnik/Oracle VirtualBox virtual NIC)Nmap done: 1 IP address (1 host up) scanned in 15.12 seconds web靶机只开启了22端口和80...](/2026/10/21/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Framebox/ "mazesec-Framebox")[![cover](./images/03.webp)

2025-11-19

mazesec-Horse

主机发现123456789101112┌──(kali㉿kali)-[~/Desktop]└─$ sudo arp-scan -I eth1 192.168.56.1/24[sudo] password for kali: Interface: eth1, type: EN10MB, MAC: 00:0c:29:34:da:f5, IPv4: 192.168.56.103WARNING: host part of 192.168.56.1/24 is non-zeroStarting arp-scan 1.10.0 with 256 hosts (https://github.com/royhills/arp-scan)192.168.56.1 0a:00:27:00:00:03 (Unknown: locally administered)192.168.56.100 08:00:27:49:5f:2a PCS Systemtechnik GmbH192.168.56.145 08:00:27:fc:77:b2 PCS...](/2025/11/19/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Horse/ "mazesec-Horse")[![cover](./images/04.webp)

2025-07-30

mazesec-Temp

心一跳爱就开始煎熬 每一份每一秒 火在烧烧成灰有多好 叫思念不要吵 我相信我已经快要 快要把你忘掉 跟寂寞再和好 一、信息收集主机发现 12345678910┌──(root㉿kali)-[/usr/bin]└─# arp-scan -I eth1 192.168.56.0/24 Interface: eth1, type: EN10MB, MAC: 00:0c:29:34:da:f5, IPv4: 192.168.56.103Starting arp-scan 1.10.0 with 256 hosts (https://github.com/royhills/arp-scan)192.168.56.1 0a:00:27:00:00:04 (Unknown: locally administered)192.168.56.100 08:00:27:6e:db:e2 PCS Systemtechnik...](/2025/07/30/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Temp/ "mazesec-Temp")[![cover](./images/05.webp)

2025-05-06

mazesec-awker

一、信息收集主机发现 123456789101112┌──(root㉿kali)-[/home/kali]└─# arp-scan -I eth1 192.168.56.0/24Interface: eth1, type: EN10MB, MAC: 00:0c:29:34:da:f5, IPv4: 192.168.56.103WARNING: Cannot open MAC/Vendor file ieee-oui.txt: Permission deniedWARNING: Cannot open MAC/Vendor file mac-vendor.txt: Permission deniedStarting arp-scan 1.10.0 with 256 hosts (https://github.com/royhills/arp-scan)192.168.56.1 0a:00:27:00:00:03 (Unknown: locally administered)192.168.56.100 08:00:27:47:17:7f ...](/2025/05/06/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-awker/ "mazesec-awker")

---

评论

![avatar](./images/06.webp)

Yliken

红豆藏于南枝深处，红豆藏于南枝深处，相思缠绕心头不息，纵使山河阻隔千里，愿化清风伴君身侧

[文章

68](/archives/)[标签

33](/tags/)[分类

8](/categories/)

[Github](https://github.com/Yliken)

公告

他说你任何为人称道的美丽 不及他第一次遇到你

最新文章

[![mazesec-dvems](./images/07.webp)](/2026/11/26/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-dvems/ "mazesec-dvems")

[mazesec-dvems](/2026/11/26/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-dvems/ "mazesec-dvems")2026-11-26

[![mazesec-Framebox](./images/01.webp)](/2026/10/21/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Framebox/ "mazesec-Framebox")

[mazesec-Framebox](/2026/10/21/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Framebox/ "mazesec-Framebox")2026-10-21

[![假如浪漫主义诗人不再浪漫](./images/08.webp)](/2026/04/13/%E5%81%87%E5%A6%82%E6%B5%AA%E6%BC%AB%E4%B8%BB%E4%B9%89%E8%AF%97%E4%BA%BA%E4%B8%8D%E5%86%8D%E6%B5%AA%E6%BC%AB/ "假如浪漫主义诗人不再浪漫")

[假如浪漫主义诗人不再浪漫](/2026/04/13/%E5%81%87%E5%A6%82%E6%B5%AA%E6%BC%AB%E4%B8%BB%E4%B9%89%E8%AF%97%E4%BA%BA%E4%B8%8D%E5%86%8D%E6%B5%AA%E6%BC%AB/ "假如浪漫主义诗人不再浪漫")2026-04-13

[![第十九届全国大学生信息安全竞赛暨第三届“长城杯”铁人三项赛半决赛_easy_time](./images/09.webp)](/2026/03/26/CTF/%E7%AC%AC%E5%8D%81%E4%B9%9D%E5%B1%8A%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E4%BF%A1%E6%81%AF%E5%AE%89%E5%85%A8%E7%AB%9E%E8%B5%9B%E6%9A%A8%E7%AC%AC%E4%B8%89%E5%B1%8A%E2%80%9C%E9%95%BF%E5%9F%8E%E6%9D%AF%E2%80%9D%E9%93%81%E4%BA%BA%E4%B8%89%E9%A1%B9%E8%B5%9B%E5%8D%8A%E5%86%B3%E8%B5%9B_easy_time/ "第十九届全国大学生信息安全竞赛暨第三届“长城杯”铁人三项赛半决赛_easy_time")

[第十九届全国大学生信息安全竞赛暨第三届“长城杯”铁人三项赛半决赛_easy_time](/2026/03/26/CTF/%E7%AC%AC%E5%8D%81%E4%B9%9D%E5%B1%8A%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E4%BF%A1%E6%81%AF%E5%AE%89%E5%85%A8%E7%AB%9E%E8%B5%9B%E6%9A%A8%E7%AC%AC%E4%B8%89%E5%B1%8A%E2%80%9C%E9%95%BF%E5%9F%8E%E6%9D%AF%E2%80%9D%E9%93%81%E4%BA%BA%E4%B8%89%E9%A1%B9%E8%B5%9B%E5%8D%8A%E5%86%B3%E8%B5%9B_easy_time/ "第十九届全国大学生信息安全竞赛暨第三届“长城杯”铁人三项赛半决赛_easy_time")2026-03-26

[![mazesec-Horse](./images/03.webp)](/2025/11/19/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Horse/ "mazesec-Horse")

[mazesec-Horse](/2025/11/19/%E9%9D%B6%E6%9C%BA/mazesec/mazesec-Horse/ "mazesec-Horse")2025-11-19
