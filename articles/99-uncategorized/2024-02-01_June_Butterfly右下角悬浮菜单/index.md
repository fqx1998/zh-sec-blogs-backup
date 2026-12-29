---
title: Butterfly右下角悬浮菜单
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/64f3c586
published_at: '2024-02-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 美化右下角悬浮菜单rightside
license: 版权归原作者所有
content_hash: sha256:dc76ce1e53a3d330264c9e81fcd18afe860f8ea682be3c7f8bfbddabc7e7adad
---

> **原文标题**：Butterfly右下角悬浮菜单
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/64f3c586>
> **发布日期**：2024-02-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

### 美化之前

本站使用 **Hexo 6.0.0 + Butterfly 4.5.1**，其他版本请按实际情况调整。样式、脚本引入及全局变量用法可参考：

[🏠 站内链接，放心访问

Hexo博客添加自定义css和js文件

June's Blog](/posts/2e57d1d6/)

[🏠 站内链接，放心访问

Butterfly自用全局变量

June's Blog](/posts/cc83de85/)

### 效果

可以显示文章阅读进度

官方文档好像可以直接配置，但我试了没用，就自己改了

![](./images/01.webp)

## 参考链接

[🔗 站外链接，请注意甄别

返回顶部显示网页阅读进度

Leonus](/go.html?u=aHR0cHM6Ly9iLmxlb251cy5jbi8yMDIyL3BlcmNlbnQuaHRtbA%3D%3D)

[🔗 站外链接，请注意甄别

Butterfly右下角悬浮菜单栏魔改指南

Leonus](/go.html?u=aHR0cHM6Ly9iLmxlb251cy5jbi8yMDIyL3JpZ2h0c2lkZS5odG1s)

## 修改方案

### 1. 修改`rightside.pug`

修改`[blogRoot]\themes\butterfly\layout\includes\rightside.pug`

```
...
button#go-up(type="button" title=_p("rightside.back_to_top"))
  i.fas.fa-arrow-up
+  span#percent
```

### 2. 获取文章阅读进度

这里我和佬有点不一样，我是文章阅读进度，佬是页面进度。我是觉得怪怪的，才改的。

两种修改办法

任选一种即可

- 新增rightside.js
- 修改main.js

通过拿到元素`.toc-percentage`的内容进行赋值

```js
window.onscroll = percent;// 执行函数

// 页面百分比
function percent() {
    // 检查页面中是否存在 card-toc 元素
    const cardToc = document.getElementById('card-toc');
    if (!cardToc) {
        return; // 如果不存在，直接返回，不执行后续代码
    }

    // 获取百分比文本内容
    const percentage = cardToc.querySelector('.toc-percentage').textContent.trim();

    // 获取 go-up 元素
    let up = document.querySelector("#go-up");

    // 根据百分比设置样式和内容
    if (percentage <= 99) {
        up.childNodes[0].style.display = 'none'
        up.childNodes[1].style.display = 'block'
        up.childNodes[1].innerHTML = percentage;
    } else {
        up.childNodes[1].style.display = 'none'
        up.childNodes[0].style.display = 'block'
    }
}
```

修改`[blogRoot]\themes\butterfly\source\js\main.js`，第`345`行左右，直接在源码这里拿到阅读进度`percentage`进行赋值

```diff
...
scrollPercent = currentTop => {
  const docHeight = $article.clientHeight
  const winHeight = document.documentElement.clientHeight
  const headerHeight = $article.offsetTop
  const contentMath = (docHeight > winHeight) ? (docHeight - winHeight) : (document.documentElement.scrollHeight - winHeight)
  const scrollPercent = (currentTop - headerHeight) / (contentMath)
  const scrollPercentRounded = Math.round(scrollPercent * 100)
  const percentage = (scrollPercentRounded > 100) ? 100 : (scrollPercentRounded <= 0) ? 0 : scrollPercentRounded
  $tocPercentage.textContent = percentage
+  let up = document.querySelector("#go-up");
+  if (percentage <= 99) {
+    up.childNodes[0].style.display = 'none'
+    up.childNodes[1].style.display = 'block'
+    up.childNodes[1].innerHTML = percentage;
+  } else {
+    up.childNodes[1].style.display = 'none'
+    up.childNodes[0].style.display = 'block'
+  }
}
```

### 3. 添加`rightside.css`

```css
/* 返回顶部 */
button#go-up #percent {
    display: none;
    /*font-weight: bold;*/
    font-size: 16px !important;
}

/* 鼠标滑动到按钮上时显示返回顶部图标 */
button#go-up:hover i {
    display: block !important;
}

button#go-up:hover #percent {
    display: none !important;
}
```

### 题外话

#### 1. 圆形悬浮菜单

我感觉设置的icon有点偏，额外调了一下，如果你只想调形状，只需要`border-radius: 50%;`

```css
#rightside > div > button,
#rightside > div > a {
    border-radius: 50%;
    display: flex;
    align-items: center;
    -webkit-box-align: center;
    -webkit-box-pack: center;
    justify-content: center;
}
```

#### 2. 直达底部按钮

修改`[blogRoot]\themes\butterfly\layout\includes\rightside.pug`

```
...
button#go-up(type="button" title=_p("rightside.back_to_top"))
  i.fas.fa-arrow-up
  span#percent

+button#go-down(type="button" title="直达底部" onclick="btf.scrollToDest(document.body.scrollHeight, 500)")
+  i.fas.fa-arrow-down
```
