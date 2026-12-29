---
title: hexo添加美化插件
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2024/11/12/hexo%E6%B7%BB%E5%8A%A0%E7%BE%8E%E5%8C%96%E6%8F%92%E4%BB%B6
published_at: '2024-11-11'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 后后记如果网页能展示人数，但是一直为0不增加可能是web_analytics没有打开，网上找了半天都没找到，读半天配置找到了 这波纯属闹贪了(还找了半天，差点就换busuanzi了) 后记：使用leanCloud查看人数还是有问题，推荐使用leanCloud国际版，不要使用大陆版，在下图添加一个API域名绑定，如果使用...
license: 版权归原作者所有
content_hash: sha256:6d797c8b393a126c7ca80ab4d7a5e362d7c9122a75f1ba7e380916e8db973430
---

> **原文标题**：hexo添加美化插件
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2024/11/12/hexo%E6%B7%BB%E5%8A%A0%E7%BE%8E%E5%8C%96%E6%8F%92%E4%BB%B6>
> **发布日期**：2024-11-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 后后记

如果网页能展示人数，但是一直为0不增加可能是web_analytics没有打开，网上找了半天都没找到，读半天配置找到了

![](./images/01.webp)

这波纯属闹贪了(还找了半天，差点就换busuanzi了)

## 后记：

使用leanCloud查看人数还是有问题，推荐使用leanCloud国际版，不要使用大陆版，在下图添加一个API域名绑定，如果使用中国大陆版则要求域名备案，很麻烦，推荐使用国际版。

在域名服务商那里添加一个类似我这样的域名解析就行

![](./images/02.webp)

然后再config设置，把两个serverURLs的的设置都改为你绑定API的域名。

![](./images/03.webp)

### 前言：

没事做想给hexo美化一下，加个评论和访问人数。

#### 1.添加评论功能：

使用Valine软件，也是我使用的Fluid支持的。

在leanCloud上注册一个账号 [注册 · LeanCloud](https://console.leancloud.cn/register)

查看邮件验证邮箱，支付宝实名认证

创建应用

![](./images/04.webp)

个人版创建

![](./images/05.webp)

创建成功，进入应用

![](./images/06.webp)

选择左下角的设置>应用凭证，然后就能看到你的`APP ID`,`APP Key`,`服务器地址`了

在安全中心可以设置安全域名，防止别人看见你的id和key后直接使用你的

![](./images/07.webp)

**hexo-fluid添加valine评论记录**

修改fluid主题配置文件(_config.fluid.yml)

找到comments配置，将enable的值改为true，type的值改为valine

![](./images/08.webp)

往下滑，找到valine的配置

![](./images/09.webp)

把appId,appKey,和serverURLs插入对应位置

hexo clean

hexo g

hexo s

本地看看配置好了没

效果图

![](./images/10.webp)

这样就配置好了，还可以自己改一些别的参数

评论全在leanCloud上管理

![](./images/11.webp)

#### 2.添加查看人数

打开fluid主题配置文件(_config.fluid.yml)

搜索页脚

![](./images/12.webp)

enable设置为true，source设置为”leancloud”，再加上总访问人数和总访客量

**设置每个文章单独的访问量统计**

搜索views，把enable设为true，source设置为”leancloud”

加上一句`format:"{}次"`

![](./images/13.webp)

搜索leancloud添加配置，和上面的一样的参数

![](./images/14.webp)

hexo clean

hexo g

hexo s 一套小连招看看本地运行效果

主页效果

![](./images/15.webp)

文章下的效果

![](./images/16.webp)

所有的效果也可以根据自己的喜好修改

#### 结语：

确实挺不错的
