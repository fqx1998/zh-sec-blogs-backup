---
title: Wireshark常用过滤器
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/11/28/Wireshark%E5%B8%B8%E7%94%A8%E8%BF%87%E6%BB%A4%E5%99%A8
published_at: '2023-11-28'
archived_at: '2026-12-29'
category: 13-network-system
tags:
- Misc
summary: 'Wireshark常用过滤器http123456httphttp.request.method == "GET"http.request.method == "POST"http.host matches "www.baidu.com|baidu.cn"
  #可以多个http.host contains "www.bai...'
license: 版权归原作者所有
content_hash: sha256:1e441d6201bdb4a160985366b3bc7006aca9fbf6f3b10fdafb1b811ad17eb22b
---

> **原文标题**：Wireshark常用过滤器
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/11/28/Wireshark%E5%B8%B8%E7%94%A8%E8%BF%87%E6%BB%A4%E5%99%A8>
> **发布日期**：2023-11-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## http

```bash
http
http.request.method == "GET"
http.request.method == "POST"
http.host matches "www.baidu.com|baidu.cn" #可以多个
http.host contains "www.baidu.com" #只能一个
http contains "GET" #可以为"Host:" "User-Agent:" "Content-Type:" "HTTP/1.1 200 OK"等
```

## tcp

```bash
tcp
tcp.steam eq 0
tcp.port == 80
tcp.port >= 80
tcp.dstport == 80
tcp.srcport == 80
```

## udp

```bash
udp
udp.port == 80
```

## ip

```bash
ip.addr=192.168.1.1 #只显示源/目的IP为192.168.1.1的数据包
not ip.src=1.1.1.1 #不显示源IP为1.1.1.1的数据包
ip.src==1.1.1.1 or ip.dst==1.1.1.2 #只显示源IP为1.1.1.1或目的IP为1.1.1.2的数据包
```

## eth

```bash
eth.dst == A0:00:00:04:C5:84
eth.src == A0:00:00:04:C5:84
eth.addr == A0:00:00:04:C5:84 #源MAC和目标MAC都等于
```
