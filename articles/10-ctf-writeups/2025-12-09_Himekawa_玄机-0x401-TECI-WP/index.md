---
title: 玄机 0x401-TECI WP
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2025/12/xuanji-0x401-teci
published_at: '2025-12-09'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
- DFIR
- 玄机
summary: All of this started with that website… After I ran that software, it was already too late…… This challenge needs
  reverse engineering skill. 所有 flag 不用包裹 例如 123...
license: 版权归原作者所有
content_hash: sha256:d5c41253cd16697295694949ace0bc58539cbb052cb7fc638293d75c652477ae
---

> **原文标题**：玄机 0x401-TECI WP
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2025/12/xuanji-0x401-teci>
> **发布日期**：2025-12-09 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> All of this started with that website… After I ran that software, it was already too late……
> This challenge needs reverse engineering skill. 所有 flag 不用包裹 例如 123 提交 123 即可

下载附件得到`traffic.pcap`流量包

## 步骤 1：钓鱼网站的端口是多少? (例: 1234)

追踪 http stream(`tcp.stream eq 0`)

```
GET /index.html HTTP/1.1
Accept: text/html, application/xhtml+xml, */*
Accept-Language: zh-CN
User-Agent: Mozilla/5.0 (Windows NT 6.1; WOW64; Trident/7.0; rv:11.0) like Gecko
Accept-Encoding: gzip, deflate
Host: 192.168.20.1:8080
If-Modified-Since: Tue, 28 Oct 2025 05:57:40 GMT; length=3706
Connection: Keep-Alive

HTTP/1.0 304 Not Modified
Server: SimpleHTTP/0.6 Python/3.11.9
Date: Tue, 28 Oct 2025 06:26:25 GMT
```

得到端口号`8080`

## 步骤 2：恶意程序的名称是什么? (例: malware.exe)

`tcp.stream eq 1`可以看到如下请求

```
GET /tools_setup.exe HTTP/1.1
Accept: text/html, application/xhtml+xml, */*
Referer: http://192.168.20.1:8080/index.html
Accept-Language: zh-CN
User-Agent: Mozilla/5.0 (Windows NT 6.1; WOW64; Trident/7.0; rv:11.0) like Gecko
Accept-Encoding: gzip, deflate
Host: 192.168.20.1:8080
Connection: Keep-Alive
```

提交`tools_setup.exe`

## 步骤 3：恶意程序的 SHA256 是多少? (例: a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3)

需要提取出`tools_setup.exe`，转储去掉请求头的原始数据

使用`tshark`，或者直接导出对象

![20251209115408-2025-12-09-11-54-09](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251209115408-2025-12-09-11-54-09.png)

对文件哈希得到 SHA256`943eb6511d63b199a9392b34b3e5e968afd6b782d7eac4857cd392a267679546`

## 步骤 4：恶意程序中 RC4 加密算法的密钥是多少? (例: SECRETKEY999)

使用 IDA 分析程序，发现逻辑很乱，这是因为程序是`.NET`平台构建的，可以使用**ILSpy**工具进行逆向分析

> ILSpy 是一个开源的 .NET 汇编软件浏览器和反编译器，Repo 地址：<https://github.com/icsharpcode/ILSpy>

在程序集 Server 下找到类 Server，得到 RC4Key 为`32662c04-a363-4288-8131-f7912004f0f6`

![20251210132146-2025-12-10-13-21-47](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251210132146-2025-12-10-13-21-47.png)

## 步骤 5：恶意程序的监听端口是多少? (例: 1234)

同上，往下翻可以看到端口`9000`

## 步骤 6：攻击者执行的第一条命令是什么? (例: whoami)

有了加解密逻辑后，过滤`tcp.port == 9000`，找到开头传输的数据包并追踪 HTTP 流，对`tcp.stream eq 2`的原始数据进行解密

![20251210132556-2025-12-10-13-25-57](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251210132556-2025-12-10-13-25-57.png)

使用 CyberChef 进行解密，逻辑如下，第一条命令`b30ba1210872a861`可解密为`hostname`

![20251210132642-2025-12-10-13-26-43](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251210132642-2025-12-10-13-26-43.png)

## 步骤 7：受害者电脑的主机名是什么? (例: Win10-AuraSec)

继续解密流量可以看到`WIN7-2025HGRMOD`，同时，Wireshark 内查看`NBNS`协议也可以看到 `Queries`内的`Name`是`WIN7-2025HGRMOD`

## 步骤 8：受害者电脑桌面 important.txt 文件的 MD5 是什么? (例: 59514e3284109456f4f34a9201f480a1)

继续解密流量得到 MD5 为`bbba1a754bde7e6aad85f901ead60067`

![20251210132912-2025-12-10-13-29-12](https://img1-1333366303.cos.ap-shanghai.myqcloud.com/img/20251210132912-2025-12-10-13-29-12.png)
