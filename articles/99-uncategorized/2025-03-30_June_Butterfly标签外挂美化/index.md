---
title: Butterfly标签外挂美化
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/7f0440a7
published_at: '2025-03-30'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 其实在17号的时候看到柳神的就想搞过来了，这段时间一直在加班（真是996了），终于抽空把这个copy过来了
license: 版权归原作者所有
content_hash: sha256:5a5b164cad3df462f973f1c5842fb9a42c3ffcd3b44be986c0572388e81abc72
---

> **原文标题**：Butterfly标签外挂美化
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/7f0440a7>
> **发布日期**：2025-03-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

美化前请先阅读

[Butterfly美化总结 | June’s Blog](https://blog.june-pj.cn/posts/8a0c5a62/#28-标签外挂)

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

- 样式预览
- 示例源码

default标签

default 提示块标签

primary标签

primary 提示块标签

success标签

success 提示块标签

info标签

info 提示块标签

warning标签

warning 提示块标签

danger标签

danger 提示块标签

```markdown
{% note default default标签 %}default 提示块标签{% endnote %}

{% note primary primary标签 %}primary 提示块标签{% endnote %}

{% note success success标签 %}success 提示块标签{% endnote %}

{% note info info标签 %}info 提示块标签{% endnote %}

{% note warning warning标签 %}warning 提示块标签{% endnote %}

{% note danger danger标签 %}danger 提示块标签{% endnote %}
```

## 参考链接

[🔗 站外链接，请注意甄别

LiuShen's Blog

清羽飞扬](/go.html?u=aHR0cHM6Ly9ibG9nLmxpdXNoZW4uZnVuLw%3D%3D)

[🔗 站外链接，请注意甄别

纸鹿摸鱼处

纸鹿摸鱼处](/go.html?u=aHR0cHM6Ly9ibG9nLnpoaWx1LmN5b3Uv)

## 修改方案

### 1. 修改`note.js`文件

修改`[blogRoot]\themes\Butterfly\scripts\tag\note.js`

`icon`需要自行添加哦

```js
'use strict'

function postNote(args, content) {
    const typeIcons = {
        info: 'iconfont icon-info',
        primary: 'iconfont icon-plus',
        default: 'iconfont icon-right_1',
        warning: 'fa-regular fa-circle-dot',
        danger: 'fa-regular fa-circle-xmark',
        success: 'fa-regular fa-circle-check'
    }

    const noteType = args[0] || 'note'
    const remainingArgs = args.slice(1)
    let [title, ...styleArgs] = remainingArgs[0]?.startsWith('fa-')
        ? ['', ...remainingArgs]
        : [remainingArgs[0], ...remainingArgs.slice(1)]

    return `<div class="note note-${noteType} ${styleArgs.join(' ')}">
    <div class="note-header">
      <i class="note-icon ${typeIcons[noteType]}"></i>
      ${title ? `<span class="note-title">${title}</span>` : ''}
    </div>
    <div class="note-content">${hexo.render.renderSync({ text: content, engine: 'markdown' })}</div>
  </div>`
}

hexo.extend.tag.register('note', postNote, {ends: true})
hexo.extend.tag.register('subnote', postNote, {ends: true})
```

### 2. 新增`note.css`

```css
/* 标签外挂 */
.note {
    --note-color: #5bc0de;
    --gradient-position: 4em -25em;
    --gradient-size: 30em;

    border-radius: 12px;
    border: 1px solid transparent;
    position: relative;
    margin: 0 0 20px;
    padding-left: 15px !important;
    background-color: var(--june-card-bg);
    box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    transition: all .3s ease;
    background-image:
            radial-gradient(circle at var(--gradient-position), var(--note-color), transparent var(--gradient-size)),
            linear-gradient(var(--note-color) -2000%, transparent);
}

.note[class*="note-"] {
    background-image:
            radial-gradient(circle at var(--gradient-position), var(--note-color), transparent var(--gradient-size)),
            linear-gradient(var(--note-color) -2000%, transparent);
}

.note:hover {
    border-color: var(--note-color);
}

.note.note-warning { --note-color: #f0ad4e; }
.note.note-success { --note-color: #5cb85c; }
.note.note-danger  { --note-color: #d9534f; }
.note.note-info    { --note-color: #5bc0de; }
.note.note-primary { --note-color: #6f42c1; }
.note.note-default { --note-color: #777; }

.note .note-header {
    display: flex;
    align-items: center;
    font-weight: 700;
    margin-bottom: 10px;
    font-size: 1em;
    color: var(--note-color);
}

.note .note-header i.note-icon {
    margin-right: 10px;
    color: inherit;
}

.note .note-content p {
    margin: 0 !important;
}

/* 标签外挂 */
```
