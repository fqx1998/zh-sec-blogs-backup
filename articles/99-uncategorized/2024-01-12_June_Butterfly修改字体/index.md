---
title: Butterfly修改字体
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/dd5a9bee
published_at: '2024-01-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 在佬的网站看到喜欢的字体，也跟着改改
license: 版权归原作者所有
content_hash: sha256:c4fe1b759483d931ca2e1deda37a10e630cc1c99531b31da65b6bdeb149b60ea
---

> **原文标题**：Butterfly修改字体
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/dd5a9bee>
> **发布日期**：2024-01-12 ｜ **归档日期**：2026-12-29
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

![](./images/01.webp)

## 参考链接

[🔗 站外链接，请注意甄别

如何修改Hexo主题：Butterfly网站字体

Forever Study](/go.html?u=aHR0cHM6Ly93d3cueXlkbmFzLmNuLzIwMjMvMDEvMjAyMy4wMS4yNi3lpoLkvZXkv67mlLlIZXhv5Li76aKY77yaQnV0dGVyZmx5572R56uZ5a2X5L2TL2luZGV4Lmh0bWw%3D)

[🔗 站外链接，请注意甄别

Butterfly魔改合集

鱼与前端🐟](/go.html?u=aHR0cHM6Ly96bGlubmkuZ2l0aHViLmlvL3Bvc3RzLzEwMzQ4Mjg0NDEv)

警告

如果是用作商业用途，记得先与版权方取得授权

## 修改方案

### 1. 获取字体

我找了别的佬文章里推荐，就下面两个好用一些，GitHub上的资源我就没去找了。

- [字体天下](/go.html?u=aHR0cHM6Ly93d3cuZm9udHMubmV0LmNuLw%3D%3D)
- [天天字体—完全免费的字体下载网站-字体预览 - 天天字体 (ttfont.com)](/go.html?u=aHR0cHM6Ly93d3cudHRmb250LmNvbS8%3D)

这里我就以`阿里巴巴普惠体`[iconfont-阿里巴巴矢量图标库](/go.html?u=aHR0cHM6Ly93d3cuaWNvbmZvbnQuY24vZm9udHMvZGV0YWlsP3NwbT1hMzEzeC5mb250c19pbmRleC5pMS5kOWRmMDU1MTIuN2Y3ZjNhODFHQ21yamEmY25pZD1hZEkxRTdIRjd5bWU%3D)演示

### 2. 添加font文件

新建`[blogRoot]\source\static\css\fonts\font.css`，将下载好的源文件也放进来

![](./images/02.webp)

在`font.css`里添加你喜欢的字体，以前面三个为例，`font-family`的内容填什么都可以

```css
@font-face {
    font-family: 'PuHuiTi_Thin';
    font-display: swap;
    src: url('Alibaba_PuHuiTi/Alibaba_PuHuiTi_2.0_35_Thin_35_Thin.ttf') format('truetype');
}

@font-face {
    font-family: 'PuHuiTi_Light';
    font-display: swap;
    src: url('Alibaba_PuHuiTi/Alibaba_PuHuiTi_2.0_45_Light_45_Light.ttf') format('truetype');
}

@font-face {
    font-family: 'PuHuiTi_Regular';
    font-display: swap;
    src: url('Alibaba_PuHuiTi/Alibaba_PuHuiTi_2.0_55_Regular_55_Regular.ttf') format('truetype');
}
```

如果后缀不是`.ttf`，可以参考下面的

```css
@font-face {
    font-family: 'YourFontName';
    font-display: swap;
    src: url('path/to/your-font.woff2') format('woff2'),
         url('path/to/your-font.woff') format('woff'),
         url('path/to/your-font.ttf') format('truetype'),
         url('path/to/your-font.otf') format('opentype');
}
```

### 3. 修改_config.butterfly.yml

先将`font.css`引入`inject`里

```yaml
inject:
  head:
	- <link rel="stylesheet" href="/static/css/fonts/font.css">  # 字体
```

再修改配置`font`，我是直接修改全局的字体。

```yaml
font:
  global-font-size:
  code-font-size:
  font-family: 'PuHuiTi_Thin'
  code-font-family: "PuHuiTi_Thin"
```

### 题外话

如果你找了很久还是没有找到满意的字体，又喜欢别的佬网站的字体，那么你可以这么做，以我的网站为例。**前端佬可以别看了，就不乱耍大刀了😂**

#### 开扒

首先打开`开发者模式`->`</>元素`，点击下图的按钮，再选择某一段文字。

![](./images/03.webp)

选中后找到边栏的`样式`，筛选`font-family`，找到生效的样式

![](./images/04.webp)

这时候就知道字体的名字叫什么了（一般来说都能找到），之后就可以在网上找到对应的字体资源了。

切记切记

如果用作商业用途，一定要与版权方取得授权
