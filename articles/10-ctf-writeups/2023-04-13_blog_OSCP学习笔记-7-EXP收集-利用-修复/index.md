---
title: OSCP学习笔记（7）——EXP收集、利用、修复
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/04/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%887%EF%BC%89-exp%E6%94%B6%E9%9B%86%E3%80%81%E5%88%A9%E7%94%A8%E3%80%81%E4%BF%AE%E5%A4%8D
published_at: '2023-04-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- OSCP
- 渗透
summary: EXP搜索 可以通过一些联网数据库获得 Exploit-DB已知漏洞及POC等 Sync开源漏洞数据库 也可以…
license: 版权归原作者所有
content_hash: sha256:2f77e4bde948a03d967aad06723666b998330854f7706957620810b931d7d027
---

> **原文标题**：OSCP学习笔记（7）——EXP收集、利用、修复
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/04/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%887%EF%BC%89-exp%E6%94%B6%E9%9B%86%E3%80%81%E5%88%A9%E7%94%A8%E3%80%81%E4%BF%AE%E5%A4%8D>
> **发布日期**：2023-04-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### EXP搜索

可以通过一些联网数据库获得
[Exploit-DB](https://www.exploit-db.com/)已知漏洞及POC等
[Sync开源漏洞数据库](https://security.snyk.io/)
也可以通过kali自带的searchsploit查找（Exploit-db离线版）

```bash
searchsploit <NAME> <VERSION>
```

msf里面也有

```bash
msfconsole
search <NAME>
```

### EXP利用

在msf/exploit-db中有一些ruby/python/lua/c的exp，使用之前需要修改、查看文件了解功能，更改参数
有可能存在同一漏洞、不同版本不同系统的EXP

### EXP修复

1. 缓存区溢出
   需要注意的有文件路径、IP地址、端口、URL、偏移量、返回地址、跳转指令
   对于不同系统的EXP可能需要mingw-64跨平台编译

```bash
apt install mingw-w64
i686-w64-mingw32-gcc -lws2_32 [INFILE] [-o {OUTFILE}] #x86架构编译并且链接lws2_32库
```

2. WEB漏洞
   主要有下面几种
   a. 协议为HTTP/HTTPS
   b. 是否需要访问特定路径或路由
   c. 身份认证前是否可利用漏洞
   d. 清求方法为GET/POST
   c. 证书报错
