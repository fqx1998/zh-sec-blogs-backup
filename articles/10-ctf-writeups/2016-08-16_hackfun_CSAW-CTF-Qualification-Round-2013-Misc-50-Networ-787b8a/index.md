---
title: CSAW CTF Qualification Round 2013 Misc 50 Networking 1
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/16/CSAW-CTF-Qualification-Round-2013--Misc-50-Networking-1
published_at: '2016-08-16'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- ctf
- misc
- miscellaneous
- 流量分析
- traffic analysis
summary: '#0X00-题目0X00 题目 networking.pcap [https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/network1-50/networking.pcap]
  #0X01-解题0X01 解题 看到题目就想到应该是...'
license: 版权归原作者所有
content_hash: sha256:497d5baf31113b4a877d596d7ff6b96b39c20d356bc96783225b093bf67c996d
---

> **原文标题**：CSAW CTF Qualification Round 2013 Misc 50 Networking 1
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/16/CSAW-CTF-Qualification-Round-2013--Misc-50-Networking-1>
> **发布日期**：2016-08-16 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> [networking.pcap](https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/network1-50/networking.pcap)

## 0x01 解题

看到题目就想到应该是流量分析的题目类型，分值较低的一般都是在pcap文件中找出flag，主要考查我们流量分析和快速筛选信息的能力，我们既可以使用工具也可以使用命令：

1.使用WireShark打开pcap文件，从图中可以分析看出，这主要是通过telnet(teletype network)登陆传输数据的过程，我们知道telnet协议是TCP/IP协议族中的一员，是Internet远程登陆服务的标准协议和主要方式，基于传输层的TCP协议且通过telnet协议实现的传输的所有数据都是明文形式，包括用户名和密码，利用这一特性我们可以直接跟踪TCP数据流：

![CSAW CTF Qualification Round 2013 Misc 50 Networking 1.gif](https://www.hackfun.org/usr/uploads/2016/08/2080649939.gif)

2.根据做题经验也可以直接在WireShark直接查找flag相关字符:

![CSAW CTF Qualification Round 2013 Misc 50 Networking 1.2.gif](https://www.hackfun.org/usr/uploads/2016/08/1713822766.gif)

3.或者在linux上直接使用命令:

```py
root@kali:~# file networking.pcapnetworking.pcap: tcpdump capture file (little-endian) - version 2.4 (Ethernet, capture length 65535)
```

```py
root@kali:~# grep -aEi 'ctf|flag|key' networking.pcap
```

或者:

```py
root@kali:~# strings -a networking.pcapstrings networking.pcap38400,38400XTERMUbuntu 12.04.2 LTShockeyinjune-virtual-machine login:Password:flag{d316759c281bf925d600be698a4973d5}Login incorrecthockeyinjune-virtual-machine login:
```
