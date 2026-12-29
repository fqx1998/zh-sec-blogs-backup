---
title: Ubuntu14.04安装openVAS
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/hacker/143.html
published_at: '2016-05-31'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- hexo
- hexo-theme
- hexo-blog
- Ubuntu
- openvas
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:6e290e5cff634c91b0a82c440cd3f5ea0865f47d9be5401faa511ec17f34750a
---

> **原文标题**：Ubuntu14.04安装openVAS
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/hacker/143.html>
> **发布日期**：2016-05-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

挖洞的时候突然想到应该装一个openvas,以前都是装nessus来着,第一次装openvas不知道能不能成功~

## 安装openvas

首先在官网看到了ubuntu的PPA源,然后就加了一下

`sudo add-apt-repository -r ppa:mrazavi/openvas`

然后更新

`sudo apt-get update`

然后把openvas相关的组件都装上

`sudo apt-get install openvas*`

官方提示需要sqlite3,于是安装一下

`sudo apt-get install sqlite3`

到这里就安装OK了

## 更新openvas脚本/数据

直接运行下面的命令会自动下载各种数据和脚本证书啥的:

`sudo openvas-nvt-sync`

这个下载时间比较长,似乎会从09年的漏洞脚本开始下载,一直下载到2016年….. 慢慢等….

## 启动openvas

按照英文文档 发现很多都不一样

然后看到service里面有openvas-server

于是执行

`sudo service openvas-server restart`

随后添加一个用户

`sudo openvas-adduser`

- 第一次输入要添加的账号
- 第二次直接回车(这个是证书)
- 第三次输入密码
- 第四次确认密码
- ctrl+d
- 按y添加用户

然后打开`openvas-client`,直接命令行输入:

`sudo openvas-client`

直接点击`连接图标`(在垃圾桶图标的后面),然后输入账号密码,进行第一次初始化,比较慢~

大概是这样~

![2816778047](./images/01.webp)

完成以后就可以新建目标开始使用啦~~
