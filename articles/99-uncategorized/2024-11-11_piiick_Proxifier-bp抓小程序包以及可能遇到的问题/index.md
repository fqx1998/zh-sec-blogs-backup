---
title: Proxifier+bp抓小程序包以及可能遇到的问题
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2024/11/12/Proxifier+bp%E6%8A%93%E5%B0%8F%E7%A8%8B%E5%BA%8F%E5%8C%85%E5%8F%8A%E5%8F%AF%E8%83%BD%E9%81%87%E5%88%B0%E7%9A%84%E9%97%AE%E9%A2%98
published_at: '2024-11-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 前言：​ 没事捣鼓一下小程序抓包,本文默认已经熟练bp，如需要安装bp的教程请自行查找。 ProxifierProxifier安装：​ 在官网下载或者下载汉化版Proxifier,安装只有两个选项，一个是选择保存位置，另一个是是否创建快捷方式，根据自己的喜好自行决定，其余全部点击next，最后finish。
  Proxi...
license: 版权归原作者所有
content_hash: sha256:5cb2d7af34bdf63312a5dbb807e9d2f64ddb8b0f8460447f2a895ed9e9c29c59
---

> **原文标题**：Proxifier+bp抓小程序包以及可能遇到的问题
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2024/11/12/Proxifier+bp%E6%8A%93%E5%B0%8F%E7%A8%8B%E5%BA%8F%E5%8C%85%E5%8F%8A%E5%8F%AF%E8%83%BD%E9%81%87%E5%88%B0%E7%9A%84%E9%97%AE%E9%A2%98>
> **发布日期**：2024-11-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 前言：

​ 没事捣鼓一下小程序抓包,本文默认已经熟练bp，如需要安装bp的教程请自行查找。

### Proxifier

#### Proxifier安装：

​ 在官网下载或者下载汉化版**Proxifier**,安装只有两个选项，一个是选择保存位置，另一个是是否创建快捷方式，根据自己的喜好自行决定，其余全部点击next，最后finish。

#### Proxifier配置：

点击主界面的配置文件-》代理服务器

![](./images/01.webp)

代理服务器配置如下，端口号可自行选择

![](./images/02.webp)

配置代理规则

![](./images/03.webp)

添加一个如下配置

![](./images/04.webp)

启动http代理服务器支持

![](./images/05.webp)

![](./images/06.webp)

#### bp配置：

配置bp的代理

![](./images/07.webp)

添加一个Proxy，要与Proxifier代理服务器配置的端口一样

![](./images/08.webp)

访问localhost:9870或你自选的端口

点击CA Certificate，下载证书，遇到拦截点击保存

![](./images/09.webp)

打开证书安装

![](./images/10.webp)

在证书储存位置选择如上配置，其他的都点击下一步直至安装成功即可。

#### 抓包：

打开微信小程序，再打开bp的抓包功能

![](./images/11.webp)

抓取到了美团小程序的包

#### 常见问题：

可能配置后小程序连不上网，大概率是安装证书出了问题，没有按我如上配置安装(之前就是一直连不上网，这样配置后就行了)

### 结语

又学会了一个工具，确实挺不错的
