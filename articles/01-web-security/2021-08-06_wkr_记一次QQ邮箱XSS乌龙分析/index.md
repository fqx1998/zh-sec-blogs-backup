---
title: 记一次QQ邮箱XSS乌龙分析
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/544.html
published_at: '2021-08-06'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- JS分析
summary: 今天听说QQ邮箱的在线文档页面被插xss了，就上去康康。 然后我一看，我日，还真alert了个1出来，就想着去找找是哪里被插了。 先是与这个消息一起传出来的几张图： 指向了getTop().setGlobalVarValue('CE_SEND',
  "1");这句代码，但是这不…
license: 版权归原作者所有
content_hash: sha256:598b8966e75f6114217dc431e56f2499190381d4d1cedd2c503e82de1cd43b30
---

> **原文标题**：记一次QQ邮箱XSS乌龙分析
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/544.html>
> **发布日期**：2021-08-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

今天听说QQ邮箱的在线文档页面被插xss了，就上去康康。

然后我一看，我日，还真`alert`了个`1`出来，就想着去找找是哪里被插了。

先是与这个消息一起传出来的几张图：

![file](./images/01.webp)

指向了`getTop().setGlobalVarValue('CE_SEND', "1");`这句代码，但是这不就是`window.setGlobalVarValue('CE_SEND', "1")`吗？设置个全局变量就被插了？难道是腾讯对`CE_SEND`这个值有监听？

我自己运行了一遍这个代码，没有任何反应。

于是想着找一下`alert`的调用堆栈。由于是进入页面就弹，本来是不好找的，但QQ是iframe去套娃的，正好又好找了，思路是把全局函数`alert`重定义成`warning`或者`error`，这样子就会被自动输出调用堆栈，执行代码如下：

```javascript
window.alert = function(e){ console.warn( "alert(" + e + ");"); }
```

执行后再进入在线文档页面，成功输出调用堆栈。

![file](./images/02.webp)

最顶层的是`alert`自己，没啥好看的，于是锁定到`getWeDocToken`上。

![file](./images/03.webp)

看着应该是测试这个函数会不会被执行，这个函数的所在文件来源`https://rescdn.qqmail.com/zh_CN/htmledition/js/all57b434.js`又是腾讯自己的域名，所以基本上没啥被插的可能性了，那么这次QQ邮箱XSS乌龙应该是QQ邮箱项目组的前端程序老哥在和腾讯文档对接新功能的时候（这个应该是新功能？我在腾讯企业邮里面看见标了个`NEW`）测试这个函数会不会被执行（套娃套的老哥心里也没谱），然后测完了忘记删了，直接`commit`到主支然后推送给线上环境了。

![file](./images/04.webp)

---

The End
