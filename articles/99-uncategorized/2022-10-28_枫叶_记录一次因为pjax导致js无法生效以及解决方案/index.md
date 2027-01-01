---
title: 记录一次因为pjax导致js无法生效以及解决方案
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/6e665e82
published_at: '2022-10-28'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Butterfly
summary: 魔改分类的时候发现有时候js/css不生效，很奇怪，后来找了许久才找到是pjax的问题，根据洪哥的pjax解决方案来完美解决失效问题
license: 版权归原作者所有
content_hash: sha256:4df00d5e4da321bde8de405ef8dc06d1b20c8c308dcaa87a4f1404d14d8e17fe
---

> **原文标题**：记录一次因为pjax导致js无法生效以及解决方案
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/6e665e82>
> **发布日期**：2022-10-28 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

pjax是一个jQuery插件，它通过拦截链接事件，然后包装成一个ajax请求，实现只刷新部分更新的页面，避免重复请求，以达到节省服务器带宽消耗的效果。在魔改分类的时候发现有时候js/css不生效，很奇怪，后来找了许久才找到是pjax的问题，根据洪哥的pjax解决方案来完美解决失效问题。

## 发现问题

魔改分类/标签时发现横向滚动死活不生效：

![横向滚动不生效](./images/01.gif)

## 解决过程

没办法用笨方法查看js是否生效：

![js是否生效](./images/02.webp)

控制台没有打印：

![控制台没有打印](./images/03.webp)

后来想到pjax无刷的效果，猜想是否就是因为pjax的原因，关掉pjax后还是不行，看看大佬是怎么解决，巧了洪哥刚好写了

解决方案：[pjax无法生效解决办法，butterfly主题维护你的pjax | 张洪Heo](https://blog.zhheo.com/p/3e567fa7.html)

![引入data-pjax="" defer=""](./images/04.webp)

莫名其妙地解决了离离原上谱

哦对了，css不用引入`data-pjax="" defer=""`

![img](./images/05.webp)

## 参考文章

[pjax无法生效解决办法，butterfly主题维护你的pjax | 张洪Heo](https://blog.zhheo.com/p/3e567fa7.html)

[Pjax是什么以及为什么推荐大家用（转） - 知乎](https://zhuanlan.zhihu.com/p/31122494)
