---
title: 将Android/iOS上的流量转发到Wireshark分析
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2021/12/15/%E5%B0%86Android-iOS%E4%B8%8A%E7%9A%84%E6%B5%81%E9%87%8F%E8%BD%AC%E5%8F%91%E5%88%B0Wireshark%E5%88%86%E6%9E%90
published_at: '2021-12-15'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- iOS
- Android
- 流量分析
- Wireshark
summary: 背景&&需求 迫于要分析一些SDK里的协议，需要抓到所有的流量来分析交互过程，所以有了这篇记录，主要是基于实时监控Android设备网络封包做的尝试，然后使用相同的思路扩展到了iOS上。
license: 版权归原作者所有
content_hash: sha256:4de3fcd956dc1179aa0b9aef2a3db76f30bb4758e981a432f2d9506359a7a3cc
---

> **原文标题**：将Android/iOS上的流量转发到Wireshark分析
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2021/12/15/%E5%B0%86Android-iOS%E4%B8%8A%E7%9A%84%E6%B5%81%E9%87%8F%E8%BD%AC%E5%8F%91%E5%88%B0Wireshark%E5%88%86%E6%9E%90>
> **发布日期**：2021-12-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 背景&&需求

迫于要分析一些SDK里的协议，需要抓到所有的流量来分析交互过程，所以有了这篇记录，主要是基于[实时监控Android设备网络封包](https://blog.csdn.net/HorkyChen/article/details/11822657?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522163955839616780265452906%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=163955839616780265452906&biz_id=0&spm=1018.2226.3001.4187)做的尝试，然后使用相同的思路扩展到了iOS上。

原理图：

```bash
tcpdump---nc---端口转发---nc----wireshark
|------手机------|	|-------PC端-------|
```

## Android

> 手机必须root

- adb
- tcpdump
- nc

手机端:

```bash
tcpdump -l -n -s 0 -v -w - | nc -l -p  11233
```

PC端:

```bash
adb forward tcp:11233 tcp:11233 && nc 127.0.0.1 11233 | wireshark -k -S -i -
```

## iOS

> 手机必须越狱

- nc
- tcpdump
- iproxy([libimobiledevice](https://libimobiledevice.org/))

手机端:

```bash
tcpdump -l -n -s 0 -v -w - | nc -l -p 11233
```

PC端:

```bash
~  iproxy 11233 11233
Creating listening port 11233 for device port 11233
```

```bash
~  nc 127.0.0.1 11233 | wireshark -k -S -i -
```

## 参考

[实时监控Android设备网络封包](https://blog.csdn.net/HorkyChen/article/details/11822657?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522163955839616780265452906%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=163955839616780265452906&biz_id=0&spm=1018.2226.3001.4187)
