---
title: Kerberos协议之TGS_REQ & TGS_REP | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/kerberos-tgs_req-and-tgs_rep
published_at: '2020-11-12'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Kerberos
summary: 配置以下Kerberos发包工具。把ASREP的票据导入，同样勾上RC4加密。
license: 版权归原作者所有
content_hash: sha256:8bd41184b9d70843275e2f7e91eefe0ebbd11641583a4e55253d2b5552a31c0c
---

> **原文标题**：Kerberos协议之TGS_REQ & TGS_REP | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/kerberos-tgs_req-and-tgs_rep>
> **发布日期**：2020-11-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# Kerberos协议之TGS_REQ & TGS_REP

配置以下Kerberos发包工具。把ASREP的票据导入，同样勾上RC4加密。

Y4er2020年11月12日2 分钟阅读

[#Kerberos](/tags/Kerberos/)

文章目录

[接上文](#接上文)[TGS_REQ](#tgs_req)[TGS_REP](#tgs_rep)[参考](#参考)

继续Kerberos协议

## 接上文

前面解释了AS_REQ & AS_REP，在AS_REP中，kdc返回了使用krbtgt hash加密的tgt票据。在TGS_REQ & TGS_REP阶段，就是client拿着AS_REP获得的tgt票据去KDC换可以访问具体服务的tgs票据，然后再使用TGS票据去访问具体的服务。这一阶段，微软引进了两个扩展S4U2SELF和S4U2PROXY。

配置以下Kerberos发包工具。把AS_REP的票据导入，同样勾上RC4加密。

![image.png](./images/01.webp)

发包

![image.png](./images/02.webp)

## TGS_REQ

在TGS_REQ请求中需要ap-req字段

![image.png](./images/03.webp)

这部分包含了tgt里的信息，kdc以此校验tgt，正确则返回tgs票据。

PA_FOR_USER字段

![image.png](./images/04.webp)

类型是S4U2SELF，值是一个唯一的标识符，该标识符指示用户的身份。该唯一标识符由用户名和域名组成。

![image.png](./images/05.webp)

S4U2proxy 必须扩展PA_FOR_USER结构，指定服务代表某个用户(图片里面是administrator)去请求针对服务自身的kerberos服务票据。

PA_PAC_OPTIONS字段

![image.png](./images/06.webp)

类型是 PA_PAC_OPTIONS，值是以下flag的组合

1. Claims(0)
2. Branch Aware(1)
3. Forward to Full DC(2)
4. Resource-based Constrained Delegation (3)

微软的MS-SFU 2.2.5， S4U2proxy 必须扩展PA-PAC-OPTIONS结构。
如果是基于资源的约束委派，就需要指定Resource-based Constrained Delegation(RBCD)位。

req-body

![image.png](./images/07.webp)

sname指要请求的服务名，tgs的票据是由该服务用户的hash加密的。如果该服务名为krbtgt，那么tgs的票据可以当tgt用。

AddtionTicket：附加票据，在S4U2proxy请求里面，既需要正常的TGT，也需要S4U2self阶段获取到的TGS，那么这个TGS就添加到AddtionTicket里面。

![image.png](./images/08.webp)

## TGS_REP

![image.png](./images/09.webp)

ticket字段是tgs票据，用于下一步的AP_REQ认证。ticket中的enc_part是使用服务账户的hash加密的，如果有服务账户的hash，就可以自己签发一个给任意用户的tgs票据(白银票据)。

最后一个enc_part可以解密，其中的session_key用作下一阶段的认证密钥。

![image.png](./images/10.webp)

挖坑，S4U2SELF、S4U2PROXY和委派暂时放后面说。(等我看懂)

## 参考

1. <https://daiker.gitbook.io/windows-protocol/kerberos/2>

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**TGS_REQ & TGS_REP所存在的安全问题**](/posts/tgs_req-and-tgs_rep-security-issues/)

[下一篇 →**AS_REQ & AS_REP引出的安全问题**](/posts/as_req-and-as_rep-security-issues/)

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
