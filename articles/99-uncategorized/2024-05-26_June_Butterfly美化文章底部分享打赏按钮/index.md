---
title: Butterfly美化文章底部分享打赏按钮
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/d228946e
published_at: '2024-05-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 想着把打赏功能加一下，没想到加上后好丑，就调了一下
license: 版权归原作者所有
content_hash: sha256:e1a611f9048d3dd022266f181b72bbb8d1207cd0c0df66b2a3c47d3415f9208c
---

> **原文标题**：Butterfly美化文章底部分享打赏按钮
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/d228946e>
> **发布日期**：2024-05-26 ｜ **归档日期**：2026-12-29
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

见文章底部，**我去除了分享功能**

![参考亦封佬的效果](./images/01.webp)

## 参考链接

样式是~~参考~~（爬自）亦小封佬的

[🔗 站外链接，请注意甄别

爱吃肉的猫

有肉有猫有生活](/go.html?u=aHR0cHM6Ly9tZXVpY2F0LmNvbS8%3D)

## 修改方案

### 1. 修改`post.pug`

修改`[blogRoot]\themes\butterfly\layout\post.pug`

```
block content
  #post
    if top_img === false
      include includes/header/post-info.pug

    article#article-container.post-content!=page.content
    include includes/post/post-copyright.pug
-    .tag_share
+    .post_function
+      .post_function_box
+        if theme.reward.enable && theme.reward.QR_code
+          !=partial('includes/post/reward', {}, {cache: true})
+        a.post-privacy-btn(href='/privacy/')
+          i.fa.fa-lock
+          | 版权声明
      if (theme.post_meta.post.tags)
        .post-meta__tag-list
          each item, index in page.tags.data
            a(href=url_for(item.path)).post-meta__tags #[=item.name]
-      include includes/third-party/share/index.pug

-    if theme.reward.enable && theme.reward.QR_code
-      !=partial('includes/post/reward', {}, {cache: true})
```

完整代码

```
extends includes/layout.pug

block content
  #post
    if top_img === false
      include includes/header/post-info.pug

    article#article-container.post-content!=page.content
    include includes/post/post-copyright.pug
    .post_function
      .post_function_box
        if theme.reward.enable && theme.reward.QR_code
          !=partial('includes/post/reward', {}, {cache: true})
        a.post-privacy-btn(href='/privacy/')
          i.fa.fa-lock
          | 版权声明
      if (theme.post_meta.post.tags)
        .post-meta__tag-list
          each item, index in page.tags.data
            a(href=url_for(item.path)).post-meta__tags #[=item.name]

    //- ad
    if theme.ad && theme.ad.post
      .ads-wrap!=theme.ad.post

    if theme.post_pagination
      include includes/pagination.pug
    if theme.related_post && theme.related_post.enable
      != related_posts(page,site.posts)

    if page.comments !== false && theme.comments && theme.comments.use
      - var commentsJsLoad = true
      !=partial('includes/third-party/comments/index', {}, {cache: true})

```

### 2. 修改`post.styl`

修改`[blogRoot]\themes\butterfly\source\css\_layout\post.styl`，第`158`行左右，将`.tag_share`替换为`.post_function`

```stylus
#post
-  .tag_share
+  .post_function
    &:after
      display: block
      clear: both
      content: ''
```

### 3. 添加样式

标签的`icon`是从[iconfont-阿里巴巴矢量图标库](/go.html?u=aHR0cHM6Ly93d3cuaWNvbmZvbnQuY24v)找的，自行修改哦

```css
/* 文章底栏打赏分享样式 */
.post_function {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0;
}

.post_function_box{
    display: flex;
    align-items: center;
    gap: 10px;
}

.post-reward {
    margin-top: 0 !important;
    width: auto !important;
}

.post-reward .reward-button {
    background: #2ECC71;
    border-radius: 8px;
}

#post .post_function .post_function_box .post-privacy-btn {
    display: flex;
    color: var(--june-white);
    background-color: #3498DB;
    height: 40px;
    border-radius: 8px;
    align-items: center;
    padding: 0 24px;
    gap: 6px;
}

.post-meta__tag-list {
    display: flex !important;
    gap: 10px;
    margin-left: auto;
}

.post_function > .post-meta__tag-list > .post-meta__tags {
    display: flex !important;
    height: 40px;
    border-radius: 8px !important;
    align-items: center;
    margin: 0 !important;
    border: var(--style-border) !important;
    color: var(--font-color) !important;
}

.post-meta__tags:before {
    content: "\e661";
    font-family: iconfont!important;
    font-size: 12px;
    opacity: .4;
    padding-right: 2px
}

.post-reward:hover .reward-button,
.post_function .post_function_box .post-privacy-btn:hover,
.post_function > .post-meta__tag-list > .post-meta__tags:hover {
    color: var(--june-white) !important;
    background-color: var(--june) !important;
    transition: all .6s ease 0s;
}

#pagination.pagination-post{
    margin-top: 20px !important;
}

.post-reward .reward-main .reward-all {
    display: flex !important;
    background: white !important;
    border-radius: 8px;
    border: 1px solid transparent;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1) !important;
}

.post-reward .reward-main .reward-all:before {
    display: none !important;
}

.post-reward .reward-main .reward-all:hover {
    border: 1px solid var(--june);
}

.post-reward .reward-main {
    width: auto !important;
}

@media (max-width: 768px) {
    .post_function {
        flex-direction: column-reverse;
        align-items: flex-start;
    }

    .post-meta__tag-list{
        margin-bottom: 18px;
        margin-left: 0;
    }

    .post-reward {
        display: flex !important;
    }
}
```
