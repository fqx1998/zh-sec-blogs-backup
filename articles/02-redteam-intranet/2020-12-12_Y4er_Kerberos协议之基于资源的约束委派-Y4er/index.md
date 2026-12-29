---
title: Kerberos协议之基于资源的约束委派 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/kerberos-resource-based-constrained-delegation
published_at: '2020-12-12'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Kerberos
summary: 在之前的约束委派文章中提到，如果配置受约束的委派，必须拥有SeEnableDelegation特权，该特权是敏感的，通常仅授予域管理员。为了使用户/资源更加独立，Windows Server 2012中引入了基于资源的约束委派。基于资源的约束委派允许资源配置受信任的帐户委派给他们。
license: 版权归原作者所有
content_hash: sha256:ceac4189bab6cf5286d47cf6c850512cd351c3284d0cbac7cde4a66a59b6454d
---

> **原文标题**：Kerberos协议之基于资源的约束委派 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/kerberos-resource-based-constrained-delegation>
> **发布日期**：2020-12-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)

# Kerberos协议之基于资源的约束委派

在之前的约束委派文章中提到，如果配置受约束的委派，必须拥有SeEnableDelegation特权，该特权是敏感的，通常仅授予域管理员。为了使用户/资源更加独立，Windows Server 2012中引入了基于资源的约束委派。基于资源的约束委派允许资源配置受信任的帐户委派给他们。

Y4er2020年12月12日4 分钟阅读

[#Kerberos](/tags/Kerberos/)

文章目录

[理解资源约束委派](#理解资源约束委派)[实际利用 滥用MachineAccountQuota](#实际利用-滥用machineaccountquota)[参考](#参考)

在之前的约束委派文章中提到，如果配置受约束的委派，必须拥有SeEnableDelegation特权，该特权是敏感的，通常仅授予域管理员。为了使用户/资源更加独立，Windows Server 2012中引入了基于资源的约束委派。基于资源的约束委派允许资源配置受信任的帐户委派给他们。

## 理解资源约束委派

基于资源的约束委派和传统的约束委派非常相似，但是作用的方向实际上是相反的。引用[《Wagging the Dog: Abusing Resource-Based Constrained Delegation to Attack Active Directory》](https://shenaniganslabs.io/2019/01/28/Wagging-the-Dog.html)文中的图解。

![image.png](./images/01.webp)

传统的约束委派：在ServiceA的msDS-AllowedToDelegateTo属性中配置了对ServiceB的信任关系，定义了到ServiceB的传出委派信任。

资源约束委派：在ServiceB的msDS-AllowedToActOnBehalfOfOtherIdentity属性中配置了对ServiceA的信任关系，定义了从ServiceA的传入信任关系。

而重要的一点在于，资源本身可以为自己配置资源委派信任关系，资源本身决定可以信任谁，该信任谁。

在那篇文章中给出了一种利用环境。

![image.png](./images/02.webp)

1. 攻击者攻陷了一个有TrustedToAuthForDelegation标志位的账户(ServiceA)。
2. 攻击者拥有一个账户，该账户对ServiceB有权限，可以在ServiceB上配置资源约束委派。
3. 那么攻击者可以在ServiceB上配置从ServiceA到ServiceB的资源约束委派。
4. 攻击者使用S4U2Self模拟administrator向域控请求可转发的TGS
5. 然后将上一步的TGS通过S4U2Proxy模拟administrator向域控请求访问ServiceB的TGS。
6. 此时攻击者拿到了ServiceA->ServiceB的TGS。

## 实际利用 滥用MachineAccountQuota

1. 需要一个SPN账户，因为S4U2Self只适用于具有SPN的账户
2. 需要一个对目标机器有写入权限的账户GenericAll、GenericWrite、WriteProperty、WriteDacl等等都可以。

在域中有一个属性MachineAccountQuota，这个值表示的是允许域用户在域中创建的计算机帐户数，默认为10，这意味着我们如果拥有一个普通的域用户那么我们就可以利用这个用户最多可以创建十个新的计算机帐户，而计算机账户默认是注册RestrictedKrbHost/domain和HOST/domain这两个SPN的，所以第一个条件就满足了。

但当我们只是一个普通的域用户时，并没有权限（如GenericAll、GenericWrite、WriteDacl等）为服务修改msDS-AllowedToActOnBehalf OfOtherIdentity属性，不满足第二个条件。所以这里一般用的是中继，通过中继机器账户来修改该机器账户自身的msDS-AllowedToActOnBehalf属性。

ateam的[《这是一篇“不一样”的真实渗透测试案例分析文章》](https://blog.ateam.qianxin.com/post/zhe-shi-yi-pian-bu-yi-yang-de-zhen-shi-shen-tou-ce-shi-an-li-fen-xi-wen-zhang/)中对于基于资源的约束委派利用中，非常经典。

1. 首先通过webdav的xxe发送ntlm请求，实现中继webdav，因为是system权限，所以`webdav$`账户到手。
2. 然后通过密码喷洒拿到了一个普通域账号
3. 通过域账号添加了一个机器账户`evilpc$`
4. 通过xxe中继webdav到域控的ldap中，在webdav$机器上设置基于资源的约束委派（我改我自己）
5. 然后通过s4u发起从`evilpc$`到`webdav$`的资源约束委派请求，就有了webdav$的tgs。
6. 通过上一步申请的tgs ptt到`webdav$`

本地没环境，有机会再补上。

## 参考

感谢daiker师傅的一顿指点。这个东西写了很长一段时间，写完了还不是很明白，只是明白了ateam的那种利用场景，没参透有无别的场景，自己以后有空回过头来再看一下吧。

1. [这是一篇“不一样”的真实渗透测试案例分析文章](https://blog.ateam.qianxin.com/post/zhe-shi-yi-pian-bu-yi-yang-de-zhen-shi-shen-tou-ce-shi-an-li-fen-xi-wen-zhang/)
2. <https://daiker.gitbook.io/windows-protocol/kerberos/2>
3. <https://cloud.tencent.com/developer/article/1552171>
4. <https://shenaniganslabs.io/2019/01/28/Wagging-the-Dog.html>
5. <https://github.com/Kevin-Robertson/Powermad>

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**XXE到域控复现(基于资源的约束委派)**](/posts/xxe-to-dc-replay/)

[下一篇 →**Linux PAM后门：窃取ssh密码及自定义密码登录**](/posts/linux-backdoor-pam/)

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

[渗透测试](/categories/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/)2020年12月12日2 分钟阅读

## [Kerberos协议之约束委派](/posts/kerberos-constrained-delegation/)

概述 因为非约束委派的不安全性，约束委派应运而生。在2003之后微软引入了非约束委派，对Kerberos引入S4U，包含了两个子协议S4U2self、S4U2proxy。

[#Kerberos](/tags/Kerberos/)

[→](/posts/kerberos-constrained-delegation/)
