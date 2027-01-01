---
title: 蓝凌EKP 远程代码执行漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/ekp
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- 蓝凌
- RCE
- Bsh
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:56022f1c147a0af73163cbabc5574bb25c3e11af11a29d38899aa3303fbca821
---

> **原文标题**：蓝凌EKP 远程代码执行漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/ekp>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2024-6-26

[蓝凌](/tag/%E8%93%9D%E5%87%8C)[RCE](/tag/RCE)[Bsh](/tag/Bsh)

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

文章首发自[先知社区](https://xz.aliyun.com/t/15006)

## **漏洞描述**

某凌 EKP 由深圳市某凌软件股份有限公司开发，是一款面向中小企业的移动化智能办公产品。

该系统存在远程命令执行漏洞，攻击者能够借助 `sysUiComponent` 接口的 `replaceExtend` 方法，把 `dataxml.jsp`后台命令执行漏洞转化为前台命令执行漏洞。

## **影响版本**

## **漏洞分析**

### **前置漏洞**

该漏洞属于后台 dataxml.jsp 远程命令执行的前台绕过版本，接下来先介绍一下此后台漏洞的原理。

![notion image](./images/02.webp)

在此处执行了 `treeBean` 的 `getDataList` 方法，并传入了请求的参数。而 `SysFormulaSimulateByJS` 类继承了 `IXMLDataBean`，其 getDataList 方法如下：

![notion image](./images/03.webp)

通过 `FormulaParser#parseValueScript()` 执行了传入的 script 脚本，尽管禁用了 unicode 以及一些黑名单，但未禁用 `Runtime.exec` 和 `ProcessBuilder`，所以仍然能够执行命令。

![notion image](./images/04.webp)

这种利用 bsh 的打法还有许多接口可用，在此不逐一举例，更多详情见：[LandrayEkpAudit](https://github.com/ax1sX/SecurityList/blob/main/Java_OA/LandrayEkpAudit.md)

### **漏洞绕过**

这个洞后来加了权限校验(WEB-INF/KmssConfig/sys/authentication/spring.xml)，匿名用户仅允许访问以下接口：

还有一种打法是通过custom.jsp去SSRF打dataxml.jsp。不过这里也已经无法利用了。

在该系统V16版本中，引入了`SysUiComponent`，并且在`design.xml`(WEB-INF/KmssConfig/sys/ui/design.xml)和`spring.xml`中忘记添加鉴权，导致可调用`SysUiComponentAction#getThemeInfo`进行文件上传。

这次漏洞的绕过方式是通过`SysUiComponentAction#replaceExtend()`将`dataxml.jsp`所在目录的文件复制到可访问的目录。

> 借助这个漏洞，我们能够将其移动至无需鉴权的位置，也就是配置中的静态资源或者匿名路径所在之处。

![notion image](./images/05.webp)

继续跟进，调用的是`SysUiComponentService#replaceExtend()`

![notion image](./images/06.webp)

这里获取两个参数的值，删除extendId目录，然后将folderName目录的文件复制过来。

![notion image](./images/07.webp)

继续跟进copyDirectory得到：

继续跟进

最后通过`Files.copy`将一个目录及其内容递归地复制到另一个目录。

### **路由分析**

通过分析配置文件 `/WEB-INF/KmssConfig/sys/ui/spring-mvc.xml`，我们可以得出以下结论：

访问方式

- **URL**: `/sys/ui/sys_ui_component/sysUiComponent.do`

- **类**: `com.landray.kmss.sys.ui.actions.SysUiComponentAction`

调用特定方法

要调用 `SysUiComponentAction` 类中的 `replaceExtend()` 方法，需要在URL中添加 `method` 参数

接下来如何构造PoC就很清晰了，只需要将`dataxml.jsp`所在的目录`/sys/common`通过目录穿越复制到匿名用户可访问的Web目录即可。

执行命令

Loading...

← 返回上页↑ 回到顶部

[漏洞描述](#5548d1f3d5ba4695aa6d42a1d4441cb1)[影响版本](#983940e3b32143dcac5345c8db5d17c3)[漏洞分析](#88b0545f0a36459590db982f05167399)[前置漏洞](#cacfbe6324c242beab39e52dc0d8a965)[漏洞绕过](#e4ba653a308a4d7db9fb27c81daf3feb)[路由分析](#d8721d60cd58462b8f5e7cb9ca70c49e)
