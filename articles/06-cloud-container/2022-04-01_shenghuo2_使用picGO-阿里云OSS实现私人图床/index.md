---
title: 使用picGO+阿里云OSS实现私人图床
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/170
published_at: '2022-04-01'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Hugo
- FixIt
- 日常
- 知识
summary: 什么是图床 一般需要插入图片的网站都会配备一个图床。 图床用于存储需要用到的图片，可以用于上传下载图片。 对于一些博客网站来说，从图床引用图片会比直接将图片转码插入文中阅读体验和加载速度都有一个较大的提升。 为什么要搭建图床觉得用typora在本地写markdown更加舒服，然后typecho刚好兼容md格
license: 版权归原作者所有
content_hash: sha256:4f83ffb4239f6540f12d9bc849c261bbb3a7d5118998c792b52a34c98ac627e9
---

> **原文标题**：使用picGO+阿里云OSS实现私人图床
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/170>
> **发布日期**：2022-04-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-27，文中内容可能已过时。

### 什么是图床

> 一般需要插入图片的网站都会配备一个图床。
> 图床用于存储需要用到的图片，可以用于上传下载图片。
>
> 对于一些博客网站来说，从图床引用图片会比直接将图片转码插入文中阅读体验和加载速度都有一个较大的提升。

### 为什么要搭建图床

觉得用typora在本地写markdown更加舒服，然后typecho刚好兼容md格式

就打算在本地写好直接复制粘贴（ ，但是图片还得手动上传

如果再给typora加一个自动图片上传到图床的功能就更方便了，于是我找到了PicGo

### 阿里云oss配置

打开oss 新建一个最好是国内的oss，在网址栏里oss-cn开头的就是区域类型

然后后面的是存储空间名 记住 等会要用

[![image-20220409172604227](./images/01.webp)](https://jingneifile.oss-cn-qingdao.aliyuncs.com/typecho/202204091736298.png?size=large)

申请一个AccessKey和AccessKey Secret

**推荐是创建一个子账户的accesskey** 更加安全

权限分配这两条就可[![image-20220409174011147](./images/02.webp)](https://jingneifile.oss-cn-qingdao.aliyuncs.com/typecho/202204091740656.png?size=large)

记住你的AccessKey和AccessKey Secret 不要泄露

### PicGo安装配置

下载地址：https://github.com/Molunerfinn/PicGo/releases

如果慢的话可以用山大提供的镜像站：https://mirrors.sdu.edu.cn/github-release/Molunerfinn_PicGo/

[![image-20220409173619426](C:%5cUsers%5c13083%5cAppData%5cRoaming%5cTypora%5ctypora-user-images%5cimage-20220409173619426.png)](C:%5cUsers%5c13083%5cAppData%5cRoaming%5cTypora%5ctypora-user-images%5cimage-20220409173619426.png?size=large)

填入信息 测试一下

推荐把设置里的时间戳重命名打开 更好记录文件

#### typora配置

[![image-20220409174229250](./images/03.webp)](https://jingneifile.oss-cn-qingdao.aliyuncs.com/typecho/202204091742280.png?size=large)

把自动上传一开 就行

复制粘贴的时候打开代码模式就可以

~~（这篇文章就是写来测试效果的)~~
