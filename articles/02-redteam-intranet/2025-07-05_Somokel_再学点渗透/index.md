---
title: 再学点渗透
author: Somokel
blog_name: 温婳霂
blog_url: https://somokel.github.io/
source_url: https://somokel.github.io/2025/07/05/%E5%86%8D%E5%AD%A6%E7%82%B9%E6%B8%97%E9%80%8F
published_at: '2025-07-05'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 信息收集旁站-> 子域名 可以相互通信的情况下，抓到其中一个域名的漏洞就可以打，横向移动 用户方法被动信息收集：google（高级搜索），公众号等，查询已有信息 主动信息收集：扫描、资产测绘（fofa，hunter） 资产公司名->ICP备案（查询到域名）->子域名->真实IP
  看招标文件：找供应商 -> 打进政务云...
license: 版权归原作者所有
content_hash: sha256:4337ed0cb05f491e9db519cdbadabf5701a8ab4084ec415d4c875268aef84d32
---

> **原文标题**：再学点渗透
> **作者 / 博客**：Somokel（[温婳霂](https://somokel.github.io/)）
> **原文链接**：<https://somokel.github.io/2025/07/05/%E5%86%8D%E5%AD%A6%E7%82%B9%E6%B8%97%E9%80%8F>
> **发布日期**：2025-07-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 信息收集

##### 旁站

-> 子域名

可以相互通信的情况下，抓到其中一个域名的漏洞就可以打，横向移动

##### 用户

#### 方法

被动信息收集：google（高级搜索），公众号等，查询已有信息

主动信息收集：扫描、资产测绘（fofa，hunter）

#### 资产

公司名->ICP备案（查询到域名）->子域名->真实IP

看招标文件：找供应商 -> 打进政务云

#### CDN

将原服务器缓存到自己的服务器下，导致ip不同（为假）

绕过cdn，ping一个不存在的二级域名，邮箱不会上cdn（dump下用010打开），海外ping，DDoS

#### C2

control and command

### 漏洞利用->getshell

上马，拿交互式shell，权限维持

### 提权
