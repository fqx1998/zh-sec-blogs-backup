---
title: 如何判断CMS的类型
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2020/02/12/%E5%A6%82%E4%BD%95%E5%88%A4%E6%96%ADCMS%E7%9A%84%E7%B1%BB%E5%9E%8B
published_at: '2020-02-11'
archived_at: '2026-12-29'
category: 05-code-audit
tags:
- 安全综合
- Web
summary: 如何判断CMS的类型？本文系吐司上看到的一个回答的摘录，以及一些修改。 被动信息收集使用指纹识别工具（网站） 云悉识别http://www.yunsee.cn/ OnlineTools http://tools.hexlt.org/whatcms
  https://github.com/iceyhexman/online...
license: 版权归原作者所有
content_hash: sha256:2fac33bff4022a59abb107952ca2cec9eb9002faf374f4dbe1f25014e3696d38
---

> **原文标题**：如何判断CMS的类型
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2020/02/12/%E5%A6%82%E4%BD%95%E5%88%A4%E6%96%ADCMS%E7%9A%84%E7%B1%BB%E5%9E%8B>
> **发布日期**：2020-02-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 如何判断CMS的类型？

本文系吐司上看到的一个回答的摘录，以及一些修改。

## 被动信息收集

使用指纹识别工具（网站）

- 云悉识别
  <http://www.yunsee.cn/>
- OnlineTools

  <http://tools.hexlt.org/whatcms>

  <https://github.com/iceyhexman/onlinetools>
- WhatWeb(国外)

  <https://whatweb.net/>
- bugscaner指纹识别

  <http://whatweb.bugscaner.com/look/>
- 百度云观测（探测web应用）

  <http://ce.baidu.com/index/guance?start_url=>
- 潮汐指纹（指纹识别）

  <http://finger.tidesec.net/>

## 主动信息收集

查看网站的一些信息

- 网站命名规则
- 返回头的关键字
- 网页关键字
- URL特征
- Meta特征
- Script特征
- robots.txt
- 网站路径特征
- 网站静态资源
- 爬取网站目录信息
  例如/templets/default/style/dedecms.css（织梦CMS）关键的 js/css 文件
- 使用[Wappalyzer](https://www.wappalyzer.com/download)（一个框平台工具，可以检测网站使用的技术，CMS识别等）
- 网站独有文件的hash md5，例如favicon.ico，或者某固定的头像等
- 是否用了某种开源程序cms，然后我们可以利用公开的对应版本的poc、默认的后台登录页/数据库服务端口认证等进行测试，也可以将对应版本的源码下载下来进行代码审计
- 请求头server
- 页面的报错，报错页面源码（404页面）
- cookie
