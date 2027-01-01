---
title: 插件化集成扫描器开源
author: beysec
blog_name: Bey0nd 's Blog | 专注于信息安全与黑客技术
blog_url: https://www.beysec.com/
source_url: https://www.beysec.com/security/nstscan-cli-opensource.html
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags:
- security
- python
summary: 结合了市面上流行的一些扫描器思路，写了个比较完整的扫描规则。支持ip，domain，网段，批量检测。 及漏洞扫描支持。 - web目录 - 未授权访问 - 弱口令 - CMS - CVE 其实这是去年写的一个扫描器，也是很久没维护了，放出来吧。
  去年写的时候想法比较单纯(当时感觉写完巨好用) 一年后视野越来越宽了，知识...
license: 版权归原作者所有
content_hash: sha256:b0368446d5937aa81f5a19cb1214772358620734d3c1fc0c93b5c258cd097d27
---

> **原文标题**：插件化集成扫描器开源
> **作者 / 博客**：beysec（[Bey0nd 's Blog | 专注于信息安全与黑客技术](https://www.beysec.com/)）
> **原文链接**：<https://www.beysec.com/security/nstscan-cli-opensource.html>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

结合了市面上流行的一些扫描器思路，写了个比较完整的扫描规则。支持ip，domain，网段，批量检测。 及漏洞扫描支持。

- web目录
- 未授权访问
- 弱口令
- CMS
- CVE

### 开源

其实这是去年写的一个扫描器，也是很久没维护了，放出来吧。

去年写的时候想法比较单纯(当时感觉写完巨好用)

一年后视野越来越宽了，知识链更广了，有更好的思路了。

可以直接使用或者二次开发，能保留个版权最好

源码：<https://github.com/ibey0nd/NSTScan-cli>

### 免责声明

开源版本只放出了简单的探测规则，无法用作为黑客入侵工具。
请勿用于未授权的测试，作者不负任何连带法律责任。
