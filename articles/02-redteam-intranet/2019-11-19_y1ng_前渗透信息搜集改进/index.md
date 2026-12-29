---
title: 前渗透信息搜集改进
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2019/11/19/articles/2019/11/19/1574144148222.html
published_at: '2019-11-19'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 安全综合
- 渗透测试
summary: 前渗透信息搜集改进最近开始和宅男师傅一起挖SRC，第一部分我的任务是信息搜集，一周多的时间，完成了部分，给宅男师傅看了后也给了建议，如下： 域名搜集不光要爆破，还要结合互联网上的信息做搜集 可以试试软件 Maltego 想想看C段搜集的时候应该怎么去搜集探测和规避
  所用工具整理一下这次信息搜集所用到的方法和工具： wh...
license: 版权归原作者所有
content_hash: sha256:a627fa0d2cf275dd896fd5beeee4849bc7c2739c3085ce32dabb72613b2c102c
---

> **原文标题**：前渗透信息搜集改进
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2019/11/19/articles/2019/11/19/1574144148222.html>
> **发布日期**：2019-11-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近开始和宅男师傅一起挖SRC，第一部分我的任务是信息搜集，一周多的时间，完成了部分，给宅男师傅看了后也给了建议，如下：

1. 域名搜集不光要爆破，还要结合互联网上的信息做搜集
2. 可以试试软件 `Maltego`
3. 想想看C段搜集的时候应该怎么去搜集探测和规避

---

# 所用工具

整理一下这次信息搜集所用到的方法和工具：

## whois

使用工具：(DiscoverBroDomain)[<https://github.com/coco413/DiscoverBroDomain]>
通过域名查询whois的邮箱，注册人,手机号

## 子域名

使用工具：[wydomain](https://github.com/ring04h/wydomain)

## 网络空间资产

使用Shodan API，一个批量化扫描工具：[Shodan_So](https://github.com/zev3n/Shodan_So)

## 网络取证工具包

使用 [CyberScan](https://github.com/medbenali/CyberScan)，可以分析数据包里，攻击者做了哪些渗透的动作

## Reference

[1]<https://zhuanlan.zhihu.com/p/77207658>
