---
title: flycat系统的随想
author: leopardpan
blog_name: bsmali4的小窝
blog_url: http://www.codersec.net/
source_url: http://www.codersec.net/2017/02/flycat%E7%B3%BB%E7%BB%9F%E7%9A%84%E9%9A%8F%E6%83%B3
published_at: '2017-02-20'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags: []
summary: 新年新气象，年前计划的刷src平台的程序野已经写好了。刚好借助这个项目熟悉一下ssh框架。感觉有了这个平台效率提升了不少。二级域名百度搜索引擎爬二级域名，dns爆破子域名，速度还可以，爆破1.5w字典，要150秒。###资产信息收集主要是调用nmap,whatweb之类的然后填入到数据库。自己嗨专门去拔了椰树之类...
license: 版权归原作者所有
content_hash: sha256:188f306675c057f24656280c4dfb8c8a192aff4f4fcb0cca5375e064ddf757f9
---

> **原文标题**：flycat系统的随想
> **作者 / 博客**：leopardpan（[bsmali4的小窝](http://www.codersec.net/)）
> **原文链接**：<http://www.codersec.net/2017/02/flycat%E7%B3%BB%E7%BB%9F%E7%9A%84%E9%9A%8F%E6%83%B3>
> **发布日期**：2017-02-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2017-02-20
 | 阅读：次

新年新气象，年前计划的刷src平台的程序野已经写好了。刚好借助这个项目熟悉一下ssh框架。感觉有了这个平台效率提升了不少。

### 二级域名

百度搜索引擎爬二级域名，dns爆破子域名，速度还可以，爆破1.5w字典，要150秒。
###资产信息收集
主要是调用nmap,whatweb之类的然后填入到数据库。自己嗨专门去拔了椰树之类的cms指纹，做了个cms识别，感觉还行，就是hibernate的速度太慢了。

### 递归爆破目录

这个功能模块有点类似于dirb,大体的实现思路就是利用递归算法去做。

### 关于以后

由于功能刚做完，测试了很多遍把许多致命的bug修复了，但是现在还不会去公开。以后就开开心心地挖src了。新年第一炮打响，好好学习，努力向大神看齐。
