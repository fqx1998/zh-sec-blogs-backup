---
title: C# Shellcode Loader | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/csharp-shellcode-loader
published_at: '2020-02-25'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- shellcode
summary: cobalt strike 或者 metasploit 生成 csharp 的 payload ,先使用 enloader 加密,再使用 loader.exe 执行.
license: 版权归原作者所有
content_hash: sha256:45b65dabb23f08fc6711738bf408c83122ee7a8c68eb5ce952c426a02e87fab1
---

> **原文标题**：C# Shellcode Loader | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/csharp-shellcode-loader>
> **发布日期**：2020-02-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# C# Shellcode Loader

cobalt strike 或者 metasploit 生成 csharp 的 payload ,先使用 enloader 加密,再使用 loader.exe 执行.

Y4er2020年2月25日1 分钟阅读

[#shellcode](/tags/shellcode/)

文章目录

[项目地址](#项目地址)[shellcode loader](#shellcode-loader)[免杀效果](#免杀效果)[使用方法](#使用方法)

静态免杀

## 项目地址

<https://github.com/Y4er/shellcode-loader>

## shellcode loader

csharp 5632 byte xor 静态免杀,过Windows defender.

## 免杀效果

测试于 2020/2/24 23:30

<http://r.virscan.org/language/zh-cn/report/5583273543afd24b387833e86c22a798> 0/49

![image.jpg](./images/01.webp)

<https://www.virustotal.com/gui/file/08d02c54c910ad9d26d4f42aa59f785aad9468c3687be4d2b3575c689c18102c/detection> 2/69

![image.jpg](./images/02.webp)

## 使用方法

cobalt strike 或者 metasploit 生成 csharp 的 payload ,先使用 enloader 加密,再使用 loader.exe 执行.

**注意不同位数的 payload 请使用相应的 loader**
**注意不同位数的 payload 请使用相应的 loader**
**注意不同位数的 payload 请使用相应的 loader**
**注意不同位数的 payload 请使用相应的 loader**
**编译时请注意针对目标机器的.net版本对应编译**
**编译时请注意针对目标机器的.net版本对应编译**
**编译时请注意针对目标机器的.net版本对应编译**
**编译时请注意针对目标机器的.net版本对应编译**

1. enloader.exe 生成加密payload
2. cmd /c loader.exe payload

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**Weblogic JRMP反序列化及绕过分析**](/posts/weblogic-jrmp/)

[下一篇 →**Apache Dubbo CVE-2019-17564 反序列化分析**](/posts/apache-dubbo-cve-2019-17564/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2021年1月14日4 分钟阅读

## [C#免杀之自实现DNS服务器传输shellcode](/posts/csharp-dns-server-shellcode/)

程序设计 因为dns为递归查询，所以dns的数据最终会被我们的vps接收。而对比cs的dns传输，我们需要设计一个传输规范，规定哪部分为command，哪部分为data。

[#shellcode](/tags/shellcode/)[#.NET](/tags/.NET/)[#dns](/tags/dns/)

[→](/posts/csharp-dns-server-shellcode/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2023年9月1日1 分钟阅读

## [devtunnel 微软的隧道工具](/posts/devtunnel-the-tunneling-tool-of-microsoft/)

当我本地有个python起的web服务时，可以通过devtunnel转发出去。

[#devtunnel](/tags/devtunnel/)[#隧道](/tags/%E9%9A%A7%E9%81%93/)[#工具](/tags/%E5%B7%A5%E5%85%B7/)

[→](/posts/devtunnel-the-tunneling-tool-of-microsoft/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2022年9月30日2 分钟阅读

## [梦游一次从jmx到rce](/posts/from-jmx-to-rce/)

service:jmx:rmi:///jndi/rmi://1.1.1.157:9003/jmxrmi jconsole连上去之后发现一些敏感的账号密码。

[#jmx](/tags/jmx/)[#RCE](/tags/RCE/)[#pentest](/tags/pentest/)

[→](/posts/from-jmx-to-rce/)
