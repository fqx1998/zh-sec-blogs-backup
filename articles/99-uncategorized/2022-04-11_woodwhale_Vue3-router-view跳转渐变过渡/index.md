---
title: 【Vue3】router-view跳转渐变过渡
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/vue3-router-view-transition
published_at: '2022-04-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: router-view过度渐变...
license: 版权归原作者所有
content_hash: sha256:e3615ff2967dfbfd6170e2119fc9a752f478de20dddc06a772710172b67ab462
---

> **原文标题**：【Vue3】router-view跳转渐变过渡
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/vue3-router-view-transition>
> **发布日期**：2022-04-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

是否感觉使用element-ui-plus组件搭建的后台在router-view跳转页面的时候，内容部分出现的太过突兀？

不妨试试`transition`过渡

## 1、transition无法包裹router-view？

在Vue2的版本，如果想给`router-view`一个过渡渐变，可以将`transition`包裹在外面。

但是如今Vue3的版本，这样写会报错！

如何改善这种情况呢？

查询[vue router官方文档](https://router.vuejs.org/zh/guide/advanced/transitions.html)发现可以这样写

```ts
<router-view v-slot="{ Component }">
  <transition name="fade">
    <component :is="Component" />
  </transition>
</router-view>
```

也就是使用Vue3中的component来写

## 2、css样式

是不是发现网上各种vue的transition的css样式都无法使用？原因很简单

> 在vue3中，原本的v-enter和v-leave都被丢弃了，取而代之的是v-enter-from和v-leave-from，我们将css中的v-enter和v-leave后面都加一个-from就可以解决问题

css样式举例：

```css
 /* 渐变设置 */
.fade-enter-from, .fade-leave-to {
  transform: translateX(20px);
  opacity: 0;
}
.fade-enter-to, .fade-leave-from {
  opacity: 1;
}
.fade-enter-active {
  transition: all 0.7s ease;
}
.fade-leave-active {
   transition: all 0.3s cubic-bezier(1, 0.6, 0.6, 1);
}
```

## 3、切换过渡模式

这也是重要的一步，如果不设置过渡模式，会造成部分页面转化的卡顿！

mode被称为“过渡模式”，取值有：

- in-out：新元素先进行过渡，完成之后当前元素离开
- out-in：当前元素先进行过渡，完成之后新元素进入

使用样例:

```ts
<router-view v-slot="{ Component }">
  <transition name="fade" mode="out-in">
    <component :is="Component" />
  </transition>
</router-view>
```

## 4、给component设置key

这是最关键的一步，如果没有实现这一步，那么上述的操作都是白费功夫

文档中有如下描述：

> 由于Vue机制的原因，为了性能会使用同一个元素。也就是说你切换时并不会更换掉整个元素，而是替换掉该元素中的内容的值，以此来切换，所以在这里需要添加key

我们为了保证`key`的唯一性，可以使用`route`的`path`来作为key

```ts
<router-view v-slot="{ Component,route  }">
    <transition name="fade" mode="out-in">
        <component :is="Component" :key="route.path"/>
    </transition>
</router-view>
```

## 5、演示

最终代码:

![image-20220411180541135](./images/01.webp)

![image-20220411180548384](./images/02.webp)

效果如下：

![202204110615282](./images/03.webp)
