---
title: 禅道二次SQL注入到RCE漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/zentao-sql-to-rce
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- 禅道
- 二次注入
- SQL注入
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:0ef4475363184d3704fdffdc4226c6a007e3befc2107a5196c5a12bd471adafc
---

> **原文标题**：禅道二次SQL注入到RCE漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/zentao-sql-to-rce>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2024-9-3

[禅道](/tag/%E7%A6%85%E9%81%93)[二次注入](/tag/%E4%BA%8C%E6%AC%A1%E6%B3%A8%E5%85%A5)[SQL注入](/tag/SQL%E6%B3%A8%E5%85%A5)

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

## 漏洞简介

禅道是一款由青岛易软天创网络科技有限公司开发的国产开源项目管理软件，旨在帮助团队高效管理项目、任务分配和团队协作。

在preference函数中会把键值对插入数据库配置，然后在router::setControlFile中,会从数据库中读取配置信息，如果修改edition和vision参数，将恶意SQL语句注入到数据库配置中。当访问特定URL触发router::setControlFile时就会触发SQL，造成二次注入。

## 影响版本

## 漏洞分析

### 注入点

在`zentao/framework/router.class.php#setControlFile()`中，当满足以下两个条件时，存在拼接SQL注入：`$this->config->vision`

- `$this->config->edition`不为`open`

- `moduleName`在`WORKFLOW`表中存在

`version`的值有两个来源：

1. 配置文件：来自`config.php`中的设置

2. 数据库：存储在`zt_config`表中

**配置文件加载过程**

在访问index.php的时候会创建应用实例，并根据配置文件初始化：

这里调用了`$this->loadMainConfig();`来加载配置文件

**从数据库加载用户配置**

在创建实例后，开始运行实例，在这个时候还从数据库中加载了配置

### 插入SQL语句至数据库

在 `module/my/control.php#preference()`中,系统直接将 POST 请求中的所有参数写入数据库配置,没有进行任何验证或过滤:

使用如下PoC即可将SQL语句插入`zt_config`

![notion image](./images/02.webp)

### 触发SQL注入

app实例跑起来之后，下面是路由解析的流程

这里以`-`为分隔符，分割`module`和`method`

![notion image](./images/03.webp)

继续跟进`setControlFile()`，由于app创建时传入的`className`为`router`

所以这里会进入到子类`/framework/router.class.php`的重载方法，也就来到了注入点。此时只需要寻找一个在WORKFLOW中存在的模块访问即可

![notion image](./images/04.webp)

![notion image](./images/05.webp)

### 命令执行

拿到后台账户权限后，可以添加定时任务。当任务类型为system时，将会调用系统命令

![notion image](./images/06.webp)

![notion image](./images/07.webp)

然后把执行结果存入日志了

这里的$task任务来源于`zt_queue`

![notion image](./images/08.webp)

## 漏洞复现

Loading...

← 返回上页↑ 回到顶部

[漏洞简介](#3b42ce3773ad40a19baa8fd688a31aad)[影响版本](#a91c192e70b9472e864256089a9f919c)[漏洞分析](#f16786033d7e412bb1a13b78b6c125d5)[注入点](#7ae6b170d6254485a30606453adb8ee8)[插入SQL语句至数据库](#c5d0c3fce9a44c03b719cd2de58dec0e)[触发SQL注入](#553d36691615482896314c96c4d89c80)[命令执行](#3c5bd2d0baa64ed8a435f5b8c6439769)[漏洞复现](#7773dcf15eef4fa4ad0d54d19e8cbb9e)
