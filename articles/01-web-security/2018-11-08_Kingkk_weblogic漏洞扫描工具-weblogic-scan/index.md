---
title: weblogic漏洞扫描工具 weblogic-scan
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/11/weblogic%E6%BC%8F%E6%B4%9E%E6%89%AB%E6%8F%8F%E5%B7%A5%E5%85%B7-weblogic-scan
published_at: '2018-11-08'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 工具
summary: 前段时间试着挖了一段时间的src，在挖掘过程中由于相当多的站是使用weblogic搭建的，手工测测得有点疲惫了，网上也没找到比较好的工具。于是花了两三天的时间写了一个。感觉效果还行？ 前期检测的功能不是特别多，但是比起手工已经省了不少的力气了。后期尽量会继续加些功能的。
  github地址：<https://github...
license: 版权归原作者所有
content_hash: sha256:ce22c6353c95ebafad2a76b869a9ee505ab243b56294a636ffe836705cc7911d
---

> **原文标题**：weblogic漏洞扫描工具 weblogic-scan
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/11/weblogic%E6%BC%8F%E6%B4%9E%E6%89%AB%E6%8F%8F%E5%B7%A5%E5%85%B7-weblogic-scan>
> **发布日期**：2018-11-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

前段时间试着挖了一段时间的src，在挖掘过程中由于相当多的站是使用weblogic搭建的，手工测测得有点疲惫了，网上也没找到比较好的工具。于是花了两三天的时间写了一个。感觉效果还行？

前期检测的功能不是特别多，但是比起手工已经省了不少的力气了。后期尽量会继续加些功能的。

github地址：<https://github.com/kingkaki/weblogic-scan>

# weblogic-scan

weblogic 漏洞扫描工具
~~妄想~~试图weblogic一把梭
目前检测的功能

- [x] console 页面探测 & 弱口令扫描
- [x] uuid页面的SSRF
- [x] CVE-2017-10271 wls-wsat页面的反序列化
- [x] CVE-2018-2628 反序列化

后期可以的话还会继续加功能的，主要是一些反序列化的poc真的不好写，我也不咋会..

# USE

**使用前请先填写`config.py`中的`server`参数**
推荐配合`http://ceye.io`之类的工具使用，server格式为`http://xxx.ceye.io`

使用方式比较简单，目前支持两种模式

1、扫描url.txt中的所有url

```fortran
python3 weblogic-scan
```

2、扫描单一的url

```css
python3 weblogic-scan 127.0.0.1:7001
```

![](./images/01.gif)

console弱口令和CVE-2018-2628的扫描结果会直接在控制台中输出。

uuid页面的SSRF以及wls-wsat反序列化会在server服务器中留下日志文件。
会在域名前带上受影响机子的地址，这样扫描多个地址的时候方便做区分。

![](./images/02.webp)

# prepare

## ENV

- version: python3
- expand : requests

## config.py

- timeout:
   自定义timeout的时间，包括requests和socket的timeout
- **server**(没有默认值，务必填写):
  由于一些exp发送后具体有没有成功需要看服务器是否有数据返回
  需要一个服务器来接受这种数据，例如`http://ceye.io`
  攻击成功会在dns记录以及http的log部分留下数据

## url.txt

支持如下几种格式的url

- 127.0.0.1
- 127.0.0.1:7001
- <http://127.0.0.1>
- <http://127.0.0.1:7001>
- <https://127.0.0.1>
- <http://127.0.0.1:7001>

不填写端口默认端口为80，https起头的默认端口为443

---

- [← Previous Post](/2018/11/hctf2018-web-writeup/ "hctf2018-web writeup")
- [Next Post →](/2018/10/2018SECCON-ghostkingdom/ "2018SECCON ghostkingdom")

##### [FEATURED TAGS](/tags/)

[工具](/tags/#工具 "工具")

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
