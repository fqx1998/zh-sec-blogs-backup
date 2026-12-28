---
title: hexo-Async
author: yeepie
blog_name: yeepie的小站
blog_url: https://yeepie.cn/
source_url: https://yeepie.cn/2024/07/22/hexo-Async
published_at: '2024-07-22'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: hexo-Async主要记录一下博客搭建和美化的一些过程，方便以后调整（但是估计大概是不会动了hhh） 博客搭建https://zhuanlan.zhihu.com/p/102592286 主要看的是这篇文章，一步一步来，评论区里也有一些报错的解决方法，就可以成功建起
  博客美化https://hexo-theme-as...
license: 版权归原作者所有
content_hash: sha256:a1ddbe03d2a07f6a0b4c0374287b6ccf3c933ad652974e5f4bfa93741901d179
---

> **原文标题**：hexo-Async
> **作者 / 博客**：yeepie（[yeepie的小站](https://yeepie.cn/)）
> **原文链接**：<https://yeepie.cn/2024/07/22/hexo-Async>
> **发布日期**：2024-07-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

主要记录一下博客搭建和美化的一些过程，方便以后调整（但是估计大概是不会动了hhh）

## 博客搭建

<https://zhuanlan.zhihu.com/p/102592286>

主要看的是这篇文章，一步一步来，评论区里也有一些报错的解决方法，就可以成功建起

## 博客美化

<https://hexo-theme-async.imalun.com/guide/>

美化根据官方文档来，结合b站上原作者分享的视频

### 顶部 logo

![](./images/01.webp)

<https://www.iconfont.cn/> 阿里巴巴矢量图标库

复制svg代码

![](./images/02.webp)

粘贴进去即可

### 侧栏 Sidebar

![](./images/03.webp)

#### 打字动画和用户信息

在config.yml里修改即可

#### 社交地址

![](./images/04.webp)

icon在内置图标里复制，替换

### 横幅 Banner

![](./images/05.webp)

视频保存在img目录下即可，我没开弹幕，就不写了

### 主题颜色

![](./images/06.webp)

### 文章封面

随机图片

![](./images/07.webp)

### 友链

![](./images/08.webp)

### 评论功能

![](./images/09.webp)

Twikoo

<https://twikoo.js.org/backend.html#hugging-face-%E9%83%A8%E7%BD%B2> 参考这篇文章

<https://blog.csdn.net/qq_41356250/article/details/126155707> 以及这篇

#### 添加微信及时通知功能

![](./images/10.webp)

### 写文章

（1）在博客目录下，进入`Git Bash`命令窗口中，输入：

```
hexo new "文件上传"
```

![](./images/11.webp)

将文章粘贴过来即可

#### 图片

(1)在全局配置文件`（_config.yml)`中将`post_asset_folder`设置为`true`；
(2)创建文章（在创建的时候，会在`hexo/source/_post`目录下，生成一个`XXX.md`文件和一个`XXX`的文件夹）：

```
hexo new "XXX"
```

(3)把`XXX`这个博文需要展示的图片放在`XXX`文件夹目录下；
(4)在`XXX.md`文件中引入图片的方式：

```
{% asset_img example.jpg This is an example image %}
```

![](./images/12.webp)

### 归档

默认

### 分类

![](./images/13.webp)

### 访客统计

<https://www.imalun.com/moe-counter-vercel/>

MongoDB网站好慢，暂时先弄个简单的

<https://blog.csdn.net/weixin_46439063/article/details/115875088>

本地数字大，没关系，部署在网站上就好了

基本就是这些，不是很麻烦，但我实在是太能拖了，服了

```
hexo clean
hexo g
hexo d

hexo s 本地浏览效果
```
