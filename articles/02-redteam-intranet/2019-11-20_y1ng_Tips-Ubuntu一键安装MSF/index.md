---
title: 【Tips】Ubuntu一键安装MSF
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2019/11/20/articles/2019/11/20/1574245921559.html
published_at: '2019-11-20'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 安全综合
- Tips
- 渗透测试
summary: Ubuntu一键安装MSF一个简单的脚本在Ubuntu安装MSF，不用装依赖啦✌️ 1curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrapp
license: 版权归原作者所有
content_hash: sha256:972feb6cd21d7fd6b7e41973a4a5bd9652573ae97c6b02953841c50268d43df7
---

> **原文标题**：【Tips】Ubuntu一键安装MSF
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2019/11/20/articles/2019/11/20/1574245921559.html>
> **发布日期**：2019-11-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Ubuntu一键安装MSF

一个简单的脚本在Ubuntu安装MSF，不用装依赖啦✌️

```
curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb > msfinstall && chmod 755 msfinstall && ./msfinstall
```
