---
title: Apache Struts2 文件上传绕过（S2-067）
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/s2-067
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- Struts2
- 变量覆盖
- 文件上传
- 参数绑定
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:9586bbef269e93121068a8302fc38f61dd290a98ceb491f63acf163a1c7a7c74
---

> **原文标题**：Apache Struts2 文件上传绕过（S2-067）
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/s2-067>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2024-12-16

[Struts2](/tag/Struts2)[变量覆盖](/tag/%E5%8F%98%E9%87%8F%E8%A6%86%E7%9B%96)[文件上传](/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0)[参数绑定](/tag/%E5%8F%82%E6%95%B0%E7%BB%91%E5%AE%9A)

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

## 前言

在S2-066中，`FileUploadInterceptor`采用的`HttpParameters.create()`创建参数，由于大小写不敏感。导致`FileUploadName`与`fileUploadName`属于不同的参数，在`ParametersInterceptor#setParameters`调用了`acceptableParametersparams.entrySet().iterator()`分别存入`TreeMap`中，在`TreeMap`中,键(key)的排序是大小写敏感的，所以大写数字会排在小写字母之前。

![notion image](./images/02.webp)

而最后使用 OGNL 表达式调用 setter 方法对变量赋值，OGNL 在查找 setter 方法时,会自动把属性名第一个字母变成大写,然后查找 setXxx() 这样的方法。

例如,如果你有一个属性名为 `name`,那么 OGNL 会查找 `setName()` 方法。在这个过程中,不管 `name` 在 OGNL 表达式中是大写还是小写,都可以正确找到 `setter` 方法。导致最后受到严格限制的`FileUploadName`会被`fileUploadName`变量覆盖。在补丁中，对`HttpParameters.create()`做了修改，变成了大小写不敏感了。

为什么不敏感就不能利用了呢？不敏感，那么在`FileUploadInterceptor`中，恶意的`fileUploadName`是一开始初始化的，最早存入`org.apache.struts2.ActionContext.parameters`而在这里会被正常的`FileUploadName`替代（先删除后存入）。

## **漏洞分析**

在Struts2框架中，OGNL表达式提供了一种强大的方式来访问和操作当前请求上下文中的数据。其中，`top`属性是一个重要的概念，它代表了当前OGNL上下文中的根对象。通过使用`top`属性，我们可以轻松获取当前栈中的Action对象，并利用参数绑定机制动态地修改参数值。

我这里的环境上传参数为`upload`，变量名为`uploadFileName`。

通过`https://www.cnblogs.com/Syria/p/6671273.html`可知

![notion image](./images/03.webp)

使用`top.uploadFileName`可以获取栈顶对象的`uploadFileName`变量，并动态修改值。

断点打在`FileUploadInterceptor#intercept`，查看是如何获取的`FileName`

![notion image](./images/04.webp)

这里继续跟进`multiWrapper.getFileNames`

![notion image](./images/05.webp)

![notion image](./images/06.webp)

这里是从最后一个正斜杠或反斜杠的位置往后截取文件名，限制了路径穿越。

当我们构造`top.uploadFileName=../../webapps/ROOT/le1a.jsp`时，这里能够获取到一个`File`，一个`params`

![notion image](./images/07.webp)

后面正常构造上传对象，把该`文件对象的参数`加入到最开始创建的`ActionContext ac = invocation.getInvocationContext();`中，该`ac`是 ActionContext 对象。ActionContext 是一个存储与当前请求和处理相关上下文信息的容器。

此时`ac.getParameters()`包含以下四种参数。

> 此时是HashMap所以是无序的，但其实最后还是用了TreeMap来存储acceptableParameters，所以最终还是有序的。

![notion image](./images/08.webp)

后面在`ParametersInterceptor#doIntercept`中获取所有参数，然后调用`setParameters`赋值

![notion image](./images/09.webp)

继续跟进至`ParametersInterceptor#setParameters`这里使用`params`暂存了一下参数

![notion image](./images/10.webp)

后面还是由`acceptableParameters`存储参数，可以看到`top`始终都是处在最后的。

> 当然这里上传文件的name还是需要首字母大写，因为u在t后面，所以最后在TreeMap中uplaodFileName会覆盖top.uploadFileName

![notion image](./images/11.webp)

![notion image](./images/12.webp)

这里重点关注`top.uploadFileName`的赋值情况

![notion image](./images/13.webp)

![notion image](./images/14.webp)

![notion image](./images/15.webp)

![notion image](./images/16.webp)

![notion image](./images/17.webp)

此时根对象为`CompoundRoot`，根对象的栈顶对象为此次访问的`Upload`对象。那么如何访问到这个`n[0]`呢？

这里继续跟进

![notion image](./images/18.webp)

此时`target`还是`root根对象`，继续跟进

![notion image](./images/19.webp)

这里经过若干次堆栈后，进入到`ASTProperty#getValueBody`

![notion image](./images/20.webp)

![notion image](./images/21.webp)

![notion image](./images/22.webp)

这里为参数的`_children[0]`为`top`的时候，即可获取栈顶对象。

这里设置的`Upload`对象的`uploadFileName`变量值为`../../webapps/ROOT/le1a.jsp`

![notion image](./images/23.webp)

可以看到此时已经成功修改`uploadFileName`变量。

## 最终构造

![notion image](./images/24.webp)

Loading...

← 返回上页↑ 回到顶部

[前言](#15f7c0311dd68082b8fbeeb4c327dc3a)[漏洞分析](#15f7c0311dd6803588e0f5b8c836fad2)[最终构造](#15f7c0311dd6801ca96bff5bde09ae7e)
