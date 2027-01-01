---
title: 用友NC Cloud importhttpscer 任意文件上传漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/yonyou-importhttpscer
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- 用友
- RCE
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:dd85f65729fd1d6c53669154bd38cbb716f223634d5f60d7ea53249e960fab06
---

> **原文标题**：用友NC Cloud importhttpscer 任意文件上传漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/yonyou-importhttpscer>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2024-6-27

[用友](/tag/%E7%94%A8%E5%8F%8B)[RCE](/tag/RCE)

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

### **漏洞原理**

漏洞点位于：nccloud.web.pfxx.manualload.action.ImportHttpsCertAction#doAction()

![notion image](./images/02.webp)

这里从请求中获取参数列表，然后传入writeInputStreamToFile函数处理。在该函数中获取了文件名和文件输入流，写入文件。其中文件名和内容均可控，可路径穿越至webapps目录下解析jsp文件。

### **路由分析**

通过分析ImportHttpsCertAction类引入的`nccloud.framework.*`可以发现，来自于`pubplatform_baseLevel-1.jar`包的MobController处理，通过查询`/hotwebs/nccloud/WEB-INF/web.xml`可得知这个MobController处理`/mob/*`的请求。

![notion image](./images/03.webp)

这里创建`MobHttpOperator`和`MobDispatcher`实例。`MobDispatcher`的`doAction`方法被调用，开始处理请求。

![notion image](./images/04.webp)

![notion image](./images/05.webp)

在doAction方法中，首先调用excute方法，获取请求信息并提取出请求的action路径。

使用这个action路径查找对应的action定义。根据获取的ActionDefine实例，执行相应的处理逻辑。

如果ActionDefine实例对应的类不是IMobileAction或IMobAuthenticateAction实例，会创建一个ActionExcutor来执行这个action。执行完后，将结果存储在value返回。

![notion image](./images/06.webp)

最终将上传的结果以json的方式返回。

![notion image](./images/07.webp)

### **绕过鉴权**

在web.xml中`/mob/*`路径配置了鉴权，需要从header中获取accessToken的值与JWT的token匹配

![notion image](./images/08.webp)

![notion image](./images/09.webp)

而JWT的密钥是硬编码的，在JwtProperties中可以找到，为defaultSecret

![notion image](./images/10.webp)

使用如下脚本伪造token绕过鉴权

![notion image](./images/11.webp)

Loading...

← 返回上页↑ 回到顶部

[漏洞分析](#84a5e651695a4c92aaa07239fbc5fcb6)[漏洞原理](#80101ae727444c3389dd720ae2fc93d8)[路由分析](#bc6e0d4079f14d879eec35d7589a34ef)[绕过鉴权](#eaf03b6dab894e788d1a848be2ad3eda)
