---
title: Keep 主题增加百度和 Google 统计代码
author: Todd
blog_name: 去找Todd
blog_url: https://blog.findtodd.com/
source_url: https://blog.findtodd.com/2024/06/07/note-keep-add-ana-baidu-google-analytics
published_at: '2024-06-07'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Hexo Theme Keep
summary: 把生命浪费在美好的事物上
license: 版权归原作者所有
content_hash: sha256:f184037af0916724dbe7102978066710cbbfc09104df30a8ca5a00a6d9d601fc
---

> **原文标题**：Keep 主题增加百度和 Google 统计代码
> **作者 / 博客**：Todd（[去找Todd](https://blog.findtodd.com/)）
> **原文链接**：<https://blog.findtodd.com/2024/06/07/note-keep-add-ana-baidu-google-analytics>
> **发布日期**：2024-06-07 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Keep 主题就是当前博客的主题，自带了 [不蒜子](https://keep-docs.xpoet.cn/basis/configuration-guide/website_count.html#busuanzi-count) 的计数功能。但是只能显示几个非常基本的数据。

```
website_count:
  busuanzi_count:
    enable: false     # Option values: true | false
    site_uv: false    # Option values: true | false
    site_pv: false    # Option values: true | false
    page_pv: false    # Option values: true | false
```

这完全不够啊，所以我想加上百度和 Google 的统计代码。
但是 Keep 官方没有直接给出配置，而且试了下有些文章里说在配置文件`_config.yml`里加`baiduAnalytics` 或者`googleAnalytics` ，并没有用。

所以我自己翻了下 Keep 的手册，发现了一个好功能，[Inject Js](https://keep-docs.xpoet.cn/basis/configuration-guide/inject.html#js)

只需要在`source`下新建`js`目录，然后写一个 js 文件，我的文件名字叫`analytics.js`，然后在里面写入百度和 Google 的统计代码。

```js
var _hmt = _hmt || [];
(function () {
  // Baidu
  var hm = document.createElement("script");
  hm.src = "https://hm.baidu.com/hm.js?1f674c1a6a5a78e2802a2d5a43e374dd";
  var s = document.getElementsByTagName("script")[0];
  s.parentNode.insertBefore(hm, s);

  // Google
  var gg = document.createElement("script");
  gg.src = "https://www.googletagmanager.com/gtag/js?id=G-2G77MR4GYG";
  var s = document.getElementsByTagName("script")[0];
  s.parentNode.insertBefore(gg, s);

  window.dataLayer = window.dataLayer || [];
  function gtag() {
    dataLayer.push(arguments);
  }
  gtag("js", new Date());

  gtag("config", "G-2G77MR4GYG");
})();
```

里面的两个值需要换成你自己的，然后在`keep.yml`里增加：

```yaml
inject:
  enable: true
  js:
    - /js/analytics.js
```

启动、刷新下网页，就看到代码已经执行了，然后去百度和 Google 后台检查下代码安装结果，一般情况下，Hexo 部署成功之后就可以看到代码安装正确的提示了。
