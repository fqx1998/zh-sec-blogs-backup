---
title: Butterfly归档、分类、标签美化
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/136bc46a
published_at: '2024-01-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 原本的归档页面不太好看，就找了改改
license: 版权归原作者所有
content_hash: sha256:14039adcb419ed53b3f6ad32cc9f169b4c6e9d0464923fb3e153b1cfcd71ee2b
---

> **原文标题**：Butterfly归档、分类、标签美化
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/136bc46a>
> **发布日期**：2024-01-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

更新日志

2026

05-18

重构归档页样式：年份标题改为卡片式渐变背景；文章卡片边框改为细线条风格；hover 效果从变色改为边框高亮+阴影；分类/标签文字前添加 `#` 前缀并支持独立点击跳转；新增年份折叠功能（旧年份默认折叠，显示文章预览）；禁用归档页和分类页分页，展示全部文章；暗色模式 hover 阴影适配

## 前言

### 美化之前

本站使用 **Hexo 6.0.0 + Butterfly 4.5.1**，其他版本请按实际情况调整。样式、脚本引入及全局变量用法可参考：

[🏠 站内链接，放心访问

Hexo博客添加自定义css和js文件

June's Blog](/posts/2e57d1d6/)

[🏠 站内链接，放心访问

Butterfly自用全局变量

June's Blog](/posts/cc83de85/)

## 1. 归档页面

### 效果

[🏠 站内链接，放心访问

全部文章

June's Blog](/archives/)

### 参考链接

[🔗 站外链接，请注意甄别

本站的一些样式魔改

ichikaの小窝](/go.html?u=aHR0cHM6Ly9pY2hpa2EuY2MvQXJ0aWNsZS9iZWF1dGlmdWxfTXlCZWF1dGlmdWwv)

### 1. 添加归档页样式

```css
/* 归档页样式 */
.layout.hide-aside {
    max-width: var(--layout-width);
}

#archive, #tag, #category {
    background: var(--june-card-bg);
    padding: 25px 10px;
}

.article-sort-item::before, .article-sort-title::before, .article-sort-title::after {
    content: none;
}

.article-sort .year {
    width: calc(100% - 0.8rem) !important;
    border-bottom: none;
    font-size: 22px;
    font-weight: bold;
    margin: 15px 0.4rem 12px;
    padding: 14px 20px;
    border-radius: 12px;
    background: linear-gradient(135deg, var(--june-card-bg) 0%, var(--june-secondbg) 100%);
    border: 1px solid var(--june-gray);
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
}

.article-sort {
    border: none;
    display: flex;
    flex-wrap: wrap;
    margin: 0 20px;
    padding: 0;
}

.article-sort-item:not(.year) {
    padding: 8px 10px;
    width: calc(50% - 0.8rem);
    margin: 0.4rem;
    border: 1px solid var(--june-gray);
    border-radius: 15px;
    background: var(--june-card-bg);
    transition: var(--transition-time);
    height: 120px;
    overflow: hidden;
    position: relative;
}

.article-sort-item-a {
    position: absolute;
    width: 100%;
    height: 100%;
    z-index: 0;
}

.article-sort-item-categories a, .article-sort-item-tags a {
    pointer-events: auto;
    position: relative;
    z-index: 2;
    color: var(--font-color);
}

.article-sort-item-categories a:hover, .article-sort-item-tags a:hover {
    color: var(--june) !important;
}

.article-sort-item-img {
    transition: var(--transition-time);
    height: 90px;
    width: 140px;
}

.article-sort-item > a > img {
    border-radius: 15px;
}

.article-sort-item-title {
    font-size: 18px;
    padding-left: 10px;
    margin: 10px 0;
    line-height: 25px;
    text-overflow: ellipsis;
}

.article-sort-item-title:hover {
    transform: none;
}

.article-sort-meta {
    height: max-content;
    position: relative;
    z-index: 1;
    display: flex;
    align-items: center;
}

.article-sort-meta > .article-meta-wrap {
    flex: 1;
    min-width: 0;
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
}

.article-sort-meta > .article-sort-item-time {
    flex-shrink: 0;
    white-space: nowrap;
    margin-left: 8px;
}

.article-sort-item-categories, .article-sort-item-tags {
    margin: 0 3px;
    padding: 2px 4px;
    border-radius: 0;
    border: none;
    font-size: 12px;
    transition: var(--transition-time);
    max-width: 150px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    position: relative;
    z-index: 1;
}

.article-sort-item-info > div:not(.article-sort-meta) {
    display: flex;
    min-width: 0;
    overflow: hidden;
}

.article-sort-item-info {
    flex: 1;
    min-width: 0;
    overflow: hidden;
}

.article-sort-item:hover:not(.year) .article-sort-item-info > div:not(.article-sort-meta) .article-sort-item-title {
    flex-shrink: 0;
    max-width: 40%;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

.article-sort-description, .article-sort-item > i {
    width: 0;
    opacity: 0;
    overflow: hidden;
    transition: var(--transition-time);
}

.article-sort-description {
    width: 0;
    height: 59px;
    vertical-align: middle;
    margin: 5px 10px 0 15px;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-box-orient: vertical;
    -webkit-line-clamp: 3;
}

.article-sort-item:hover:not(.year) {
    border-color: var(--june);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.article-sort-item:hover:not(.year) .article-sort-description, .article-sort-item:hover:not(.year) > i {
    opacity: 1;
}

.article-sort-item:hover:not(.year) .article-sort-description {
    flex: 1;
    min-width: 0;
    width: auto;
    overflow: hidden;
}

.article-sort-item:hover:not(.year) .article-sort-item-img {
    transition: var(--transition-time);
    width: 0;
}

.article-sort-item:hover:not(.year) .article-sort-item-title {
    color: var(--font-color) !important;
}

.article-sort-item:hover:not(.year) .article-meta-wrap a, .article-sort-item:hover:not(.year) .article-sort-description, .article-sort-item:hover:not(.year) .article-sort-item-time {
    color: inherit;
}

.article-sort-item:hover:not(.year) .article-sort-item-categories {
    border: none;
}

.article-sort-item:hover:not(.year) .article-sort-item-tags {
    border: none;
}

.article-sort-item:hover:not(.year) .article-sort-item-categories:hover {
    background: none;
    box-shadow: none;
}

.article-sort-item:hover:not(.year) .article-sort-item-tags:hover {
    background: none;
    box-shadow: none;
}

@media screen and (max-width: 768px) {
    .article-sort-item:not(.year) {
        width: 100%;
    }

    .article-sort-meta > .article-meta-wrap {
        display: none;
    }

    .article-sort-item-title {
        font-size: 16px;
    }

    .article-sort-item-img {
        width: 90px;
    }
}
```

### 2. 修改`article-sort.pug`

修改`[blogRoot]\themes\butterfly\layout\includes\mixins\article-sort.pug`

```
mixin articleSort(posts)
  .article-sort
    - var year
    - posts.each(function (article) {
    - let tempYear = date(article.date, 'YYYY')
    - let no_cover = article.cover === false || !theme.cover.archives_enable ? 'no-article-cover' : ''
    - let title = article.title || _p('no_title')
    if tempYear !== year
      - year = tempYear
      .article-sort-item.year= year
    .article-sort-item(class=no_cover)
      - const descText = article.description ? strip_html(article.description) : ''
      a.article-sort-item-a(href=url_for(article.path) title=descText)
      if article.cover && theme.cover.archives_enable
        a.article-sort-item-img(href=url_for(article.path) title=title)
          img(src=url_for(article.cover) alt=title onerror=`this.onerror=null;this.src='${url_for(theme.error_img.post_page)}'`)
      .article-sort-item-info
        div
          a.article-sort-item-title(href=url_for(article.path) title=title)= title
          .article-sort-description= article.description
        .article-sort-meta
          .article-meta-wrap
            if (theme.post_meta.page.categories && article.categories.data.length > 0)
              span.article-sort-item-categories
                each item, index in article.categories.data
                  a(href=url_for(item.path)).article-meta__categories= '# ' + item.name
                  if (index < article.categories.data.length - 1)
                    i.fas.fa-angle-right
            if (theme.post_meta.page.tags && article.tags.data.length > 0)
              each item, index in article.tags.data
                span.article-sort-item-tags
                  a(href=url_for(item.path)).article-meta__tags= '# ' + item.name
                  if (index < article.tags.data.length - 1)
                    span.article-meta__link
          .article-sort-item-time
            i.far.fa-calendar-alt
            time.post-meta-date-created(datetime=date_xml(article.date) title=_p('post.created') + ' ' + full_date(article.date))= date(article.date, config.date_format)
      i.fas.fa-chevron-right
    - })
```

### 3. 年份折叠功能

新增年份折叠 JS，最新年份默认展开，旧年份折叠并显示文章标题预览。

在`source/static/js/categoryFold.js`添加以下代码：

```javascript
/**
 * 归档页/分类页年份折叠功能
 * 最新年份默认展开，旧年份默认折叠并显示文章预览
 */
function initYearFold() {
  var containers = document.querySelectorAll('#category .article-sort, #archive .article-sort, #tag .article-sort');
  if (!containers.length) return;

  containers.forEach(function (container) {
    var yearItems = container.querySelectorAll('.article-sort-item.year');
    if (yearItems.length <= 1) return;

    yearItems.forEach(function (yearItem, index) {
      if (yearItem.dataset.foldInit === 'true') return;
      yearItem.dataset.foldInit = 'true';

      // 收集该年份下的所有文章元素
      var articles = [];
      var next = yearItem.nextElementSibling;
      while (next && !next.classList.contains('year')) {
        articles.push(next);
        next = next.nextElementSibling;
      }

      var count = articles.length;
      if (count === 0) return;

      // 提取前几篇文章标题用于预览
      var previewTitles = [];
      var maxPreview = Math.min(4, count);
      for (var i = 0; i < maxPreview; i++) {
        var titleEl = articles[i].querySelector('.article-sort-item-title');
        if (titleEl) {
          var text = titleEl.textContent.trim();
          if (text.length > 12) text = text.substring(0, 12) + '…';
          previewTitles.push(text);
        }
      }
      if (count > maxPreview) {
        previewTitles.push('等 ' + count + ' 篇');
      }

      // 创建预览元素
      var preview = document.createElement('div');
      preview.className = 'year-fold-preview';
      previewTitles.forEach(function (t) {
        var s = document.createElement('span');
        s.textContent = t;
        preview.appendChild(s);
      });

      // 创建包裹容器
      var wrapper = document.createElement('div');
      wrapper.className = 'year-group-posts';
      articles.forEach(function (el) {
        wrapper.appendChild(el);
      });

      // 插入 DOM：年份标题 -> 预览 -> 文章容器
      yearItem.after(preview);
      preview.after(wrapper);

      // 年份标题添加交互
      yearItem.classList.add('year-foldable');

      // 添加右侧信息区域
      var info = document.createElement('span');
      info.className = 'year-fold-info';

      var badge = document.createElement('span');
      badge.className = 'year-fold-badge';
      badge.textContent = count + ' 篇';

      var arrow = document.createElement('i');
      arrow.className = 'fas fa-angle-right year-fold-arrow';

      info.appendChild(badge);
      info.appendChild(arrow);
      yearItem.appendChild(info);

      // 只有第一个年份默认展开
      if (index > 0) {
        wrapper.classList.add('is-collapsed');
        yearItem.classList.add('is-collapsed');
      }

      // 点击切换
      function toggle() {
        var collapsed = wrapper.classList.contains('is-collapsed');
        if (collapsed) {
          wrapper.classList.remove('is-collapsed');
          yearItem.classList.remove('is-collapsed');
        } else {
          wrapper.classList.add('is-collapsed');
          yearItem.classList.add('is-collapsed');
        }
      }

      yearItem.addEventListener('click', toggle);
    });
  });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initYearFold);
} else {
  initYearFold();
}
document.addEventListener('pjax:complete', initYearFold);
```

对应的折叠样式：

```css
/* 分类页/归档页年份折叠 */
.article-sort-item.year.year-foldable {
    display: flex;
    align-items: center;
    justify-content: space-between;
    transition: all 0.3s ease;
    cursor: url(https://img.june-pj.cn/img/pointer.cur), pointer !important;
    user-select: none;
}

.article-sort-item.year.year-foldable:hover {
    transform: translateX(2px);
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    border-color: var(--june);
}

.year-fold-info {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-left: auto;
}

.year-fold-badge {
    font-size: 12px;
    color: var(--june-fontcolor);
    background: var(--june-card-bg);
    padding: 2px 10px;
    border-radius: 10px;
    font-weight: 500;
    white-space: nowrap;
    border: 1px solid var(--june-gray);
}

.year-fold-arrow {
    font-size: 14px;
    color: var(--june);
    transition: transform 0.3s ease;
    transform: rotate(90deg);
}

.article-sort-item.year.is-collapsed .year-fold-arrow {
    transform: rotate(0deg);
}

.year-group-posts {
    display: flex;
    flex-wrap: wrap;
    width: 100%;
    overflow: hidden;
    max-height: 9999px;
    opacity: 1;
    transition: max-height 0.5s ease-in-out, opacity 0.3s ease, margin 0.3s ease;
}

.year-group-posts.is-collapsed {
    max-height: 0 !important;
    opacity: 0;
    margin: 0;
    padding: 0;
}

/* 折叠时的文章预览 */
.year-fold-preview {
    width: 100%;
    padding: 8px 15px 0;
    font-size: 13px;
    color: var(--june-secondtext);
    line-height: 1.8;
    display: none;
    pointer-events: none;
}

.article-sort-item.year.is-collapsed + .year-fold-preview {
    display: block;
}

.year-fold-preview span {
    display: inline-block;
    margin-right: 12px;
    white-space: nowrap;
}

.year-fold-preview span::before {
    content: '·';
    margin-right: 4px;
    color: var(--june);
}
```

### 4. 禁用分页并隐藏分页器

在`_config.yml`中添加配置，禁用分页：

```yaml
# Category page pagination (0 = show all posts without pagination)
category_generator:
  per_page: 0

# Archive page pagination (0 = show all posts without pagination)
archive_generator:
  per_page: 0

# Tag page pagination (0 = show all posts without pagination)
tag_generator:
  per_page: 0
```

对应 CSS 隐藏分页器：

```css
/* 归档页、分类页、标签页禁用分页后隐藏分页器 */
#archive #pagination,
#category #pagination,
#tag #pagination {
    display: none;
}
```

## 2. 分类、标签页

### 效果

[🏠 站内链接，放心访问

分类

June's Blog](/categories/)

[🏠 站内链接，放心访问

标签

June's Blog](/tags/)

![](./images/01.webp)

![](./images/02.webp)

### 参考链接

[🔗 站外链接，请注意甄别

重构记录 - 3

爱吃肉的猫](/go.html?u=aHR0cHM6Ly9tZXVpY2F0LmNvbS9ibG9nLzM4Lw%3D%3D)

注意

目前只修改了样式，其余的没改

### 1. 追加分类页样式

```css
/* 分类页 */
.category-lists .category-list {
    text-align: center;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    flex-direction: row;
    margin: 5em 0 3em;
}

.category-lists ul {
    padding: 0;
}

.category-lists ul li {
    display: flex;
    width: fit-content;
    font-size: 1.2em !important;
    padding: 0.2em 0.5em;
    background: var(--june-card-bg);
    margin: 0.5em 0.5em;
    border-radius: var(--border-radius-large);
    -webkit-backface-visibility: hidden;
    -webkit-transform-style: preserve-3d;
    border: var(--style-border-always);
    box-shadow: var(--june-shadow-border);
    align-items: center;
}

.category-lists .category-list a {
    color: var(--june-fontcolor) !important;
}

.category-lists ul li:hover {
    background: var(--june);
    color: var(--june-white) !important;
}

.category-lists ul li:hover a {
    color: var(--june-white) !important;
}

.category-lists ul li:hover:before {
    color: var(--june-white) !important;
}

.category-lists ul li:before {
    position: unset;
    width: auto;
    height: auto;
    border: 0;
    border-radius: 0;
    background: 0;
    color: var(--june-fontcolor) !important;
    cursor: pointer;
    content: "\e661" !important;
    font-family: "iconfont" !important;
    opacity: 0.4;
    padding-top: 2px;
    padding-right: 2px;
}

.category-lists .category-list .category-list-count {
    background: var(--june-secondbg);
    padding: 4px 4px;
    border-radius: var(--border-radius-small);
    color: var(--june-secondtext);
    line-height: 1;
    text-align: center;
    min-width: 35px;
    display: inline-block;
    font-size: 1rem;
    box-shadow: var(--june-shadow-border);
}

.category-lists .category-list .category-list-count:before,
.category-lists .category-list .category-list-count:after {
    content: '';
}
```

### 2. 追加标签页样式

```css
/* 标签页 */
#page .tag-cloud-list {
    margin: 5em 0 3em;
}

#page .tag-cloud-list a {
    display: inline-flex;
    color: var(--june-fontcolor) !important;
    font-size: 1.2em !important;
    padding: 0.2em 0.5em;
    background: var(--june-card-bg);
    margin: 0.5em 0.5em;
    border-radius: var(--border-radius-large);
    -webkit-backface-visibility: hidden;
    -webkit-transform-style: preserve-3d;
    border: var(--style-border-always);
    box-shadow: var(--june-shadow-border);
    align-items: center;
}

#page .tag-cloud-list a:before {
    color: var(--june-fontcolor) !important;
    content: "\e661" !important;
    font-family: "iconfont" !important;
    opacity: 0.4;
    padding-top: 2px;
    padding-right: 2px;
}

#page .tag-cloud-list a:hover {
    background: var(--june);
    color: var(--june-white) !important;
}

#page .tag-cloud-list a > sup {
    top: auto;
    background: var(--june-secondbg);
    padding: 4px 4px;
    margin-left: 8px;
    border-radius: var(--border-radius-small);
    color: var(--june-secondtext);
    line-height: 1;
    text-align: center;
    min-width: 35px;
    display: inline-block;
    font-size: 1rem;
    box-shadow: var(--june-shadow-border);
}
```
