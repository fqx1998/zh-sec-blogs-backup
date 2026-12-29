---
title: 一个有趣的暗链
author: c0ny1
blog_name: 回忆飘如雪
blog_url: https://gv7.me/
source_url: https://gv7.me/articles/2019/an-interesting-dark-chain
published_at: '2019-01-08'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- 信息安全
- 代码审计
- 漏洞艺术
- 漏洞挖掘
- 漏洞复现
- 漏洞利用
- 漏洞修复
summary: 今天吃完午饭，无意听到同事说起了以前查网站暗链的事。他说有一种暗链其实隐藏得挺深的，正常去访问是不会触发，而当百度等搜索引擎的爬虫去爬取该页面时，就会进行跳转。从而将爬虫引入到黑客指定的站点，来提升指定站点的排名。 思考了下，感觉比那些直接简单粗暴直接跳转要妙多了。饭后去网上找了下，没有找到相关代码。打算自己写一个（可...
license: 版权归原作者所有
content_hash: sha256:61c2468a03f6db24b0e3d96d7fdba8a58b71ecca04b0a6572db753f54c385f8f
---

> **原文标题**：一个有趣的暗链
> **作者 / 博客**：c0ny1（[回忆飘如雪](https://gv7.me/)）
> **原文链接**：<https://gv7.me/articles/2019/an-interesting-dark-chain>
> **发布日期**：2019-01-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

今天吃完午饭，无意听到同事说起了以前查网站暗链的事。他说有一种暗链其实隐藏得挺深的，正常去访问是不会触发，而当百度等搜索引擎的爬虫去爬取该页面时，就会进行跳转。从而将爬虫引入到黑客指定的站点，来提升指定站点的排名。

思考了下，感觉比那些直接简单粗暴直接跳转要妙多了。饭后去网上找了下，没有找到相关代码。打算自己写一个（可能真实的案例不是这么写的）。

## 一、代码实现

下面我们尝试从黑帽SEO的角度来思考问题和编写代码。我实现的方式是通过js判断ua，来识别是否是百度爬虫，从而决定是否跳转。代码很简单，具体如下：

```js
<script>
window.onload = function(){
	var keyword = "baidu"; //关键字
	var my_site = "http://gv7.me"; //要跳转到的网站

	var ua = navigator.userAgent;
	if(ua.toLowerCase().indexOf(keyword) >= 0){ //判断ua是否是百度爬虫
		window.location.href=my_site;
	}
}
</script>
```

为了加强隐僻性，我们对以上代码进行混淆和压缩。

![](./images/01.webp)

最终测试页面代码为：

```html
<html>
    <head>
         <title>test for hack seo</title>
		 <meta http-equiv="Content-Type" content="text/html; charset=utf-8">
    </head>
    <body>
        <h1>test for hack seo!</h1>
    </body>
    <script>
		eval(function(p,a,c,k,e,d){e=function(c){return(c<a?"":e(parseInt(c/a)))+((c=c%a)>35?String.fromCharCode(c+29):c.toString(36))};if(!''.replace(/^/,String)){while(c--)d[e(c)]=k[c]||e(c);k=[function(e){return d[e]}];e=function(){return'\\w+'};c=1;};while(c--)if(k[c])p=p.replace(new RegExp('\\b'+e(c)+'\\b','g'),k[c]);return p;}('5.8=6(){1 2="9";1 4="a://b.7";1 3=c.h;g(3.i().d(2)>=0){5.e.f=4}}',19,19,'|var|keyword|ua|my_site|window|function|me|onload|baidu|http|gv7|navigator|indexOf|location|href|if|userAgent|toLowerCase'.split('|'),0,{}))
     </script>
</html>
```

## 二、演示效果

演示前，我们先为chrome浏览器添加一个百度爬虫的UA,以便模拟百度爬虫流量网页。

```
Mozilla/5.0 (compatible; Baiduspider/2.0; +http://www.baidu.com/search/spider.html)
```

![为chrome浏览器添加一个百度爬虫的UA。](./images/02.webp)

**注意：使用burp或者chrome插件`User-Agent Switcher Options`修改的UA是无效的，因为它们只是修改了浏览器发送的数据包中的UA，而没有修改浏览器真正的UA。**

通过测试发现，在使用默认ua访问时，页面没有跳转。切换UA后成功跳转到我的博客。

![效果展示](./images/03.gif)

## 三、总结

写这篇文章并非鼓励大家去挂暗链，而是从攻防的角度，了解一些挂暗链的思路。使得在对抗黑帽SEO时能多些思路。比如就可以将浏览器UA修改为百度等搜索引擎爬虫的UA，尝试找出隐藏的暗链。

## 参考文章

- [用js如何获取UA（user Agent）用户代理？](https://blog.csdn.net/wangweiscsdn/article/details/73182320)
- [【web开发 模拟ua调试】修改chrome浏览器的user agent](https://blog.csdn.net/dengpeng0419/article/details/53591525)
- [对比中招网页暗链挂马，总结10种有趣的暗链代码并解析](https://muzi.kim/post/65.html)
