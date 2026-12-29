---
title: xssValidator
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2018-10-19/1
published_at: '2018-10-19'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web安全
summary: 0x00 前言 xss Validator是一个Burp商店的一个高分插件，该插件依赖于phantomjs项目以及Burp的Intruder模块。 0x01 安装 安装插件 打开Burp，点击“Extender”->“BApp
  Store”->“XSS Validator”->“install” 安装phantomjs...
license: 版权归原作者所有
content_hash: sha256:5525a7ecf913e9e87a2502318470b727d11847181e80a4c16e601dd73e5a25d9
---

> **原文标题**：xssValidator
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2018-10-19/1>
> **发布日期**：2018-10-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2018.10.19·
倾旋

## 0x00 前言

xss Validator是一个Burp商店的一个高分插件，该插件依赖于[phantomjs](http://phantomjs.org)项目以及Burp的Intruder模块。

## 0x01 安装

### 安装插件

打开Burp，点击“Extender”->“BApp Store”->“XSS Validator”->“install”

[![](./images/01.webp)](https://images.payloads.online/334a8eca-4f5f-11ec-b118-00d861bf4abb.png)

### 安装phantomjs

下载页面：http://phantomjs.org/download.html

可根据自己的操作系统类型，选择对应的版本，我这里是Mac OSX

然后下载[xss.js](https://github.com/PortSwigger/xss-validator/raw/master/xss-detector/xss.js)，将它放入phantomjs的执行目录。

## 0x02 测试之前的步骤

```sh
rvn0xsy@Rvn0xsy ~/G/p/bin> pwd
/Users/rvn0xsy/GitProject/phantomjs-2.1.1-macosx/bin
rvn0xsy@Rvn0xsy ~/G/p/bin> ls
phantomjs xss.js
rvn0xsy@Rvn0xsy ~/G/p/bin> ./phantomjs xss.js # 启动监听
```

这时回到Burp的xss Validator插件页面：

[![](./images/02.webp)](https://images.payloads.online/339905be-4f5f-11ec-bdc6-00d861bf4abb.png)

其中：

- `Grep Phrase`是XSS执行成功后，能够解析出的字符串，支持自定义。
- `Javascript function`是验证函数，会被解析的时候调用。
- `Javascript event handlers`是监听事件。
- `Payloads`是测试XSS的模板，必须包含`{JAVASCRIPT}`，否则无法判断状态

## 0x03 测试演示

[
哎呀~ 换个浏览器试试吧！](https://images.payloads.online/33e2dd38-4f5f-11ec-a918-00d861bf4abb.mp4)

[←解决Mac OS挂载NTFS格式硬盘无法读写](https://payloads.online/archivers/2018-10-30/1/)[COM Hijacking→](https://payloads.online/archivers/2018-10-14/1/)
