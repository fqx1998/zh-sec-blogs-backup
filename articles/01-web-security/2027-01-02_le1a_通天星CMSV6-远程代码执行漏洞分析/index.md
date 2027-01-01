---
title: 通天星CMSV6 远程代码执行漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/GskyCMSV6
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- 通天星
- SQL注入
- RCE
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:f5e94890d3ddf3a5678dc4221eb7cfe6cba0c4c220a26e88bdb30d5bd32e4e84
---

> **原文标题**：通天星CMSV6 远程代码执行漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/GskyCMSV6>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2024-7-11

[通天星](/tag/%E9%80%9A%E5%A4%A9%E6%98%9F)[SQL注入](/tag/SQL%E6%B3%A8%E5%85%A5)[RCE](/tag/RCE)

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

漏洞入口在`HelpCenterController#loadAllUserInfo()`

![notion image](./images/02.webp)

这里通过`getRequestStringEx`方法获取name参数的值，然后传入`helpCenterService#loadAllUserInfo()`

先来看getRequestStringEx方法

通过request.getParameter并使用URLDecoder.decode对参数的值进行url解码了！

回过头来继续跟进到`helpCenterService#loadAllUserInfo()`

跟进到`helpCenterDao#loadAllUserInfo()`

这里将传入的name拼接SQL，构造SQL语句，传入`com.gpsCommon.service.impl.BaseServiceImpl#findByPage()`

这里构造了一个countSql，把countSql和原始SQL一起传入`paginationDao#getExtraByNativeSqlEx()`

继续跟进后发现，countSql和原始SQL都被在`action.doInHibernate(sessionToExpose)`中执行了。

跟进到`com.framework.web.dao.HibernatePaginationCallback#doInHibernate()`

![notion image](./images/03.webp)

![notion image](./images/04.webp)

这里默认pagination不为空的，而且countHql也不为空，最后只会执行countHql而不会执行Hql。

## **构造SQL语句**

![notion image](./images/05.webp)

![notion image](./images/06.webp)

这里可控的name在子查询当中，所以需要闭合`')`并且需要给子查询的结果一个别名

但是发现还有waf

![notion image](./images/07.webp)

## **WAF绕过**

### **方法一**

在SqlFilter里有对参数的SQL注入语句拦截

![notion image](./images/08.webp)

![notion image](./images/09.webp)

这里如果URL中出现downloadLogger.action则会返回false，添加`;downloadLogger.action`即可绕过。

但是单引号被html实体编码了，跟进获取参数的代码发现`getRequestStringEx`才用的request对象是`XssHttpServletRequestWrapperNew`

![notion image](./images/10.webp)

在`XssHttpServletRequestWrapperNew#getParameter()`中参数被html编码了

![notion image](./images/11.webp)

### **方法二**

还有一种绕过方式就是之前获取参数的时候有手动URL解码一次，这里二次编码即可绕过。

sping-mvc.xml配有拦截器

![notion image](./images/12.webp)

![notion image](./images/13.webp)

不以do结尾就返回true，所以加一个分号即可

![notion image](./images/14.webp)

## **写WebShell**

由于使用的自带的mysql，默认secure_file_priv为空，所以可以into outfile写文件。读写文件的目录在mysql/bin，使用../../tomcat/webapps/gpsweb/就可以定位到web路径

![notion image](./images/15.webp)

Loading...

← 返回上页↑ 回到顶部

[漏洞分析](#1ffe56473e084265b74422eeb93b6b40)[构造SQL语句](#73d0405ca5634bc2ac09720f74f740d6)[WAF绕过](#376c3764fe494eaa9d85d083e9e41db5)[方法一](#05711ea3c2014b81a961e68af764b185)[方法二](#299d53e116f54e10932a9567a583f68d)[写WebShell](#2ba5f1545f9c41ea9ca2c3ed8beca03d)
