---
title: Hello World
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/hello-world
published_at: '2021-09-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Hello World ~
license: 版权归原作者所有
content_hash: sha256:dd784f504819c544a230dac0c0437fa7670a44b71a861db672fabf81fb9196a7
---

> **原文标题**：Hello World
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/hello-world>
> **发布日期**：2021-09-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Hello World.

本人Tover，[Sloth](http://sloth.micblo.com/)前PWN手，现密码手，华南师大菜鸡密码学研究生。

以往写的东西都是在[0xffff论坛](https://0xffff.one/)里面发布的，发的东西多了觉得有必要弄个博客，以方便记录一些比赛的WriteUp，而论坛方面可以更多的发表有讨论意义的话题。

这几天我也会把自己在[论坛博客区](https://0xffff.one/u/37/discussions)发布的东西迁移过来，所以看到文章最后有指向0xffff的原文链接的话都是我以前写下的东西。

![](./images/01.webp)

---

通常博客第一篇放的应该是网站的搭建过程，博客用的是[Hexo](https://hexo.io/)，主题是[Butterfly](https://butterfly.js.org/)，博客的搭建参考了[c10udlnk的教程](https://c10udlnk.top/p/blogsFor-Enjoying-hexo/)，域名解析参考了[M0D1的教程](https://m0d1.top/2021/04/21/bind-domainname-forhexo/)。

按照教程来走几乎是没问题的，除了一个hexo-image-link的坑，用hexo-image-link解析图片的话，如果遇到图片的label是数字的话会有把label解析成图片宽度的bug，（暂时的）修复方法是找到"node_modules/hexo-image-link/index.js"，把里面的：

```javascript
return "{% asset_img " + (path.split("/"))[1] + " " +  label + " %}"
```

修改为：

```javascript
return "{% asset_img " + (path.split("/"))[1] + " img_" +  label + " %}";
```

具体的讨论也可以跳到[论坛](https://0xffff.one/d/1081-hexoimagelink-ba-title-jie-xi-cheng-width-de-bug-ji-xiu-fu-fang-fa)
