---
title: SmartBI 权限绕过&RCE漏洞分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/2117c031-1dd6-802c-95ed-df9cc9f5f353
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- Notion
- 博客
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:4d736256c5f297bea2c3750fe9edcdb99331f25a2d5f88300499ada29adf7760
---

> **原文标题**：SmartBI 权限绕过&RCE漏洞分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/2117c031-1dd6-802c-95ed-df9cc9f5f353>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2025-8-18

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

killer大哥公开[详情](https://mp.weixin.qq.com/s/aIyGt5OKlYCL-NPfd0G2Jw)了，我这儿也就不加密了。killer大哥太细节了，还分析了如何解密补丁。

![notion image](./images/02.webp)

## 环境搭建

通过安装包一键安装，在startup.cmd/sh添加远程调试的配置

然后运行运行startup即可

## 漏洞分析

### 权限绕过

在vision/share.jsp中，这里获取resid的值，在`shareService.isPublicShareResourceByShareType(resid, sharetype)` 验证resid存在后，调用`JSONObject result = shareService.getShareRestrictByShareType(resid, sharetype);`

这里继续跟进`shareService.getShareRestrictByShareType()`

因为`shareType`是空的，所以直接调用
`this.shareRestrict(relateid, (String)null, (String)null, (String)null);`

![notion image](./images/03.webp)

![notion image](./images/04.webp)

直接返回false，那么最终jsp的result变量的值就是false，无法进入if，直接调用
`UserManagerModule.getInstance().autoLoginByPublicUser();`切换至Public用户并返回Session

![notion image](./images/05.webp)

也就是我们只有知道一个存在的resid即可获取合法Session。

![notion image](./images/06.webp)

最终可以定位到是从t_share_record中查询c_relateid的值

![notion image](./images/07.webp)

这里的5条都是安装后默认的

发送以下请求即可获取合法Session

### **补充坑点**

![notion image](./images/08.webp)

这里需要为true才能进入if。但是在`smartbi/module/socialcontactshare/SocialContactShareService.class#isPublicShareResourceByShareType()`

![notion image](./images/09.webp)

需要`publicshared`为1才行。所以只有`96a0a9d0b86f90d5416d013f4cfe2f23`和`b904ab9f5a84712a672523a7b4881ee4`可用

![notion image](./images/10.webp)

### 后台RCE

`smartbix.smartbi.metricsmodel.MetricsModelForVModule#checkExpression()`

这个方法直接调用js引擎执行了传入的表达式。

而SmartBI有一个`smartbi.framework.rmi.RMIServlet`可以通过`smartbi.framework.rmi.ClientService#executeInternal`反射调用任何方法,具体分析见<https://www.ch35tnut.com/zh-cn/vulnerability/smartbi-rce/>，这里就不再阐述了。

最终PoC

![notion image](./images/11.webp)

Loading...

← 返回上页↑ 回到顶部

[环境搭建](#2117c0311dd680d28f8ad8bc1e521847)[漏洞分析](#2117c0311dd680988427e22293bbe430)[权限绕过](#2117c0311dd680c28ac3e031252c2b31)[补充坑点](#2537c0311dd680c786f1d8d9a5aaf827)[后台RCE](#2117c0311dd680c68a50f61dac0303aa)
