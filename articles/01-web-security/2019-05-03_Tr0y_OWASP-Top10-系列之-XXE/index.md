---
title: OWASP Top10 系列之 XXE
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2019/05/03/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BXXE
published_at: '2019-05-03'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Web
- OWASP Top10
- XXE
summary: OWASP Top10 系列 - 注入 - XXE
license: 版权归原作者所有
content_hash: sha256:fef82e8dd66b57448609d572b580f41232634ecdc5dd425a629f8c93cd44a302
---

> **原文标题**：OWASP Top10 系列之 XXE
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2019/05/03/OWASP-Top10-%E7%B3%BB%E5%88%97%E4%B9%8BXXE>
> **发布日期**：2019-05-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

OWASP Top10 系列 - 注入 - XXE

## 原理

`XXE` 全称是 `XML 外部实体注入`。

### 一句话描述

- 甲方：对用户输入的 XML 未经过滤直接处理，导致恶意的外部实体时引发安全问题。
- 乙方：在 XML 中引入外部实体来构造 payload 的攻击方式。

## 利用

攻击点：任何接受 XML 并进行解析处理的的地方

### 组件

XML

### 类型

只有一种：https://www.tr0y.wang/2019/05/03/XXE指北/

### 工具

xcat：https://github.com/orf/xcat

## 防御

- 使用开发语言提供的禁用外部实体的方法
  以 PHP 为例，就是使用高版本的 `libxml`。其他语言可以参照[传送门🚪](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md)
- 过滤用户提交的 XML 数据
  尤其是 DTD 中的 `SYSTEM`、`PUBLIC`、`ENTITY`

  来呀快活呀

  ![](./images/01.webp)
