---
title: GSM嗅探攻击工具
author: le4f
blog_name: Sword Soul
blog_url: https://le4f.net/
source_url: https://le4f.net/post/post/gsm-sniffer-hacking-toolkits-demo
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 13-network-system
tags: []
summary: 在搭建好Osmocom-bb嗅探平台后，每次都要开一个个shell，用wireshark提取分析比较麻烦，就码了一个小集成利用的Demo 简单介绍框架： 命令行下Python脚本，不包含前端 需配置好Osmocom-BB环境的PC/C118嗅探手机/修改数据库连接信息,创建数据库并测试连接成功
  为方便调用，以LAMP为...
license: 版权归原作者所有
content_hash: sha256:bb41a89a5aee13e3decb74019a4b631c36e966b61239f5081e9143bc3eeafcff
---

> **原文标题**：GSM嗅探攻击工具
> **作者 / 博客**：le4f（[Sword Soul](https://le4f.net/)）
> **原文链接**：<https://le4f.net/post/post/gsm-sniffer-hacking-toolkits-demo>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在搭建好Osmocom-bb嗅探平台后，每次都要开一个个shell，用wireshark提取分析比较麻烦，就码了一个小集成利用的Demo

简单介绍框架：

命令行下Python脚本，不包含前端

需配置好Osmocom-BB环境的PC/C118嗅探手机/修改数据库连接信息,创建数据库并测试连接成功

```
1.插入C118手机数据线,连接至已配置好Osmocom-BB的PC
2.$ python smshack.py
3.按下C118挂机键，等待手机出现Osmocom-bb系统
4.载入系统成功，输入y回车
5.脚本自动扫描基站信息
6.从返回信息中选择信号较强的基站
7.Sniffer自动启动,此时如抓取到短信则显示并自动push到mysql中
```

为方便调用，以LAMP为环境写了前端，贴两张图

![Login](./images/01.webp)

![Sniff](./images/02.webp)

Github已放置演示视频

其实只是做了个好用点的界面 :0

@2015-3-20 补充:Github 已分享前端页面.登录模板还不错:)
