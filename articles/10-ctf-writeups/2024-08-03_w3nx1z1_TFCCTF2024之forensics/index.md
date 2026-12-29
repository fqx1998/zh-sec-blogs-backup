---
title: TFCCTF2024之forensics
author: w3nx1z1
blog_name: w3nx1z1
blog_url: https://w3nx1z1.github.io/
source_url: https://w3nx1z1.github.io/posts/58efdad9.html
published_at: '2024-08-03'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- forensics
summary: TFCCTF2024之forensics发现最近的国际赛的取证真的好喜欢出evtx日志分析 这两道取证其实用的附件都是一样的 SM WHAT?!An attacker managed to gain foothold in our
  network, but we managed to capture the conne...
license: 版权归原作者所有
content_hash: sha256:74e1616c7fa1a0fdd87be6449629ae8f0593519325cb97200ff1d7de937f1f5e
---

> **原文标题**：TFCCTF2024之forensics
> **作者 / 博客**：w3nx1z1（[w3nx1z1](https://w3nx1z1.github.io/)）
> **原文链接**：<https://w3nx1z1.github.io/posts/58efdad9.html>
> **发布日期**：2024-08-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发现最近的国际赛的取证真的好喜欢出evtx日志分析

这两道取证其实用的附件都是一样的

## SM WHAT?!

```
An attacker managed to gain foothold in our network, but we managed to capture the connection to our server. Analyze the file and identify the tool used to connect, the service it connected to, its IP address, and the shared resources folder.
Flag format: TFCCTF{tool_service_ip_share}
Example: TFCCTF{ntlmrelayx_rdp_192.168.0.1_logs$}
Note: The flag is in all lowercase (except for TFCCTF).
```

就是需要我们找连接服务器使用的工具 连接的服务名称 ip地址和共享资源文件夹的名字

首先 给我们的是一个evtx日志文件 我们先使用 [python-evtx-master](https://github.com/williballenthin/python-evtx)这个项目 把evtx日志文件转化为更容易进行查看的xml文件 使用/scripts文件夹下的`evtx_dump.py` 命令是

```
python evtx_dump.py 1.evtx > 1.xml
```

然后我们找一下事件ID4688的记录 这个ID记录了进程创建的信息

![image-20240804003657504](./images/01.webp)

大致可以确定 ip是127.0.0.1 共享文件夹目录是ADMIN$ 题目要求是全小写 那就是admin$

后面直接在github里面搜上面这部分的源码

![image-20240804003943104](./images/02.webp)

根据这个文件名`ID4688,5140,5145-WMIexec execution via SMB (GLOBAL).xml` 在搜一下`wmiexec`  是一种内网横向的工具

![image-20240804004110988](./images/03.webp)

那可以确定工具是wmiexec 服务就是smb

所以flag是

```
TFCCTF{wmiexec _smb_127.0.0.1_admin$}
```

## HE DID WHAT?!

```
After the attacker connected to our server, he managed to extract some random data, however encrypted. We trust to decrypt it and get the flag.
```

要找一个加密的字符串

在事件ID4104处找到一个reverse过的base64字符串

![image-20240804004413308](./images/04.webp)

是一个powershell的命令 里面还有个base64

![image-20240804004436580](./images/05.webp)

解出来是个url 上一条的命令就是先对这个url进行base64解密 解出来后 再从这个url中下载`caca.exe`

![image-20240804004534550](./images/06.webp)

我们也访问这个url 下载到`caca.exe`  直接用ida打开报错 用DIE查了一下 是.net的程序 用dnspy打开

![image-20240804004719038](./images/07.webp)

右键`caca` 点击转到入口点 就可以查看到主函数

![image-20240804004758268](./images/08.webp)

一个C#的程序 主要功能就是将一个字符串的每个字符的ascii码值都+2 再转字符输出

![image-20240804004832455](./images/09.webp)

我们现在就找他对应的这个密文在哪里 直接在源码里面搜`caca.exe`

![image-20240804005016556](./images/10.webp)

找到密文

```
VHEEVH}x3uwcnad6u3eac3pvaj6tf
```

写个脚本 跑出结果 后面补个`}`就行

![image-20240804005102737](./images/11.webp)
