---
title: Kerberos协议之PAC及MS14-068 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/kerberos-pac
published_at: '2020-11-12'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Kerberos
summary: PAC在其中出现的节点为ASREP和APREP。在ASREP中，KDC返回的tgt票据中包含了PAC。
license: 版权归原作者所有
content_hash: sha256:5fcfafc25c5eb760442bd4ececf6454886c5876fb3ad98ded5701363076249d7
---

> **原文标题**：Kerberos协议之PAC及MS14-068 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/kerberos-pac>
> **发布日期**：2020-11-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# Kerberos协议之PAC及MS14-068

PAC在其中出现的节点为ASREP和APREP。在ASREP中，KDC返回的tgt票据中包含了PAC。

Y4er2020年11月12日3 分钟阅读

[#Kerberos](/tags/Kerberos/)

文章目录

[PAC介绍](#pac介绍)[MS14-068](#ms14-068)[kekeo](#kekeo)[impacket](#impacket)[pykek](#pykek)[参考](#参考)

## PAC介绍

介绍PAC之前，先重新捋一捋Kerberos协议的流程

1. AS_REQ Client使用自己的hash加密时间戳发送给kdc请求TGT
2. AS_REP kdc使用Client Hash解密验证时间戳，如果正确则就返回用krbtgt hash加密的TGT票据
3. TGS_REQ Client使用TGT票据向KDC发起针对指定服务的TGS_REQ请求
4. TGS_REP KDC使用krbtgt hash解密tgt票据，如果解密正确则返回特定服务hash加密的tgs票据
5. AP_REQ Client使用TGS票据请求特定服务
6. AP_REP 特定服务使用自己的hash解密，如果验证正确向KDC发送TGS票据询问该Client是否有权限访问自身服务。

PAC在其中出现的节点为AS_REP和AP_REP。在AS_REP中，KDC返回的tgt票据中包含了PAC。

![image.png](./images/01.webp)

在AP_REP中，服务解密验证正确后将PAC发送给KDC，KDC根据PAC的值来判断用户是否有权限访问该服务。

**而在TGS_REP中，不管Client是否有权限访问特殊服务，只要Client发送的TGT票据是正确的，那么就会返回服务hash加密的tgs票据，这也是kerberoating利用的原因。换而言之，不管你是什么用户，只要你的hash正确，那么就能请求域内任意服务的TGS票据。**

krbtgt服务的密码是随机生成的，就别想了。

PAC的结构看不懂，见daiker师傅文章吧。这里介绍下因为pac引发的高危漏洞MS14-068

## MS14-068

以下内容摘抄自[《深入解读MS14-068漏洞：微软精心策划的后门？》](https://www.freebuf.com/vuls/56081.html)

1. 在KDC机构对PAC进行验证时，对于PAC尾部的签名算法，虽然原理上规定必须是带有Key的签名算法才可以，但微软在实现上，却允许任意签名算法，只要客户端指定任意签名算法，KDC服务器就会使用指定的算法进行签名验证。
2. PAC没有被放在TGT中，而是放在了TGS_REQ数据包的其它地方。但可笑的是，KDC在实现上竟然允许这样的构造，也就是说，KDC能够正确解析出没有放在其它地方的PAC信息。
3. 只要TGS_REQ按照刚才漏洞要求设置，KDC服务器会做出令人吃惊的事情：它不仅会从Authenticator中取出来subkey把PAC信息解密并利用客户端设定的签名算法验证签名，同时将另外的TGT进行解密得到SessionKeya-kdc；
4. 在验证成功后，把解密的PAC信息的尾部，重新采用自身Server_key和KDC_key生成一个带Key的签名，把SessionKeya-kdc用subkey加密，从而组合成了一个新的TGT返回给Client-A

### kekeo

直接打，需要一个域账户。

![image.png](./images/02.webp)

### impacket

goldenPac.py windows的在 <https://github.com/maaaaz/impacket-examples-windows> 下载

![image.png](./images/03.webp)

### pykek

<https://github.com/SecWiki/windows-kernel-exploits/tree/master/MS14-068>

exe和python版本，演示py的版本。

![image.png](./images/04.webp)

拼接domain sid和域用户id

```
S-1-5-21-514356739-3204155868-1239341419-1111
```

生成tgt票据

![image.png](./images/05.webp)

ptt过去

![image.png](./images/06.webp)

## 参考

1. <https://daiker.gitbook.io/windows-protocol/kerberos/3>
2. <https://github.com/SecWiki/windows-kernel-exploits/tree/master/MS14-068>
3. <https://github.com/mubix/pykek>
4. <https://gist.github.com/TarlogicSecurity/2f221924fef8c14a1d8e29f3cb5c5c4a>

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**Kerberos协议之黄金票据和白银票据**](/posts/kerberos-golden-ticket-and-silver-ticket/)

[下一篇 →**TGS_REQ & TGS_REP所存在的安全问题**](/posts/tgs_req-and-tgs_rep-security-issues/)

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
