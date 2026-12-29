---
title: Butterfly给首页首个文章添加class
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/e8d2f03e
published_at: '2024-03-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 给首页文章卡片套一层class，可以根据自己喜好调整样式。点击文章卡片非链接处，可以跳转至文章页
license: 版权归原作者所有
content_hash: sha256:6f63eb802ce1bdfb02089d857ca6dd88e384cc3f2993a5d20dc020611d287781
---

> **原文标题**：Butterfly给首页首个文章添加class
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/e8d2f03e>
> **发布日期**：2024-03-17 ｜ **归档日期**：2026-12-29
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

## 效果

![已换成轮播图](./images/01.webp)

## 参考链接

[🔗 站外链接，请注意甄别

Butterfly给首页首个文章卡片加个class

轻笑Chuckle](/go.html?u=aHR0cHM6Ly93d3cucWNxeC5jbi9hcnRpY2xlL2RiZGU4NDVkLmh0bWw%3D)

## 修改方案

### 1. 修改`post-ui.pug`

修改`[blogRoot]\themes\butterfly\layout\includes\mixins\post-ui.pug`

```
mixin postUI(posts)
  each article , index in page.posts.data
+    - let link = article.link || article.path
+    - let lastPost = firstpost !== 1 && is_current('/') ? true : false
+    - var firstpost = 1
+    div(class = (lastPost === true ? 'recent-post-item firstpost-item' : 'recent-post-item'))
-    #recent-post-item
      -
-        let link = article.link || article.path
        let title = article.title || _p('no_title')
	...
```

![](./images/02.webp)

### 2. 添加`layout.css`

```css
@media screen and (min-width: 1200px) {
    /* 首个文章样式修改 */
    #recent-posts > .recent-post-item.firstpost-item {
        max-height:324px;
        height: 18em !important;
        width:100%;/*文章容器容器宽度*/
        display: flex; /* 使用 Flexbox 布局 */
        flex-direction: row; /* 子元素横向排列 */
    }
    #recent-posts > .recent-post-item.firstpost-item .post_cover {
        width: 80%; /*图片封面宽度*/
        height: 300px;/*图片封面高度*/
    }
    #recent-posts > .recent-post-item.firstpost-item > .recent-post-info > .article-title {
        -webkit-line-clamp: 1;/*控制标题的行数*/
        margin-top: 0.5rem; /*控制标题的上间距*/
        margin-bottom: 0.5rem;/*控制标题的下间距*/
        font-size: 1.5em; /*控制标题的字体大小*/
        line-height: 1.5;/*控制标题的行高*/
    }
}
```

## 附加：点击文章卡片进入文章页

[🔗 站外链接，请注意甄别

子级a标签href避免触发父级onclick的方法，子元素阻止冒泡

张洪Heo](/go.html?u=aHR0cHM6Ly9ibG9nLnpoaGVvLmNvbS9wLzc0ZWJmNDU4Lmh0bWw%3D)

### 添加`onclick`函数

在`post-ui.pug`的`.recent-post-item`后加上`onclick=pjax.loadUrl('${url_for(link)}')`

- 添加了首个文章卡片样式
- 未添加

```
mixin postUI(posts)
  each article , index in page.posts.data
+    - let link = article.link || article.path
+    - let lastPost = firstpost !== 1 && is_current('/') ? true : false
+    - var firstpost = 1
+    div(class = (lastPost === true ? 'recent-post-item firstpost-item' : 'recent-post-item') onclick=`pjax.loadUrl('${url_for(link)}')`)
-    #recent-post-item
      -
-        let link = article.link || article.path
        let title = article.title || _p('no_title')
	...
```

![](./images/03.webp)

```
mixin postUI(posts)
  each article , index in page.posts.data
+    - let link = article.link || article.path
+    #recent-post-item(onclick=`pjax.loadUrl('${url_for(link)}')`)
-    #recent-post-item
      -
-        let link = article.link || article.path
        let title = article.title || _p('no_title')
	...
```

![](./images/04.webp)

然后在找到`.article-meta__categories`和`.article-meta__tags`两个`a`标签后面添加`onclick="window.event.cancelBubble=true;"`

![](./images/05.webp)

 旧版（已失效）

因为上述我加了一个事件`onclick=pjax.loadUrl('${url_for(link)}')`，当我们点击文章卡片的时候，可以跳转至相应文章页，但是这会覆盖掉子元素a标签，所以我采用`事件捕获`的方法解决

修改`[blogRoot]\themes\butterfly\source\js\main.js`，添加以下函数

```js
// 首页文章卡片阻断父元素的onclick事件传递
const recentPostItem = document.querySelector('.recent-post-item');
if (recentPostItem) {
  recentPostItem.addEventListener('click', function (event) {
    if (event.target.tagName === 'A') {
      event.stopPropagation();
    }
  }, true);
}
```
