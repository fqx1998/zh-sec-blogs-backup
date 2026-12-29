---
title: 腾讯云对象存储字体跨域异常
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/45adcd54
published_at: '2024-04-08'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- 对象存储
- 跨域
summary: 用别人的电脑访问网站的时候，感觉速度有点慢，看了网络，发现是图片资源加载太慢了，所以就将存储桶从国外新加坡迁到中国香港，结果碰到字体跨域问题，现在记录一下
license: 版权归原作者所有
content_hash: sha256:c3c0040bd881934f578ecc35f49b1e9b4614c5c0c6473711dba75ce37f7a398e
---

> **原文标题**：腾讯云对象存储字体跨域异常
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/45adcd54>
> **发布日期**：2024-04-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

​ 用别人的电脑访问网站的时候，感觉速度有点慢，看了网络，发现是图片资源加载太慢了，所以就将存储桶从国外新加坡迁到中国香港，结果碰到字体跨域问题，现在记录一下

![](./images/01.webp)

## 参考链接

[🔗 站外链接，请注意甄别

腾讯云cos对象存储css字体跨域解决方法

大哈博客](/go.html?u=aHR0cHM6Ly93d3cuZGFoYS5jYy9hcnRpY2xlLzE3Lmh0bWw%3D)

## 解决方案

打开[控制台](/go.html?u=aHR0cHM6Ly9jb25zb2xlLmNsb3VkLnRlbmNlbnQuY29tLw%3D%3D)，找到`对象存储`->`存储桶列表`->`选择你的存储桶`->`安全管理`->`跨域访问CORS设置`

- `来源Origin`填写`*`或者自己的域名（本地预览的话加上对应地址）
- `操作Methods`填写`GET`（因为我的字体资源是`GET`请求）
- `Allow-Headers`填写`Access-Control-Allow-Origin`
- 其他默认即可

![](./images/02.webp)
