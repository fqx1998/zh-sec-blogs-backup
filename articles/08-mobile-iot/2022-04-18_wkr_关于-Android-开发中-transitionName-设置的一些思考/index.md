---
title: 关于 Android 开发中 transitionName 设置的一些思考
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/721.html
published_at: '2022-04-18'
archived_at: '2026-12-29'
category: 08-mobile-iot
tags:
- Android开发
summary: 最近在搞安卓 App UI 的开发，于是不可避免的接触到了Activity Animation这个十分加逼格的玩意，但是网上关于这方面的中文教程几乎清一色的半桶水+互抄，所以我这个半桶水一看，心想： 我日，都这么说啊，那就这么写准没错
  于是就照着文章磕磕绊绊开始写窗口…
license: 版权归原作者所有
content_hash: sha256:846e2c8278ee378c94f630563b9b19c19e5d31fb1641065f3e5ca279da4a5a94
---

> **原文标题**：关于 Android 开发中 transitionName 设置的一些思考
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/721.html>
> **发布日期**：2022-04-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在搞安卓 App UI 的开发，于是不可避免的接触到了`Activity Animation`这个十分加逼格的玩意，但是网上关于这方面的中文教程几乎清一色的半桶水+互抄，所以我这个半桶水一看，心想：

> 我日，都这么说啊，那就这么写准没错

于是就照着文章磕磕绊绊开始写窗口过渡动画了，最后结果呢也还真实现了，说明这些文章里的代码是*“能用”*的。

但是在 Google Api`androidx.core.app.ActivityOptionsCompat.makeSceneTransitionAnimation(activity, sharedElement, sharedElementName)`中，为什么只需要提供一个当前窗口的`sharedElement`，下一个窗口的组件就不用呢？那自然是因为下一个窗口还没创建，哪来的实例化View对象嘛。那再接着想，这个`sharedElementName`是不是用来暂时指代下一个窗口的实例化View对象的呢？如果是这样的话，那在本窗口设置`transitionName`有意义吗？这个Api的意思看着好像是将本窗口的`sharedElement`通过动画过渡到下个窗口的`sharedElementName`啊？如果还需在本窗口设置`transitionName`的话，那提供`sharedElement`的意义又是什么呢？

于是抱着试一试的心态，把本窗口的`transitionName`都给删了，发现真的不影响动画！

所以结论：`transitionName`只需要在下一个窗口中设置，因为下一个窗口暂未实例化，需要一个用来标定目标的东西，这个参数就是干这个的，在本窗口设置并没有任何意义。

但是在Google的开发者文档里面，居然也是说需要两边都设置，这...难道我的猜想错了，那提供`sharedElement`的意义是什么嘛？

![file](./images/01.webp)

关于本篇博客的相关代码，可以前往[WankkoRee / EnableWebViewDebugging - commit[fd32399]: "fix: 重大改版中，修正了不必要的过渡名称设置（网上的水货文章害人不浅.jpg）"](https://github.com/WankkoRee/EnableWebViewDebugging/commit/fd32399f77f2c8e615666072fe6af02fb6ef5617)

---

The End
