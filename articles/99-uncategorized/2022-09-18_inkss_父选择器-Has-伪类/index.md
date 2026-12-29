---
title: 父选择器 :Has() 伪类
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/1f14d681
published_at: '2022-09-18'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- CSS
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍 CSS 中的父选择器:has()伪类，讲解其功能（如选择包含特定子元素的父元素）、使用场景（与其他选择器混用、页面元素过滤等），提及浏览器兼容性，附代码示例展示其在样式控制中的应用。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:0cd474788033eaf76a6c509aca3ca242a04925b16478a8ab011866a99b33b14c
---

> **原文标题**：父选择器 :Has() 伪类
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/1f14d681>
> **发布日期**：2022-09-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一般的，我们在选取子元素时可以使用 `a>img` 这样的选择器，而反过来如果需要选择拥有图片的 `a` 元素，就只能通过 JavaScript 来实现了，不过现在就可以使用 has 选择器来实现这个需求。

准确的说，这个选择器很早就被提出，但是由于性能问题一直未曾实现，直到 22 年中旬才真正可以在浏览器使用，目前最新的 Chrome 和 Safari 均已默认支持，Firefox 开启实验支持后也能够使用，原则上已经可以稍稍使用一下了，当然生产环境的话估计还需要一两年才能无痛使用。

![浏览器兼容性](./images/01.png)

根据定义，给定的选择器参数相对于该元素（`:scope`）至少匹配一个元素，MDN 上的示例：匹配其后紧跟着 `<p>` 元素的 `<h1>` 元素：

```css
h1:has(+ p) {
    //...
}
```

选择器参数可以使用所有的 CSS 选择符，在多个选择器时，组内是或的关系，例如 `h3:has(a, img)` 匹配的是有 `a` 标签或者 `img` 标签的 `h3` 元素。同时 `:has()` 伪类还可以和 `:checked`, `:enabled` 等混用，比如：

```css
body:has(.switch-input:checked) {
  background-color: #000;
}
```

总而言之，`:has()` 能够用到的场景非常多，不过由于是最近被支持的新特性，也只能在个人环境下使用一二了，经典的拿来写样式去除页面不喜欢的元素，比如哔哩哔哩的个人动态页面，我希望屏蔽所有的除视频外的动态（一般是 UP 主推的广告）：

```css
/* 屏蔽除了投稿视频外的任何内容 */
.bili-dyn-list__item:not(:has(a.bili-dyn-card-video)) {
  display: none
}
```

---

- 点击按钮切换背景色
- 查看源码

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Has 兼容性测试</title>
  <style>
    body {
      background-color: #f4f4f4;
    }
    body:has(.switch-input:checked) {
      background-color: #14171a;
    }
    .switch {
      width: 80px;
      margin: 300px auto;
    }
    .switch-input {
      display: none;
    }
    .switch-label {
      display: block;
      width: 80px;
      height: 40px;
      border: 2px solid #ccc;
      border-radius: 20px;
      padding: 2px;
      box-sizing: border-box;
    }
    .switch-label::after {
      display: block;
      content: " ";
      width: 50%;
      height: 100%;
      position: relative;
      background-color: gray;
      border-radius: 30px;
      transition: all .3s ease-in;
      left: 0;
    }
    .switch-input:checked + .switch-label::after {
      left: 50%;
    }
  </style>
</head>
<body>
  <div class="switch">
    <input type="checkbox" id="switch-input" class="switch-input">
    <label for="switch-input" class="switch-label"></label>
  </div>
</body>
</html>
```
