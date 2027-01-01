---
title: Spring Security OAuth 代码执行漏洞和分析
author: leopardpan
blog_name: bsmali4的小窝
blog_url: http://www.codersec.net/
source_url: http://www.codersec.net/2017/09/Spring-Security-OAuth-%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%92%8C%E5%88%86%E6%9E%90
published_at: '2017-09-03'
archived_at: '2027-01-02'
category: 04-vuln-research
tags: []
summary: 介绍Spring Security OAuth历史上爆出过一个CVE-2016-4977，本篇文章主要作为本人在学习和调试这个漏洞时候的过程记录。漏洞描述官方对于CVE-2016-4977的描述比较模糊，大概讲了下漏洞触发的原理，我们只知道最终的原因是因为执行了SpEL表达式https://pivotal.io/...
license: 版权归原作者所有
content_hash: sha256:7bec0b4c21dfa69e04115618dbc1df39171cbb28230faca716547a771d147b0c
---

> **原文标题**：Spring Security OAuth 代码执行漏洞和分析
> **作者 / 博客**：leopardpan（[bsmali4的小窝](http://www.codersec.net/)）
> **原文链接**：<http://www.codersec.net/2017/09/Spring-Security-OAuth-%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%92%8C%E5%88%86%E6%9E%90>
> **发布日期**：2017-09-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2017-09-03
 | 阅读：次

## 介绍

Spring Security OAuth历史上爆出过一个CVE-2016-4977，本篇文章主要作为本人在学习和调试这个漏洞时候的过程记录。

## 漏洞描述

官方对于CVE-2016-4977的描述比较模糊，大概讲了下漏洞触发的原理，我们只知道最终的原因是因为执行了SpEL表达式<https://pivotal.io/de/security/cve-2016-4977>。对比给出的利用poc，我们来理解下整个运行的流程。
http://localhost:8080/oauth/authorize?responsetype=token&clientid=acme&redirect_uri=${1-65535}

## 漏洞复现

![](http://pic.findbugs.top/17-9-3/71366994.jpg)

可以看到表达式是被执行了的。

## 漏洞分析

对别补丁，

![](http://pic.findbugs.top/17-9-3/9636761.jpg)

我们可以知道是org.springframework.security.oauth2.provider.endpoint.SelView.java处出了问题。
我们在关键位置下断点来调适我们的程序，经过调试之后发现在代码处String result = this.helper.replacePlaceholders(this.template, this.resolver)执行后,${1-65535}被执行
继续在此处下断点，其中内容是spring框架定义的一个模版

![](http://pic.findbugs.top/17-9-3/39716306.jpg)

，后面所有的异常信息网页都是基于这个模版去修改的。进入这个函数来到org.springframework.util.PropertyPlaceholderHelper里面，其中parseStringValue函数是整个异常网页内容的生成函数。

![](http://pic.findbugs.top/17-9-3/10984658.jpg)

经过对整个函数的调试分析，可以理出函数的大致流程如下，关键代码有注释:

```
protected String parseStringValue(String strVal, PropertyPlaceholderHelper.PlaceholderResolver placeholderResolver, Set<String> visitedPlaceholders) {
        StringBuilder result = new StringBuilder(strVal);// 新建一个string buffer ，第一次是默认的 <html><body><h1>OAuth Error</h1><p>${errorSummary}</p></body></html>**/
        int startIndex = strVal.indexOf(this.placeholderPrefix);//获取result中${的位置，其实后面整个流程就是，将异常的信息替换掉${}中的内容，然后将其包装成html流

        while(startIndex != -1) {
            int endIndex = this.findPlaceholderEndIndex(result, startIndex);//获取}结束的位置
            if(endIndex != -1) {
                String placeholder = result.substring(startIndex + this.placeholderPrefix.length(), endIndex);// 提取出${}之间的字符
                String originalPlaceholder = placeholder;
                if(!visitedPlaceholders.add(placeholder)) {
                    throw new IllegalArgumentException("Circular placeholder reference \'" + placeholder + "\' in property definitions");
                }

                placeholder = this.parseStringValue(placeholder, placeholderResolver, visitedPlaceholders);//再次解析，通过递归调用一次性将${}中的字符提取出来
                String propVal = placeholderResolver.resolvePlaceholder(placeholder);//将上面提到的${}之间的内容作为参数传给resolvePlaceholder生成异常信息
                if(propVal == null && this.valueSeparator != null) {
                    ...
                }

                if(propVal != null) {
                    propVal = this.parseStringValue(propVal, placeholderResolver, visitedPlaceholders);//将生成之后的异常信息再次调用parseStringValue函数
                    result.replace(startIndex, endIndex + this.placeholderSuffix.length(), propVal);
                    ...
        }

        return result.toString();
    }
```

![](http://pic.findbugs.top/17-9-3/83104366.jpg)

SpEL表达式，当函数将error="invalid_grant", error_description="Invalid redirect: ${1-65535} does not match one of the registered values: [http://www.baidu.com]"中的1-65535提取出来并解析了。于是1-65535被执行了。这也符合了官方的描述。
整理整个流程如下:
1.首次进入时，系统以默认模版内容<html><body><h1>OAuth Error</h1><p>${errorSummary}</p></body></html>作为函数parseStringValue的参数。

1. 函数将参数中被${}包裹的内容替换成具体的报错信息，最后展现给用户,具体的报错信息是怎么生成的在函数resolvePlaceholder里面。
2. 第一次经过resolvePlaceholder处理，举报的报错信息为如下error="invalid_grant", error_description="Invalid redirect: ${1-65535} does not match one of the registered values: [http://www.baidu.com]"
3. 系统再次调用函数parseStringValue解析，将error="invalid_grant", error_description="Invalid redirect: ${1-65535} does not match one of the registered values: [http://www.baidu.com]"作为参数传给parseStringValue。
4. 函数再次解析出${} 中的内容也就是1-65535，将其传给resolvePlaceholder处理，但是resolvePlaceholder里面是什么？
   SpEL表达式啊，于是就被解析，最终一步步封装展示到网页上。

   ## 补丁分析

   ![](http://pic.findbugs.top/17-9-3/20671371.jpg)

   可以看到它是将this.helper = new PropertyPlaceholderHelper(“${“, “}”);变成了 this.helper = new PropertyPlaceholderHelper( new RandomValueStringGenerator().generate() + “{“, “}”)换言之也就是将$先变成一个随机数，那么我们的${1-65535}无法被解析成SpEL,但是RandomValueStringGenerator().generate()是一个随机的6位数，理论上依旧存在被爆破的风险。假设我们爆破出来为123456,然后http://localhost:8080/oauth/authorize?responsetype=token&clientid=acme&redirect_uri=123456{1-65535}即可执行。
