---
title: Shiro 反序列化漏洞与 Java 反序列化
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/06/01/shiro-fan-xu-lie-hua-lou-dong-yu-java-fan-xu-lie-hua
published_at: '2026-06-01'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: shiro反序列化漏洞和Java反序列化 前言 最近在学习java安全，看到sh…
license: 版权归原作者所有
content_hash: sha256:eaf6f2fbad10ded87c5bc39837ea0e185155be0046602efbd0bff713c0c8a6ec
---

> **原文标题**：Shiro 反序列化漏洞与 Java 反序列化
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/06/01/shiro-fan-xu-lie-hua-lou-dong-yu-java-fan-xu-lie-hua>
> **发布日期**：2026-06-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年6月1日2026年6月1日[Java安全](https://grrchmy.cn/category/java/java%e5%ae%89%e5%85%a8/)

# shiro反序列化漏洞和Java反序列化

## 前言

最近在学习java安全，看到shiro反序列化，只觉得莫名有点熟悉。恍然，今年长城杯的半决赛下午的综合渗透就考了这个漏洞，那么开始吧。

## shiro-550

### 漏洞简介

这个漏洞的编号是`CVE-2016-4437`，`shiro-550`主要是由`shiro`的`rememberMe`内容反序列化导致的命令执行漏洞，造成的原因是默认加密密钥是硬编码在`shiro`源码中，任何有权访问源代码的人都可以知道默认加密密钥。于是攻击者可以创建一个恶意对象，对其进行序列化、编码，然后将其作为`cookie`的`rememberMe`字段内容发送，`Shiro` 将对其解码和反序列化，导致服务器运行一些恶意代码

特征就是cookie当中带有rememberMe关键字，修复建议就是不要使用默认的密钥，可以使用随机密钥。

### 原理

#### 什么是Shiro?

Shiro 通常指 **Apache Shiro**，它是一个 Java 安全框架，主要用于给应用程序提供 **身份认证、权限控制、会话管理、加密** 等安全能力。

作用身份认证 Authentication，授权 Authorization，会话管理 Session Management，加密 Cryptography。

主要用于处理系统中的 **登录认证、权限控制、会话管理和加密** 等安全问题。它可以帮助应用判断“用户是谁”以及“用户能做什么”。

Shiro 的核心包括 **Subject、SecurityManager 和 Realm**。Subject 表示当前用户；SecurityManager 是核心安全管理器；Realm 负责连接数据库，查询用户、角色和权限信息。用户登录时，Shiro 会通过 Realm 校验用户名和密码；访问资源时，再判断用户是否具备相应权限。相比 Spring Security，Shiro 更简单易上手，常用于后台管理系统、传统 Java Web 项目和中小型应用中。

#### Shiro服务器识别身份加解密处理的流程

（1）加密

1.用户使用账号密码进行登录，并勾选”Remember Me”。

2、Shiro验证用户登录信息，通过后，查看用户是否勾选了”Remember Me“。

3、若勾选，则将用户身份序列化，并将序列化后的内容进行AES加密，再使用base64编码。

4、最后将处理好的内容放于cookie中的rememberMe字段。

（2）解密

1、当服务端收到来自未经身份验证的用户的请求时，会在客户端发送请求中的cookie中获取rememberMe字段内容。

2、将获取到的rememberMe字段进行base64解码，再使用AES解密。

3、最后将解密的内容进行反序列化，获取到用户身份。

Key

AES加密的密钥Key被硬编码在代码里

于是可得到Payload的构造流程：

恶意命令–>序列化–>AES加密–>base64编码–>发送Cookie

## Shiro550和Shiro721的区别是什么

Shiro550只需要通过碰撞key，爆破出来密钥，就可以进行利用
Shiro721的ase加密的key一般情况下猜不到，是系统随机生成的，并且当存在有效的用户信息时才会进入下一阶段的流程所以我们需要使用登录后的rememberMe Cookie，才可以进行下一步攻击。

## Shiro-721反序列化漏洞（CVE-2019-12422）

shiro解决了密钥硬编码问题后，使用了`AES-CBC`加密方式，也就是说其他加解密过程没有变，但是漏洞的原因是因为加密能够被**Padding Oracle Attack** ，也就是说我们**不用找到密钥**就能够直接修改rememberMe字段，而这里需要注意的细节就是：
需要通过**已知 RememberMe** 密文 使用 Padding Oracle Attack 一点点`爆破`来达到篡改和构造恶意的反序列化密文来触发反序列化漏洞。
这也说明了为啥一定要有合法通过认证的cookie才能进行攻击，因为你要走到让他padding的那一步需要合法的身份认证
**因为加密算法可被攻击的原因导致可爆破解密后篡改数据就这么简单的理解即可。**

#### Padding Oracle Attack原理

Padding Oracle攻击可以在没有密钥的情况下加密或解密密文

Shiro Padding Oracle Attack（Shiro填充Oracle攻击）是一种针对Apache Shiro身份验证框架的安全漏洞攻击。Apache Shiro是Java应用程序中广泛使用的身份验证和授权框架，用于管理用户会话、权限验证等功能。

Padding Oracle Attack（填充Oracle攻击）是一种针对加密算法使用填充的安全漏洞攻击。在加密通信中，填充用于将明文数据扩展到加密算法块大小的倍数。在此攻击中，攻击者利用填充的响应信息来推断出加密算法中的秘密信息。

Shiro Padding Oracle Attack利用了Shiro框架中的身份验证过程中的一个漏洞，该漏洞允许攻击者通过填充信息的不同响应时间来确定身份验证过程中的错误。通过不断尝试不同的填充方式，攻击者可以逐步推断出加密秘钥，并最终获取访问权限。

参考：

[shiro反序列化漏洞原理分析以及漏洞复现 – FreeBuf网络安全行业门户](https://www.freebuf.com/articles/web/380382.html)

[Shiro-721—漏洞分析(CVE-2019-12422) – 竹等寒 – 博客园](https://www.cnblogs.com/dhan/p/18423531)

[SummerSec/ShiroAttack2: shiro反序列化漏洞综合利用,包含（回显执行命令/注入内存马）修复原版中NoCC的问题 https://github.com/j1anFen/shiro_attack](https://github.com/SummerSec/ShiroAttack2)

## 漏洞复现：

### 第三节长城杯半决赛综合渗透

**shiro_pkexec**

![image-20260601200116159](./images/02.webp)

出现了”RememberMe”很明显可能存在shrio-550漏洞，拿工具试试：

![image-20260601210609545](./images/03.webp)

用哥斯拉连接：

![image-20260601210634133](./images/04.webp)

成功！

[Shiro 反序列化漏洞与 Java 反序列化](https://grrchmy.cn/2026/06/01/shiro-fan-xu-lie-hua-lou-dong-yu-java-fan-xu-lie-hua/)
<https://grrchmy.cn/2026/06/01/shiro-fan-xu-lie-hua-lou-dong-yu-java-fan-xu-lie-hua/>

作者
:   清屿

发布于
:   2026年6月1日

更新于
:   2026年6月1日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#Shiro](https://grrchmy.cn/tag/shiro/)
[#反序列化](https://grrchmy.cn/tag/%e5%8f%8d%e5%ba%8f%e5%88%97%e5%8c%96/)
