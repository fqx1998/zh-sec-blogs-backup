---
title: CSAW CTF Qualification Round 2013 Misc 50 Networking 2
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/16/CSAW-CTF-Qualification-Round-2013--Misc-50-Networking-2
published_at: '2016-08-16'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- ctf
- misc
- miscellaneous
- 流量分析
- traffic analysis
summary: '#0X00-题目0X00 题目 networking.pcap [https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/network2-50/networking.pcap]
  networking.pcap.process [h...'
license: 版权归原作者所有
content_hash: sha256:df0aea1cb8e1d49699a6614968774151c98e0f3598fca239bb6ee2eec149aabb
---

> **原文标题**：CSAW CTF Qualification Round 2013 Misc 50 Networking 2
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/16/CSAW-CTF-Qualification-Round-2013--Misc-50-Networking-2>
> **发布日期**：2016-08-16 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> [networking.pcap](https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/network2-50/networking.pcap)
>
> [networking.pcap.process](https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/network2-50/networking.pcap.process)

## 0x01 解题

通过生成Networking 1的networking.pcap和Networking 2的networking.pcap文件MD5指纹信息，发现是相同文件，所以试图在networking.pcap.process文件里找出flag:

```shell
root@kali:~# strings networking.pcap.process flag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exe	flag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exeflag{f9b43c9e9c05be5e08ea163007af5144}.exe!flag{f9b43c9e9c05be5e08ea163007af5144}.exe"flag{f9b43c9e9c05be5e08ea163007af5144}.exe$flag{f9b43c9e9c05be5e08ea163007af5144}.exe%flag{f9b43c9e9c05be5e08ea163007af5144}.exe'flag{f9b43c9e9c05be5e08ea163007af5144}.exe(flag{f9b43c9e9c05be5e08ea163007af5144}.exe*flag{f9b43c9e9c05be5e08ea163007af5144}.exe+flag{f9b43c9e9c05be5e08ea163007af5144}.exe-flag{f9b43c9e9c05be5e08ea163007af5144}.exe/flag{f9b43c9e9c05be5e08ea163007af5144}.exe0flag{f9b43c9e9c05be5e08ea163007af5144}.exe1flag{f9b43c9e9c05be5e08ea163007af5144}.exe2flag{f9b43c9e9c05be5e08ea163007af5144}.exe3flag{f9b43c9e9c05be5e08ea163007af5144}.exe5flag{f9b43c9e9c05be5e08ea163007af5144}.exe7flag{f9b43c9e9c05be5e08ea163007af5144}.exe8flag{f9b43c9e9c05be5e08ea163007af5144}.exe:flag{f9b43c9e9c05be5e08ea163007af5144}.exe;flag{f9b43c9e9c05be5e08ea163007af5144}.exe<flag{f9b43c9e9c05be5e08ea163007af5144}.exe=flag{f9b43c9e9c05be5e08ea163007af5144}.exe?flag{f9b43c9e9c05be5e08ea163007af5144}.exe
```

提交最终flag：flag{f9b43c9e9c05be5e08ea163007af5144}
