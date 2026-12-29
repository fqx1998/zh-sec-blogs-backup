---
title: TGS_REQ & TGS_REP所存在的安全问题 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/tgs_req-and-tgs_rep-security-issues
published_at: '2020-11-12'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Kerberos
summary: Pass The Ticket 两个步骤全是通过ASREQ拿到的票据进行验证，那么完全可以只用这张票据来进行横向。
license: 版权归原作者所有
content_hash: sha256:1a76abaad307a35e5ecb274b0cbc068847973c237f53949b8fff64fac7ee3580
---

> **原文标题**：TGS_REQ & TGS_REP所存在的安全问题 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/tgs_req-and-tgs_rep-security-issues>
> **发布日期**：2020-11-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# TGS_REQ & TGS_REP所存在的安全问题

Pass The Ticket 两个步骤全是通过ASREQ拿到的票据进行验证，那么完全可以只用这张票据来进行横向。

Y4er2020年11月12日1 分钟阅读

[#Kerberos](/tags/Kerberos/)

文章目录

[Pass The Ticket](#pass-the-ticket)[白银票据](#白银票据)[后文](#后文)

## Pass The Ticket

两个步骤全是通过AS_REQ拿到的票据进行验证，那么完全可以只用这张票据来进行横向。

mimikatz使用

```
sekurlsa::tickets /export  // 导出本机票据
kerberos::list  // 查看本机票据
kerberos::purge  // 清除本机所有票据
kerberos::ptt c:\[0;86e204]-2-0-60a00000-Administrator@krbtgt-TEST.LOCAL.kirbi  // 导入票据
```

![image.png](./images/01.webp)

这里需要注意：我当前是win7普通本地管理员用户，mimikatz是用管理员权限起来的，那么在普通权限的cmd中klist是看不到mimikatz导入的票据的。踩了个大坑。

## 白银票据

放到后面和黄金票据一起说。

## 后文

因为没有搭建好委派的环境，而且理解的非常不透彻，所以下面的几部分都拖一拖。

1. kerberosting
2. 非约束委派
3. 约束委派
4. 基于资源的约束委派攻击

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**Kerberos协议之PAC及MS14-068**](/posts/kerberos-pac/)

[下一篇 →**Kerberos协议之TGS_REQ & TGS_REP**](/posts/kerberos-tgs_req-and-tgs_rep/)

Continue reading

## 相关文章

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2020年12月22日3 分钟阅读

## [Kerberos Bronze Bit Attack 绕过约束委派限制](/posts/kerberos-bronze-bit-attack/)

Kerberos Bronze Bit Attack又称Kerberos青铜比特攻击，由国外netspi安全研究员Jake Karnes发现的漏洞，并且申请了CVE-2020-17049编号。

[#Kerberos](/tags/Kerberos/)

[→](/posts/kerberos-bronze-bit-attack/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2020年12月12日3 分钟阅读

## [XXE到域控复现(基于资源的约束委派)](/posts/xxe-to-dc-replay/)

概述 本文主要复现该文章中XXE中继的部分，主要利用的技术为通过XXE实现NTLM中继从而添加基于资源约束委派，最后拿到webdav的TGS票据。

[#Kerberos](/tags/Kerberos/)

[→](/posts/xxe-to-dc-replay/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2020年12月12日4 分钟阅读

## [Kerberos协议之基于资源的约束委派](/posts/kerberos-resource-based-constrained-delegation/)

在之前的约束委派文章中提到，如果配置受约束的委派，必须拥有SeEnableDelegation特权，该特权是敏感的，通常仅授予域管理员。为了使用户/资源更加独立，Windows Server 2012中引入了基于资源的约束委派。基于资源的约束委派允许资源配置受信任的帐户委派给他们。

[#Kerberos](/tags/Kerberos/)

[→](/posts/kerberos-resource-based-constrained-delegation/)
