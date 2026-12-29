---
title: 2020-03-06-chrome浏览器配合CORS配置问题带来的新攻击面 | todaro's blog
author: todaro
blog_name: todaro's blog
blog_url: https://b.cp0.win/
source_url: https://b.cp0.win/chrome%E6%B5%8F%E8%A7%88%E5%99%A8%E9%85%8D%E5%90%88CORS%E9%85%8D%E7%BD%AE%E9%97%AE%E9%A2%98%E5%B8%A6%E6%9D%A5%E7%9A%84%E6%96%B0%E6%94%BB%E5%87%BB%E9%9D%A2.php
published_at: '2020-03-06'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 赏金
- 代码审计
- 渗透
- and 博客
summary: '导读如果CORS配置Access-Control-Allow-Origin: *（或者Access-Control-Allow-Origin: hacker.com），即使配置Access-Control-Allow-Credentials:
  false，攻击者还是可以通过chrome浏览器的缓存功能（force...'
license: 版权归原作者所有
content_hash: sha256:d6cc1522cdc67f2510127b3c649666ce42a7e3a4759c55def866eb20058ed18a
---

> **原文标题**：2020-03-06-chrome浏览器配合CORS配置问题带来的新攻击面 | todaro's blog
> **作者 / 博客**：todaro（[todaro's blog](https://b.cp0.win/)）
> **原文链接**：<https://b.cp0.win/chrome%E6%B5%8F%E8%A7%88%E5%99%A8%E9%85%8D%E5%90%88CORS%E9%85%8D%E7%BD%AE%E9%97%AE%E9%A2%98%E5%B8%A6%E6%9D%A5%E7%9A%84%E6%96%B0%E6%94%BB%E5%87%BB%E9%9D%A2.php>
> **发布日期**：2020-03-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 导读

如果CORS配置Access-Control-Allow-Origin: *（或者Access-Control-Allow-Origin: hacker.com），即使配置Access-Control-Allow-Credentials: false，攻击者还是可以通过chrome浏览器的缓存功能（force-cache）读取到用户的敏感信息（chrome浏览器不会修复这个问题）。

#### CORS及SOP简介

对CORS的介绍要从浏览器的同源策略开始说起，SOP全称为Same Origin Policy即同源策略，该策略是浏览器的一个安全基石，同源策略规定：不同域的客户端脚本在没有明确授权的情况下，不能读写对方的资源。简单来说同源策略就是浏览器会阻止一个源与另一个源的资源交互。可以试想一下，如果没有同源策略，当你访问一个正常网站的时候又无意间打开了另一个恶意网站，恶意网站会从你刚刚访问的正常网站上窃取你全部的信息。

SOP是一个很好的策略，在SOP被提出的时期，大家都默默地遵守着这个规定，但随着WEB应用的发展，有些网站由于自身业务的需求，需要实现一些跨域的功能能够让不同域的页面之间能够相互访问各自页面的内容。为了实现这个跨域需求，聪明的程序员想到了一种编码技术JSONP，该技术利用从客户端传入的json格式的返回值，在服务器端调用该接口处事先以定义函数的方式定义好json格式里参数值，并加载script标签调用该函数实现跨域。由此可见JSONP虽然好但他并非是在协议层面解决跨域问题，所以出现了很多安全问题。为了能更安全的进行跨域资源访问，CORS诞生了。

CORS是H5提供的一种机制，WEB应用程序可以通过在HTTP报文中增加特定字段来告诉浏览器，哪些不同来源的服务器是有权访问本站资源。

#### CORS已经存在的问题

CORS在设置Access-Control-Allow-Origin: hacker.com且Access-Control-Allow-Credentials: true的情况下，hacker.com可以读取用户在网站的敏感信息。

#### CORS配合Chrome浏览器产生的新问题

如果CORS配置Access-Control-Allow-Origin: *（或者Access-Control-Allow-Origin: hacker.com），攻击者可以通过chrome浏览器的缓存功能读取到用户的敏感信息。

Chrome的force-cache：浏览器在HTTP缓存中查找匹配的请求。

```
如果有新的或旧的匹配，它将从缓存中返回。
如果不匹配，浏览器将发出正常的请求，并用下载的资源更新缓存。
```

与之相似的还有only-if-cached：浏览器在HTTP缓存中查找匹配的请求。

```
如果有新的或旧的匹配，将从缓存返回。
如果不匹配，浏览器将返回一个错误。
```

force-cache和only-if-cached的差别在于，后者要求请求者和资源者需同源，否则会弹出如下错误：

![1.png](./images/01.webp)

所以在Chrome的force-cache下，攻击者可以通过读取用户在浏览器的缓存来获取敏感信息。

Chrome开发团队认为缓存就是这样的工作机制，他们不会对这个问题进行修复，而是要求开发者使用“Vary”头部或者用户使用“–enable-features=SplitCacheByNetworkIsolationKey”启动浏览器：

![2.png](./images/02.webp)

火狐浏览器在上述场景中则不会返回敏感信息。

#### CORS配合Chrome的几个测试案例

1. 在最新版Chrome浏览器（80.0.3987.132）中测试以下几种CORS配置：

   ```
   （1）	Access-Control-Allow-Origin: *
   Access-Control-Allow-Credentials: false
   （2）	Access-Control-Allow-Origin: hacker.com
   Access-Control-Allow-Credentials: true
   （3）	Access-Control-Allow-Origin: hacker.com
   Access-Control-Allow-Credentials: false
   ```
2. 在最新版Firefox浏览器（73.0.1）中测试如下CORS配置：

   ```
   Access-Control-Allow-Origin: *
   Access-Control-Allow-Credentials: false
   ```

网站http://192.168.31.154:8010/存在三种环境分别对应上述的CORS配置：

```
http://192.168.31.154:8010/index.php?type=1 对应（1）
http://192.168.31.154:8010/index.php?type=2 对应（2）
http://192.168.31.154:8010/index.php?type=3 对应（3）
```

![3.png](./images/03.webp)

如图，输入admin/admin后会登录到用户账户，然后根据type=1跳转到/secret.php，type=2跳转到/secret2.php，type=3跳转到/secret3.php，都会输出登录用户的$_COOKIE[‘auth’]到当前页面：

![4.png](./images/04.webp)

![5.png](./images/05.webp)

![6.png](./images/06.webp)

另外一个网站http://192.168.31.154:8001/用来模拟攻击者网站，/poc.html负责读取用户的secret值，如果能通过跨域读取到该值，则输出到RESULT框中：

![7.png](./images/07.webp)

测试正式开始！

【1】
先访问http://192.168.31.154:8010/index.php?type=1，输入admin/admin跳转到http://192.168.31.154:8010/secret.php，能够正确输出secret值：

![8.png](./images/08.webp)

在1（1）模式下通过CORS配置问题+Chrome浏览器缓存读取secret值（“Disable cache”默认关闭），点击“Steal secret”：

![9.png](./images/09.webp)

可以看到请求包不带cookie访问：

![10.png](./images/10.webp)

返回包如下：

![11.png](./images/11.webp)

成功跨域读取secret值并显示在RESULT中：

![12.png](./images/12.png)

在Chrome中按Ctrl+Shift+i，在“Network”中勾选“Disable cache”禁止缓存功能：

![13.png](./images/13.webp)

刷新http://192.168.31.154:8001/poc.html，重新点击“Steal secret”，无法读取到secret值。

如果再次关闭“Disable cache”，需要在登录状态下重新访问一次http://192.168.31.154:8010/secret.php让浏览器缓存该结果，之后才能重新读取secret的值。

【2】
访问http://192.168.31.154:8010/index.php?type=2，输入admin/admin跳转到http://192.168.31.154:8010/secret2.php，能够正确输出secret值：

![14.png](./images/14.webp)

在1（2）模式下通过常规CORS配置漏洞读取secret值，点击“Steal secret”：

![15.png](./images/15.webp)

可以看到请求包带cookie访问：

![16.png](./images/16.webp)

返回包如下：

![17.png](./images/17.webp)

成功跨域读取secret值并显示在RESULT中：

![18.png](./images/18.png)

这就是一个经典的CORS配置错误导致的跨域敏感信息读取。

【3】
访问http://192.168.31.154:8010/index.php?type=3，输入admin/admin跳转到http://192.168.31.154:8010/secret3.php，能够正确输出secret：

![19.png](./images/19.webp)

在1（3）模式下尝试通过CORS读取secret值，点击“Steal secret”：

![20.png](./images/20.webp)

可以看到console的报错信息：

![21.png](./images/21.webp)

因为Access-Control-Allow-Credentials: false：

![22.png](./images/22.webp)

所以尝试读取secret值失败。

【4】
在Firefox浏览器中先访问http://192.168.31.154:8010/index.php?type=1，输入admin/admin跳转到http://192.168.31.154:8010/secret.php，能够正确输出secret：

![23.png](./images/23.webp)

在2模式下尝试通过CORS配置问题+Firefox浏览器缓存读取secret值，点击“Steal secret”：

![24.png](./images/24.webp)

http://192.168.31.154:8001/poc.html的内容需要稍作修改：

```
将第38行const secret = htmlDoc.getElementsByName("secret")[0].text修改为
const secret = htmlDoc.getElementsByName("secret").text
```

可以看到请求包不带cookie访问：

![25.png](./images/25.png)

返回包如下：

![26.png](./images/26.webp)

无法读取到secret的值：

![27.png](./images/27.webp)

如果在Firefox中通过1（2）的模式（即经典CORS漏洞配置问题）则能读取到secret的值：

![28.png](./images/28.webp)

#### 真实案例

Keybase提供了一个API，该API允许用户对其他用户进行查找，但是没有做token检验。当已登录用户访问该接口时会返回用户的敏感信息。

由于Keybase的CORS规则配置成如下：

```
Access-Control-Allow-Origin: *
Access-Control-Allow-Methods: GET
Access-Control-Allow-Headers: Content-Type, Authorization, Content-Length, X-Requested-With
Access-Control-Allow-Credentials: false
```

所以攻击者可以配合Chrome浏览器缓存问题跨域读取该值，最终payload如下：

```
<html>
<script>
var url = "https://keybase.io/_/api/1.0/user/lookup.json?username={YOUR_USERNAME}";
fetch(url, {
    method: 'GET',
    cache: 'force-cache'
    });
</script>
</html>
```

用户一旦访问该页面，攻击者即可获取到其敏感信息。

#### 一个延伸

以往在测试一些形似jsonp接口却不带callback时可能就只有放弃了，现在可以看看是不是有CORS配置Access-Control-Allow-Origin: *的存在，还有一些app里的H5场景。

#### 总结

CORS如果配置Access-Control-Allow-Origin: *（或者Access-Control-Allow-Origin: hacker.com），攻击者可以通过chrome浏览器的缓存功能（force-cache）读取到用户的敏感信息。

开发者需要设置Access-Control-Allow-Origin: company.com，或者使用“Vary”头部。

普通用户如果没有特殊需求，可以给Chrome浏览器启动添加“–enable-features=SplitCacheByNetworkIsolationKey”参数，或者勾选“Disable cache”。

有两个线上测试环境：
https://victime.docker.bi.tk/
http://87.98.164.31/malicious.html

测试代码打包在files.rar中。

#### 参考信息

```
https://enumerated.wordpress.com/2019/12/24/sop-bypass-via-browser-cache/
https://bugs.chromium.org/p/chromium/issues/detail?id=988319
https://github.com/MayurUdiniya/Chrome-CORS
https://www.freebuf.com/company-information/216754.html
https://www.w3cschool.cn/fetch_api/fetch_api-hokx2khz.html
```

原创文章转载请注明出处: [2020-03-06-chrome浏览器配合CORS配置问题带来的新攻击面](https://b.cp0.win/chrome%E6%B5%8F%E8%A7%88%E5%99%A8%E9%85%8D%E5%90%88CORS%E9%85%8D%E7%BD%AE%E9%97%AE%E9%A2%98%E5%B8%A6%E6%9D%A5%E7%9A%84%E6%96%B0%E6%94%BB%E5%87%BB%E9%9D%A2.php)
