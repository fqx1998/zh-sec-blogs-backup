---
title: CTF Web XSS攻击
author: R1ck Liu
blog_name: R1ck's Portal
blog_url: https://rickliu.com/
source_url: https://rickliu.com/posts/a179a17711ea
published_at: '2023-09-24'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
- Web安全
- XSS
- 前端安全
- 安全笔记
summary: XSS 攻击基础学习笔记，整理反射型、存储型和 DOM 型 XSS 的触发过程、风险边界与防护措施。
license: 版权归原作者所有
content_hash: sha256:250157a1698df37f5e1ab77d540d27b38e8233a19d2a63b7be97fd714cd51247
---

> **原文标题**：CTF Web XSS攻击
> **作者 / 博客**：R1ck Liu（[R1ck's Portal](https://rickliu.com/)）
> **原文链接**：<https://rickliu.com/posts/a179a17711ea>
> **发布日期**：2023-09-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## XSS漏洞原理

XSS全称：跨站脚本(Cross Site Scripting)

攻击者会向web页面(input表单、URL、留言版等位置)插入恶意JavaScript代码，导致管理员/用户访问时触发，从而达到攻击者的目的。

主要原因还是服务器对用户提交的数据过滤不严，导致浏览器把用户的输入当成了JS代码并直接返回给客户端执行，从而实现对客户端的攻击目的。

事实上该漏洞在实战中还是需要搭配其他攻击手段来使用，单独利用XSS漏洞可能只能获取用户的Cookie资料

## 漏洞类型

| XSS类型 | 存储型 | 反射型 | DOM型 |
| --- | --- | --- | --- |
| **触发过程** | 1. 黑客构造XSS脚本 2. 正常用户访问携带XSS脚本的页面 | 正常用户访问携带XSS脚本的URL | 正常用户访问携带XSS脚本的URL |
| **数据存储** | 数据库 | URL | URL |
| **谁来输出** | 后端Web应用程序 | 后端Web应用程序 | 前端JavaScript |
| **输出位置** | HTTP响应中 | HTTP响应中 | 动态构造的DOM节点 |
| **是否持久** | 是 | 否 | 否 |

## 漏洞防御

1. 对输入和URL参数进行过滤(白名单和黑名单)
   检查用户输入的数据中是否包含一些特殊字符，如<、>、’、“等，发现存在特殊字符，将这些特殊字符过滤或者编码。
2. HTML实体编码
   字符串js编码转换成实体html编码的方法（防范XSS攻击）
   <https://www.cnblogs.com/dearxinli/p/5466286.html>
3. 对输出内容进行编码
   在变量输出到HTML页面时，可以使用编码或转义的方式来防御XSS攻击。
4. 消除危险插点

   应尽量避免直接在现有的JavaScript中插入用户可控的数据；

   如果标签属性接受URL作为它的值，应避免嵌入用户的输入；
5. 设置set-cookie为httponly或secure
