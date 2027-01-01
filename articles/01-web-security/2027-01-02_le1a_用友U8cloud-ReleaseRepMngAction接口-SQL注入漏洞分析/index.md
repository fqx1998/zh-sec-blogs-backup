---
title: 用友U8cloud ReleaseRepMngAction接口 SQL注入漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/U8cloud-ReleaseRepMngAction
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- 用友
- SQL注入
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:576bd4c5c426630bdd3c6b44a4d7f4291cfee21a7dc0785cedb131f8a9433d20
---

> **原文标题**：用友U8cloud ReleaseRepMngAction接口 SQL注入漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/U8cloud-ReleaseRepMngAction>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2024-7-12

[用友](/tag/%E7%94%A8%E5%8F%8B)[SQL注入](/tag/SQL%E6%B3%A8%E5%85%A5)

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

## **漏洞分析**

根据官网给出的补丁可以迅速定位到漏洞点位于：`pubiufoiufoserver.jar!nc.ui.iufo.release.ReleaseRepMngAction#updateDelFlag()`

![notion image](./images/02.webp)

这里对`getTableSelectedIDs()`获取的参数值逐个传入SQL注入的WAF检查，下面是修复前的代码。

通过`this.getTableSelectedIDs()`获取`TableSelectedID`参数的值，以逗号分隔，返回字符数组。

跟进`updateRelRepDelFlag()`

继续跟进

![notion image](./images/03.webp)

这里把传入的字符数组拼接成SQL语句，规则如下：

- 最前面和最后面添加`(`和`)`

- 把数组每个值添加单引号，然后以逗号分隔再拼起来

那么传入`1`进去，得到`('1')`，传入进去`1,2`进去，得到的是`('1','2')`

## **构造SQL语句**

通过`')`闭合最左边的单引号和括号，然后`1=DBMS_PIPE.RECEIVE_MESSAGE(1,5)`改为`1=DBMS_PIPE.RECEIVE_MESSAGE('1,5')`闭合中间的2个单引号，最后`--空格`注释最后面的`')`

传入`TableSelectedID=1') and 1=DBMS_PIPE.RECEIVE_MESSAGE('1,5')--` 得到的SQL语句是

![notion image](./images/04.webp)

![notion image](./images/05.webp)

## **路由分析**

用友U8cloud的Action类都由`com.ufida.web.action.ActionServlet`处理，通过`?action=nc.ui.iufo.release.ReleaseRepMngAction&method=updateDelFlag`来确定具体的Action和方法。具体调用过程不再分析。

调用堆栈如下：

最终PoC如下：

![notion image](./images/06.webp)

成功延时注入！

Loading...

← 返回上页↑ 回到顶部

[漏洞分析](#d4b46c9f7da94010bd51d63ad0a982a0)[构造SQL语句](#baff422aaa5f4949ad76ee070a71f2a8)[路由分析](#ba5a7fced74d4910bde8f7a606bc9781)
