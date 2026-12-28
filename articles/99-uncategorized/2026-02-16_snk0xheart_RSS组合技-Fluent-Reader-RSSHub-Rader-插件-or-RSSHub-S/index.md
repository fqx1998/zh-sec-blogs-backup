---
title: RSS组合技——Fluent Reader+RSSHub Rader（插件）or RSSHub – Snk0xHeart
author: snk0xheart
blog_name: Snk0xHeart
blog_url: https://snk0xheart.top/
source_url: https://snk0xheart.top/rss%E7%BB%84%E5%90%88%E6%8A%80-fluent-readerrsshub-rader%EF%BC%88%E6%8F%92%E4%BB%B6%EF%BC%89
published_at: '2026-02-16'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Fluent Reader
- RSS
- RSSHub
- RSShub Radar
summary: 方法 Fluent Reader + RSShub Radar（插件）/ RSSHub 资源地址 and 使用…
license: 版权归原作者所有
content_hash: sha256:2fd3852b38826a0d645a455e21685bb9eacf84231fe8b8788dd1a37a7b3d14f2
---

> **原文标题**：RSS组合技——Fluent Reader+RSSHub Rader（插件）or RSSHub – Snk0xHeart
> **作者 / 博客**：snk0xheart（[Snk0xHeart](https://snk0xheart.top/)）
> **原文链接**：<https://snk0xheart.top/rss%E7%BB%84%E5%90%88%E6%8A%80-fluent-readerrsshub-rader%EF%BC%88%E6%8F%92%E4%BB%B6%EF%BC%89>
> **发布日期**：2026-02-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文最后更新于 246 天前，其中的信息可能已经有所发展或是发生改变。

# 方法

**Fluent Reader + RSShub Radar（插件）/ RSSHub**

# 资源地址 and 使用方法

## （1）Fluent Reader: 开源免费的RSS阅读器

Github 地址:<https://github.com/yang991178/fluent-reader>

安装完后，点击右上角的设置，然后在订阅源下输入你要订阅的RSS的URL，添加即可

无需其他设置

## （2）RSSHub Rader（插件）

在浏览器扩展里下载

在RSS页面点击此插件，随后点击复制按钮，回到Fluent Reader粘贴即可订阅此RSS

### 设置：

（1）打开提醒

（2）快速订阅
没用的可以全部关掉

## （3）RSSHub（非插件）：

RSShub使用爬虫技术，将原本不支持的RSS的网站转变RSS站点。

<https://rsshub.netlify.app/> （rsshub国内镜像）
<https://docs.rsshub.app/zh/guide/> （非国内镜像）

具体使用方法点进去参考
最简单的就是点击路由，查看自己想要订阅的东西，直接把举例的URL复制下来，粘贴到阅读器订阅就OK了

### 注意事项：

打开网站后，可以找到在路由这一栏，找到自己想订阅网站的rss的链接

![](./images/01.webp)

将链接复制下来，贴到阅读器的设置里面。

注意：
其中域名 `https://rsshub.app` 可以替换为你[自部署](https://rsshub.netlify.app/zh/install)或任意[公共实例](https://rsshub.netlify.app/zh/instances)的域名

rsshub.app 在国内已无法访问，需要把域名改成公共实例—>Public里的URL：
如rsshub.rssforever.com等

![](./images/02.webp)

使用公共实例原因：
因为原网站没有RSS功能，这些公共实例就是用来维持RSS运作的，本质上还是使用了爬虫
还是不行的话就得使用自部署域名了
