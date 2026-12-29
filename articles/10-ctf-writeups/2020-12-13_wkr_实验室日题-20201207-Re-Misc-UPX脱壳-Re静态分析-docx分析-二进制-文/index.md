---
title: '[实验室日题][20201207][Re&Misc]UPX脱壳 Re静态分析 docx分析 二进制 文件分离 WriteUp'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/dayattack/422.html
published_at: '2020-12-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- docx分析
- Re静态分析
- UPX脱壳
- WriteUp
- 二进制
- 文件分离
- 日题
summary: WriteUp 下载附件，得到GAME.exe，扫一下发现有UPX壳，直接UPX -d命令脱就完事了。 打开跑一下发现一直在输出文本，于是直接拖进IDA，发现整个主函数都是输出文本和判断输入的逻辑跳转。 于是在View页面跟踪到字符串常量部分，一个一个A过去，最终发现就只有…
license: 版权归原作者所有
content_hash: sha256:10ecc4a57aeafadec48b234d15d97c6d00d8248d15d110652174eb5e2c8e596f
---

> **原文标题**：[实验室日题][20201207][Re&Misc]UPX脱壳 Re静态分析 docx分析 二进制 文件分离 WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/dayattack/422.html>
> **发布日期**：2020-12-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## WriteUp

下载附件，得到`GAME.exe`，扫一下发现有`UPX`壳，直接`UPX -d`命令脱就完事了。

打开跑一下发现一直在输出文本，于是直接拖进`IDA`，发现整个主函数都是输出文本和判断输入的逻辑跳转。

于是在`View`页面跟踪到字符串常量部分，一个一个`A`过去，最终发现就只有最后一句话以及前面的key`9vx1`有用。

![image.png](./images/01.webp)

![image.png](./images/02.webp)

`68747470733A2F2F7777732E6C616E7A6F75732E636F6D2F696E6E5A446A37757A6566`从16进制转换成文本得到`https://wws.lanzous.com/innZDj7uzef`，打开链接，下载得到`玛卡巴卡.docx`，打开发现打不开，拖到`010`以`zip`模板分析发现文件尾之后还有个`docx`文件，于是手工提取，发现也打不开，我太菜了。。。

于是暴力处理，以压缩包打开形式打开俩`docx`文件的`word/document.xml`，文件，以文本尾`</w:t>`快速定位文本，发现`,，，,，，，，,，，,,，，,,，，,,，，,,，，，,,，，,，，,,，,，，，，，，，，，,,,，，,，,,,，，,,,,,，，，，,,,,,，，,,，，,,，，，,,，,,，，,,，，,,，，,,,,`和`RmxhZyUyNTdidGUxMV9fbWVfX1kwdV9fMWlLZV9faXQlMjU3ZA==`，前者将`，`替换成`0`、`,`替换成`1`得到二进制后转换成文本得到`offse 0x3930`猜测应当是提示去看文件的偏移`offest`地址`0x3930`，但是我们的另一个`docx`就是从这得到的，所以没啥用。后者直接解一下`Base64`得到`Flag%257bte11__me__Y0u__1iKe__it%257d`，再解俩次`URLEncode`得到flag。

## flag

> `Flag{te11__me__Y0u__1iKe__it}`
