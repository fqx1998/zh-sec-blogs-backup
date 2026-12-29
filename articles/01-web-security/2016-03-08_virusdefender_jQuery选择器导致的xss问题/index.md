---
title: jQuery选择器导致的xss问题
author: virusdefender
blog_name: virusdefender's blog
blog_url: https://strcpy.me/
source_url: https://strcpy.me/index.php/archives/681
published_at: '2016-03-08'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 2016-03-08 小伙伴发了某站的一个链接，xss payload在url的hash后面，然后页面弹框了，但是查看页面源代码，就只有jquery.js和jquery.fullpage.js，猜测是fullpage.js的问题，因为记得自己用fullpage.js的时候，hash部分会是#first、#second，...
license: 版权归原作者所有
content_hash: sha256:1758a6e8479127ff2683c61bf9aafaaf603251691db1846c24dc2f6afe88796c
---

> **原文标题**：jQuery选择器导致的xss问题
> **作者 / 博客**：virusdefender（[virusdefender's blog](https://strcpy.me/)）
> **原文链接**：<https://strcpy.me/index.php/archives/681>
> **发布日期**：2016-03-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*2016-03-08*

小伙伴发了某站的一个链接，xss payload在url的hash后面，然后页面弹框了，但是查看页面源代码，就只有`jquery.js`和`jquery.fullpage.js`，猜测是`fullpage.js`的问题，因为记得自己用`fullpage.js`的时候，hash部分会是`#first`、`#second`，然后切换页面的时候会变，可能是fullpage.js处理不当导致的。使用Chrome的调试工具发现还并不是这样的。

![QQ20160308-0@2x.png](./images/01.webp)

js经过压缩，这里的d就是jQuery的`$`，也就是说`$("<img src=# onerror=alert(1)")`就是可以弹框的，使用页面上的js发现确实是这样的。

![QQ20160308-1@2x.png](./images/02.webp)

觉得这个问题在哪见过，后来在[evi1m0的博客](http://linux.im/2015/05/07/jQuery-1113-DomXSS-Vulnerability.html)找到了，确实是jQuery的问题，在[fullpage.js的GitHub里面](https://github.com/alvarotrigo/fullPage.js/pull/1705/files)也有提到，jQuery的bug ticket是 <https://bugs.jquery.com/ticket/9521> 。

开发者的建议就是

> I agree that developers need to be aware of any case where they are
> passing untrusted input to methods that can create HTML, such as $()
> or $().html() or the DOM's .innerHTML property for that matter. We
> cannot solve the problem inside jQuery because we cannot judge the
> trustworthiness of the string being passed.

`innerHTML`可能会产生xss，这个好理解，主要是很多人并不知道`$()`也可能创建HTML。

---

[#安全](https://strcpy.me/tags/%E5%AE%89%E5%85%A8/)
|
微信打赏 |
转载必须注明原文链接

![微信打赏二维码](./images/03.webp)

## 欢迎评论

昵称

邮箱

评论内容

提交
