---
title: Melody主题Slide的bug修复和魔改系列
author: c10udlnk
blog_name: c10udlnk' Blog
blog_url: https://c10udlnk.top/
source_url: https://c10udlnk.top/p/blogsFor-hexo-fixedSlideBugsInMelody
published_at: '2022-07-06'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- zero2one/入门
- u5eful
- 折腾经历
summary: Melody主题Slide的bug修复和魔改系列
license: 版权归原作者所有
content_hash: sha256:96b5d65336dcf0b25df93d8063b9ad1a4dcb5481d677597c8446b5bcd4387121
---

> **原文标题**：Melody主题Slide的bug修复和魔改系列
> **作者 / 博客**：c10udlnk（[c10udlnk' Blog](https://c10udlnk.top/)）
> **原文链接**：<https://c10udlnk.top/p/blogsFor-hexo-fixedSlideBugsInMelody>
> **发布日期**：2022-07-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

今天刚好又碰到一个Melody主题Slide页面嵌入的bug，干脆就把之前碰到的做个集合好了。

# 页面未显示内容

[[Issues] hljs is not defined, Reveal.initialize({dependencies:[]}) has been deprecated as of reveal.js 4.0.0. · Issue #320](https://github.com/Molunerfinn/hexo-theme-melody/issues/320)

明明这个issue关了但是主题的pug也没更新的= =

2021.05亲测有效

# 图片无法显示

前提：使用[如何从无到有搭建属于你的hexo博客 | c10udlnk_Log](https://c10udlnk.top/p/blogsFor-Enjoying-hexo/#%E4%BC%98%E9%9B%85%E5%9C%B0%E5%9C%A8%E5%8D%9A%E5%AE%A2%E4%B8%AD%E6%8F%92%E5%85%A5%E5%9B%BE%E7%89%87)中的方法来优雅嵌入图片，对一般文章来说使用一切正常，但Slide中的图片无法正常插入。

![](./images/01.webp)

排查发现图链嵌入有问题：

![](./images/02.webp)

理论上这里的src要应该是`/p/blogsFor-ComSec-readingCodes/image-20211126164041910.png`才能正常显示。

![](./images/03.webp)

其余博客文章中的正常图链嵌入便是如此：

![](./images/04.webp)

# 主页预览未更新

修改了该Slide的内容，但是主页的预览中并没有更新。

![](./images/05.webp)

根据[iframe的src指向的内容不刷新的解决办法之一](https://blog.csdn.net/m0_37893932/article/details/78249734)可以知道，iframe只有在src的值发生改变时，才会刷新frame里的内容。Melody嵌入iframe时只用了url，而文章url一般是不会变的。

检查可以看到iframe被放在content类。

![](./images/06.webp)

通过寻找字符串定位到关键布局文件`.\node_modules\hexo-theme-melody\layout\includes\mixins\slide.pug`，将20行按如下修改，使其传一个time参数来改变url的值。

```
mixin slideIframe(url)
  .content
    iframe(src=url_for(url)+"?time="+new Date().getTime() frameborder="0")
```

![](./images/07.webp)

【施工ing】
