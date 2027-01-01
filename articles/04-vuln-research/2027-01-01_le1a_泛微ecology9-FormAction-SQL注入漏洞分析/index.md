---
title: 泛微ecology9 FormAction SQL注入漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/weaver-ec9-formaction-sqli
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- SQL注入
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:1cbaf8726e4112fa394b973a02fcb59645f560240b331b17df2f5b8e34df12b2
---

> **原文标题**：泛微ecology9 FormAction SQL注入漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/weaver-ec9-formaction-sqli>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2025-5-9

[SQL注入](/tag/SQL%E6%B3%A8%E5%85%A5)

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

### 注入点分析

入口点在于/mobilemode/mobile/server.jsp和/mobilemode/Action.jsp

这里反射获取invoker类，然后判断是否为BaseMobileAction的子类，然后实例化并调用execute_proxy()

遍历获取带有@ActionMapping 注解的方法，如果找到的注解中的 name 属性值与当前请求的 action 名称相匹配，就会调用该方法。

在BaseMobileAction的子类中，有一个FormAction，在它的parseDefaultValueAction中，获取了content参数的值

在经过AES解密后

最终执行了SQL，在这个过程中content的值是可控的。只需要知道AES的密钥即可构造恶意请求。

### AES密钥分析

解密过程入口

密钥获取流程

首先从数据库中加载配置获取所有键值对，然后加载到内存缓存和Redis缓存。然后再调用getSecurityKey()取security.key

如果内存缓存和Redis缓存都为空时，才会从配置文件中获取security.key，并更新数据库，然后调用setConfig()同步更新内存和Redis缓存。

![notion image](./images/02.webp)

### 数据库中的security.key从何而来？

在SecurityRuleInitMobileConfig中，对于security.key进行了初始化

1. 首先查询数据库中是否存在security.key

2. 如果存在且有效，则标记数据库初始化成功

3. 如果不存在或为空：

1. 生成新的随机UUID的前16位作为密钥
2. 更新数据库中的值
3. 记录初始化结果

4. 然后检查配置文件中是否已有密钥

5. 如果配置文件中没有密钥：

1. 将生成的随机密钥写入配置文件
2. 记录配置文件初始化结果

> 这其实有概率导致数据库和配置文件的密钥不一致

![notion image](./images/03.webp)

### 漏洞复现

读取数据库中的密钥：

![notion image](./images/04.webp)

然后使用以下脚本构造加密content，脚本来自于@lipuhua

![notion image](./images/05.webp)

感觉是有点鸡肋在的....security.key不是硬编码，需要结合文件读取才能利用。

Loading...

← 返回上页↑ 回到顶部

[注入点分析](#1ee7c0311dd680d59e5afc06256804ad)[AES密钥分析](#1ee7c0311dd680d6a3efea751a2bdb76)[数据库中的security.key从何而来？](#1ee7c0311dd68084b992db3daa0e36c2)[漏洞复现](#1ee7c0311dd680e8a627ff0926ae4bb1)
