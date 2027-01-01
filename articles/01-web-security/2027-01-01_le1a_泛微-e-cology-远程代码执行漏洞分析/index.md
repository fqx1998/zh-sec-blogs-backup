---
title: 泛微 e-cology 远程代码执行漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/weaver-e-cology-jdbc
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- 泛微
- JDBC
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:a6c5ebeee1d46f523361882b12a43f9de85722f185cc12df8454f00e8adfd3aa
---

> **原文标题**：泛微 e-cology 远程代码执行漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/weaver-e-cology-jdbc>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2024-9-3

[泛微](/tag/%E6%B3%9B%E5%BE%AE)[JDBC](/tag/JDBC)

type

status

date

slug

summary

tags

category

icon

password

AI summary

文章首发自[先知社区](https://xz.aliyun.com/t/15402)

## **漏洞分析**

这个漏洞是一个前台身份验证绕过加上后台JDBC注入的组合漏洞。首先来分析一下这个身份验证绕过漏洞。

### **serviceTicketId**

漏洞代码位于`com.weaver.passport.controller.RestLoginController#appThirdLogin()`

跟进到

![notion image](./images/02.webp)

该方法会根据传入的`loginType`参数获取对应的`CasLoginEnum`。如果当前没有可用的票据(ticket),则会使用传入的`username`创建一个新的`TicketGrantingTicket`。

![notion image](./images/03.webp)

![notion image](./images/04.webp)

在`authenticateInternal`方法中,会根据相应的条件获取用户的相关信息。

最后在appThirdLogin中生成serviceTicketId

### **EteamsId**

在获取到 `serviceTicketId` 之后,可以通过调用 `PassportLoginController#generateEteamsId()` 方法来获取 `EteamsId`。

> 在泛微 e-cology 10 中,EteamsId 是一种用于会话管理的机制,类似于其他 Web 应用程序中的 Session ID 或 Cookie。

![notion image](./images/05.webp)

这里返回了 `EteamsId`,它是通过将 `loginType` 和 `serviceTicketId` 的 MD5 值拼接而成的。在补丁中,已经无法通过该接口获取 `EteamsId` 了。
不过,该代码给出了构造 `EteamsId` 的方式,最初我们以为可以手动伪造。但经过测试发现,这并不可行。原因是 `this.securityContextCache.put(tokenId, context)` 将 `EteamsId` 存储到了上下文环境中,而手动构造的 `EteamsId` 没有经历这一步,因此无法通过校验。

### **JDBC Attack**

漏洞点在`DataConnController#testConnByBasePassword()`

跟进到`testConn()`

继续跟进

![notion image](./images/06.webp)

该方法会根据`DbType`参数来判断使用哪种数据库驱动。如果相应的驱动尚未加载,它还会通过反射的方式动态获取并实例化该驱动。随后,它会采用 JDK 自带的`DriverManager.getConnection()`方法建立数据库连接。这种方式不需要显式声明数据库驱动,而是由 JDBC URL 来决定使用哪种驱动,但前提是该驱动类已经被成功加载。

这里可以利用的点有很多，可以打mysql、db2等，但这两种都需要出网才能利用。

#### **mysql**

这里存在 MySQL5.x版本，可以利用它来读取文件。同时,如果存在合适的反序列化漏洞链,也能RCE

![notion image](./images/07.webp)

#### **db2**

由于新版本 ec10 中使用的 JDK 版本为 8u201,因此需要借助`javax.el.ELProcessor#eval`

方法来绕过一些限制。

![notion image](./images/08.webp)

![notion image](./images/09.webp)

#### **H2**

更加优雅的利用方式就是通过加载 H2 数据库驱动来实现无需出网的利用。虽然在当前的环境中无法直接加载 H2 驱动，但我们可以寻找其他的方法加载h2驱动：`IaAuthclientController#save()`

![notion image](./images/10.webp)

构造如下格式的数据包即可加载h2数据库驱动

此时我们就可以利用h2数据库执行任意Java代码了，这里dbType任意即可。

Loading...

← 返回上页↑ 回到顶部

[漏洞分析](#60d820e58c3940318ed8369c260b3e71)[serviceTicketId](#563bfced9a1f4b18948f4e23e7fcd21f)[EteamsId](#f14083af39f741239723b82a98cac39f)[JDBC Attack](#9e5ede8ee4dd48768013ac9e574adbcd)[mysql](#e5bd3fd776594efe950fdcb12d6c6cb2)[db2](#c339cfb76a954c399eeff30c5387993c)[H2](#3481c8744cab4899afc7cfb1098eb232)
