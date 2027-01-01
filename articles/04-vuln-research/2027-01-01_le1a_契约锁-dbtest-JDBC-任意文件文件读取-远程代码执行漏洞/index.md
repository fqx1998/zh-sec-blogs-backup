---
title: 契约锁 dbtest JDBC 任意文件文件读取 & 远程代码执行漏洞
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/20f7c031-1dd6-80e5-9c91-c325793a6c0e
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- Notion
- 博客
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:958ebd6f6be1cbc2d184aa4c89b28962e63ade45af5648a0d0616e7349586228
---

> **原文标题**：契约锁 dbtest JDBC 任意文件文件读取 & 远程代码执行漏洞
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/20f7c031-1dd6-80e5-9c91-c325793a6c0e>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2025-6-11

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

## 漏洞原理

漏洞点位于：com.qiyuesuo.setup.SetupController#dbtest()

这里默认采用Mysql驱动，获取各种参数后，构建出jdbcurl发起连接。经测试该接口是未授权的。

通过查看Database的枚举类型可知，可以选择如下驱动：

## 漏洞复现

### Mysql任意文件读取

启动一个恶意Mysql服务器，发送请求即可读取/etc/passwd文件

![notion image](./images/02.webp)

![notion image](./images/03.webp)

### PostgreSQL RCE

经过查看PostgreSQL的版本，发现是符合CVE-2022-21724的版本范围的

版本范围是：

那么起一个HTTP服务，放置一个恶意的xml文件：

Database的枚举类型构造如下

需要注意的是：

- db的值必须是全大写的，否则会400状态码

- POSTGRESQL会拼接port和dbname，所以需要在host末尾添加%26来截断

使用如下PoC发起请求

![notion image](./images/04.webp)

![notion image](./images/05.webp)

![notion image](./images/06.webp)

Loading...

← 返回上页↑ 回到顶部

[漏洞原理](#20f7c0311dd680b0809dc4113749b619)[漏洞复现](#20f7c0311dd6808b8e07de2070a8b01f)[Mysql任意文件读取](#20f7c0311dd6800fa94ce94c154308ee)[PostgreSQL RCE](#20f7c0311dd6802c9c0ffd6de7cb2bd5)
