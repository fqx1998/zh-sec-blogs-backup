---
title: Butterfly美化总结
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/8a0c5a62
published_at: '2024-02-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 持续更新中...网站主题是Butterfly，作者美化网站的经历，基本是借鉴其他博客，一点点cv过来的，怕忘记，就记录下来
license: 版权归原作者所有
content_hash: sha256:33bf7d5570e94a8ecbca77130a14aa31fc7a5582136bc62c66a08f499aea30fa
---

> **原文标题**：Butterfly美化总结
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/8a0c5a62>
> **发布日期**：2024-02-15 ｜ **归档日期**：2026-12-29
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

## 1. 导航栏 nav

[🏠 站内链接，放心访问

Butterfly导航栏美化

June's Blog](/posts/7bed0b4e/)

## 2. 消息弹窗Snackbar

[🏠 站内链接，放心访问

Butterfly消息弹窗Snackbar

June's Blog](/posts/9ef8f034/)

## 3. 右键菜单

[🏠 站内链接，放心访问

Butterfly右键菜单

June's Blog](/posts/267cea1e/)

## 4. 隐藏左栏

### 效果图

修改效果：在一些不需要展示过多信息的界面（如：归档，分类详情，友链等等）隐藏左栏

### 参考链接

忘记是从哪位大佬那借鉴的了，😓

### 修改方案

 修改方案

**1.** 修改`_config.butterfly.yml`

```yml
# aside (側邊欄)
# --------------------------------------

aside:
  enable: true
  hide: false
  button: true
  mobile: true # display on mobile
  position: left # left or right
  display:
    archive: false
    tag: false
    category: false
    flink: false # 友链页隐藏侧栏
```

**2.** 修改`[blogRoot]\themes\butterfly\layout\includes\layout.pug`

```
    - var htmlClassHideAside = theme.aside.enable && theme.aside.hide ? 'hide-aside' : ''
    - page.aside = is_archive() ? theme.aside.display.archive: is_category() ? theme.aside.display.category : is_tag() ? theme.aside.display.tag : page.aside
+    - page.aside = page.type === 'link' ? theme.aside.display.flink : page.aside // - 友链页隐藏侧栏
    - var hideAside = !theme.aside.enable || page.aside === false ? 'hide-aside' : ''
    - var pageType = is_post() ? 'post' : 'page'
```

## 5. 页脚

### 效果图

![](./images/01.webp)

### 参考链接

页脚样式参考过 ichika，旧文章地址目前未确认可用，下面保留本站实现。

[🔗 站外链接，请注意甄别

猹的魔改日记-小小的重写个页脚

贰猹の小窝](/go.html?u=aHR0cHM6Ly9ub2lvbmlvbi50b3AvNDY1MjQuaHRtbA%3D%3D)

### 修改方案

 修改方案

**1.** 添加`footer.pug`文件

新建 `[blogRoot]\themes\butterfly\layout\includes\footer.pug`

```
#footer-wrap
  #footer-left
    .footer-title
      span= config.title + ' | '
      if theme.footer.owner.enable
        - var now = new Date()
        - var nowYear = now.getFullYear()
      if theme.footer.owner.since && theme.footer.owner.since != nowYear
        span.footer-copyright!= `&copy;${theme.footer.owner.since} - ${nowYear} By ${config.author}`
      else
        span.footer-copyright!= `&copy;${nowYear} By ${config.author}`
    .wordcount
    - let allword = totalcount(site)
    span= 'June 已经写了 ' + allword + ' 字，'
    if isNaN(allword)
      - allword= Number(allword.replace('k', ''))
      if allword< 30
        span= "还在努力更新中.. 加油啦！"
      else if allword< 50
        span= "好像写完一本 海明威 的 《老人与海》 了啊"
      else if allword< 70
        span= "好像写完一本 埃克苏佩里 的 《小王子》 了啊"
      else if allword< 90
        span= "好像写完一本 鲁迅 的 《呐喊》 了啊"
      else if allword< 100
        span= "好像写完一本 林海音 的 《城南旧事》 了啊"
      else if allword< 110
        span= "好像写完一本 马克·吐温 的 《王子与乞丐》了！ 了啊"
      else if allword< 120
        span= "好像写完一本 鲁迅 的 《彷徨》 了啊"
      else if allword< 130
        span= "好像写完一本 余华 的 《活着》 了啊"
      else if allword< 140
        span= "好像写完一本 曹禺 的 《雷雨》 了啊"
      else if allword< 150
        span= "好像写完一本 史铁生 的 《宿命的写作》 了啊"
      else if allword< 160
        span= "好像写完一本 伯内特 的 《秘密花园》 了啊"
      else if allword< 170
        span= "好像写完一本 曹禺 的 《日出》 了啊"
      else if allword< 180
        span= "好像写完一本 马克·吐温 的 《汤姆·索亚历险记》 了啊"
      else if allword< 190
        span= "好像写完一本 沈从文 的 《边城》 了啊"
      else if allword< 200
        span= "好像写完一本 亚米契斯 的 《爱的教育》 了啊"
      else if allword< 210
        span= "好像写完一本 巴金 的 《寒夜》 了啊"
      else if allword< 220
        span= "好像写完一本 东野圭吾 的 《解忧杂货店》 了啊"
      else if allword< 230
        span= "好像写完一本 莫泊桑 的 《一生》 了啊"
      else if allword< 250
        span= "好像写完一本 简·奥斯汀 的 《傲慢与偏见》 了啊"
      else if allword< 280
        span= "好像写完一本 钱钟书 的 《围城》 了啊"
      else if allword< 300
        span= "好像写完一本 张炜 的 《古船》 了啊"
      else if allword< 310
        span= "好像写完一本 茅盾 的 《子夜》 了啊"
      else if allword< 320
        span= "好像写完一本 阿来 的 《尘埃落定》 了啊"
      else if allword< 340
        span= "好像写完一本 艾米莉·勃朗特 的 《呼啸山庄》 了啊"
      else if allword< 350
        span= "好像写完一本 雨果 的 《巴黎圣母院》 了啊"
      else if allword< 360
        span= "好像写完一本 东野圭吾 的 《白夜行》 了啊"
      else
        span= "好像写完一本我国著名的 四大名著 了！！！"
    else
      span= "还在努力更新中.. 加油啦！"
  #footer-right
    .footer-totop
      i.fas.fa-chevron-up(onclick='rmf.scrollToTop()')
    .footer-info
      p= '使用Hexo框架 | 基于butterfly修改'
      //a(title='湘公网安备 2023003198号' href='http://www.beian.gov.cn/portal/registerSystemInfo?recordcode=2023003198')= '湘公网安备 2023003198号'
      a(title='湘ICP备2023003198号' href='https://beian.miit.gov.cn/')= '湘ICP备2023003198号'
      //a(title='萌ICP备20223993号' href='https://icp.gov.moe/?keyword=20223993')= '萌ICP备20223993号'
    .footer-service
      a(title='腾讯云' href='https://cloud.tencent.com')
        img(alt='腾讯云' src='https://img.june-pj.cn/img/2024/01/16/tencent.webp')
      a(title='51LA' href='https://www.51.la')
        img(alt='51LA' src='https://cdn.ichika.cc/typora/202211071552427.png!towebp')
      a(title='CC BY-NC-SA 4.0' href='https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh')
        img(alt='CC BY-NC-SA 4.0' src='https://img.june-pj.cn/img/2024/01/16/cc.webp')
```

记得将信息改成自己的

小提示

如果你没有定义`rmf.scrollToTop()`,可以替换为`btf.scrollToDest(0, 500)`

**2.** 添加`footer.css`

```css
/* 页脚 */
.footer_custom_text a{
    margin:0 5px;
}

#footer::before{
    content:none;
}

#footer-wrap{
    color:var(--june-white);
    padding:50px 5% 35px 5%;
    display:flex;
    flex-wrap:wrap;
    background:var(--june-theme);
    position:relative;
}

#footer-wrap > div{
    width:50%;
}

#footer-left{
    text-align:left
}

.footer-title{
    font-size:1.5rem;
    font-weight:bold;
}

.footer-copyright{
    font-size:1rem;
    font-weight:normal;
}

#footer-wrap .footer-button {
    display: flex;
    margin: 15px 0;
}

#footer-wrap .footer-button > a {
    font-size: 1.3rem;
    margin-right:24px;
    transition: 0.2s;
    background: #566573;
    width: 40px;
    height: 40px;
    display: flex;
    border-radius: 50%;
    color: white;
}

#footer-wrap .footer-button > a:hover{
    background:var(--june-theme);
    transition:0.2s;
}

#footer-wrap .footer-button > a i{
    margin:auto;
    line-height:42px;
}

#footer-wrap .iconfont{
    font-size:1.3rem;
}

#footer-right {
    text-align: right;
    height: max-content;
    margin-top: auto;
}

#footer-right p,#footer-right a{
    color:var(--june-white);
}

.footer-totop {
    position: absolute;
    top: 20px;
    left: 50%;
    transform: translateX(-50%);
}

.footer-totop i {
    font-size: 2rem;
    animation: footerToTop 1.2s linear infinite;
}

.footer-info p{
    font-size:14px;
    margin:0;
}

.footer-info a{
    margin-left:20px;
    transition:0.2s;
}

.footer-info a:hover{
    color:var(--june-theme-op)!important;
    transition:0.2s;
}

.footer-info a:hover img{
    filter: none!important;
    transition:0.2s;
}

.footer-service img {
    height: 20px;
    filter: brightness(1000%); /* 将灰度图像提高亮度至白色 */
    margin-left: 20px;
    margin-top: 10px;
    transition: 0.2s;
}

.footer-service img:hover {
    filter: brightness(100%); /* 取消悬停时的滤镜效果 */
    transition: 0.2s;
}

@keyframes footerToTop{
    0%{
        transform:translateY(0);
    }
    60% {
        transform: translateY(-25%);
    }
    100% {
        transform: translateY(0);
    }
}

@media screen and (max-width:768px) {
    #footer-wrap > div {
        width: 100%;
        text-align:center;
    }

    #footer-wrap .footer-button > a{
        margin:0 auto;
    }
}
```

## 6. 关于页面

[🏠 站内链接，放心访问

Butterfly关于页面

June's Blog](/posts/852ff07b)

## 7. 修改字体

[🏠 站内链接，放心访问

Butterfly修改字体

June's Blog](/posts/dd5a9bee/)

## 8. 顶栏图片

### 效果图

![](./images/02.webp)

### 参考链接

[🏠 站内链接，放心访问

Butterfly顶栏Banner图片

June's Blog](/posts/dfa52aec/)

## 9. 友情链接页面

[🏠 站内链接，放心访问

Butterfly友链页面

June's Blog](/posts/113c8b09/)

## 10. loading动画

### 效果

[![](./images/03.webp)](https://img.june-pj.cn/img/2024/01/17/image-20240117144322507.png)

[![](./images/04.webp)](https://img.june-pj.cn/img/2024/01/17/image-20240117144402007.png)

### 参考链接

[🏠 站内链接，放心访问

Butterfly头像加载动画

June's Blog](/posts/7c35b7f1/)

## 11. 站点title

### 修改方案

 修改方案

**1.** 添加脚本

新建 `source/static/js/title.js`：

```js
(() => {
  if (window.__juneTitleBound) return;
  window.__juneTitleBound = true;
  let originTitle = document.title;
  let timer;
  document.addEventListener('pjax:complete', () => {
    clearTimeout(timer);
    originTitle = document.title;
  });
  document.addEventListener('visibilitychange', () => {
    clearTimeout(timer);
    if (document.hidden) {
      document.title = '404 Not Found';
    } else {
      document.title = 'ヾ(≧∇≦*)ゝ嘿嘿，上当了吧';
      timer = setTimeout(() => { document.title = originTitle; }, 2000);
    }
  });
})();
```

然后在 `_config.butterfly.yml` 的 `inject.bottom` 里引入。

```yaml
inject:
  bottom:
    - <script defer src="/static/js/title.js"></script>
```

如果和我一样用了 JS 自动注入，就在 `source/static/js/_inject.yml` 的 `bottom` 里添加文件名，不要重复引入。这里绑定了全局事件的脚本设为 `pjax: false`，避免切换页面时重复绑定。

**2.** 标题恢复

本站现有 `title.js` 在首次执行时保存 `document.title`。如果脚本改成全站只加载一次，PJAX 切换文章后这个标题就可能过期；如果每次切换都执行整段脚本，又容易累积监听器。

这里让事件只绑定一次，切换文章后通过 `pjax:complete` 更新标题。切换标签页时也会先清掉上一个定时器，避免恢复成旧标题。

不喜欢伪装 404 的文案，可以直接改成“我先在这里等你”。搜索结果的标题仍应由页面的正常 `<title>` 提供。

## 12. 侧栏aside

### 效果

| ![](./images/05.webp) | ![](./images/06.webp) |
| --- | --- |
|  |

### 参考链接

[🏠 站内链接，放心访问

Butterfly侧栏卡片样式美化

June's Blog](/posts/a211ecb5/)

## 13. 调整页面宽度

### 参考链接

[🔗 站外链接，请注意甄别

Hexo Butterfly宽屏适配指北

Ariasakaの小窝](/go.html?u=aHR0cHM6Ly9ibG9nLnlhcmlhLnRvcC9wb3N0cy9kMWZjNzU5Lw%3D%3D)

## 14. 首页双栏文章

### 参考链接

[🔗 站外链接，请注意甄别

Hexo Butterfly宽屏适配指北

Ariasakaの小窝](/go.html?u=aHR0cHM6Ly9ibG9nLnlhcmlhLnRvcC9wb3N0cy9kMWZjNzU5Lw%3D%3D)

## 15. 即刻短文

[🏠 站内链接，放心访问

Butterfly即刻短文

June's Blog](/posts/73e89de/)

## 16. 归档、分类、标签美化

[🏠 站内链接，放心访问

Butterfly归档、分类、标签美化

June's Blog](/posts/136bc46a/)

## 17. 文章版权样式

[🏠 站内链接，放心访问

Butterfly文章版权卡片美化

June's Blog](/posts/c5f8ebdd/)

## 18. 右下角悬浮菜单

[🏠 站内链接，放心访问

Butterfly右下角悬浮菜单

June's Blog](/posts/64f3c586/)

## 19. 文章统计

[🔗 站外链接，请注意甄别

Hexo 博客文章统计图

Eurkon](/go.html?u=aHR0cHM6Ly9ibG9nLmV1cmtvbi5jb20vcG9zdC8xMjEzZWY4Mi5odG1s)

## 20. 版权声明页面

[🏠 站内链接，放心访问

Butterfly独立版权声明页面

June's Blog](/posts/f07dea0c/)

## 21. 随机访问一篇文章

### 修改方案

 修改方案

**1.** 生成站点地图

```sh
npm install hexo-generator-baidu-sitemap
```

在站点 `_config.yml` 合并：

```yaml
baidusitemap:
  path: baidusitemap.xml
```

**2.** 添加脚本

新建 `source/static/js/randomPost.js`：

```js
(() => {
  let pending = false;
  window.toRandomPost = async () => {
    if (pending) return;
    pending = true;
    try {
      const res = await fetch('/baidusitemap.xml');
      if (!res.ok) throw new Error('sitemap HTTP ' + res.status);
      const doc = new DOMParser().parseFromString(await res.text(), 'application/xml');
      if (doc.querySelector('parsererror')) throw new Error('Invalid sitemap XML');
      const current = location.pathname.replace(/\/$/, '');
      const candidates = [...new Set(Array.from(doc.querySelectorAll('url loc'), el => el.textContent.trim()))]
        .map(value => new URL(value, location.origin))
        .filter(url => url.origin === location.origin && url.pathname.startsWith('/posts/') && url.pathname.replace(/\/$/, '') !== current);
      if (!candidates.length) return;
      location.assign(candidates[Math.floor(Math.random() * candidates.length)].href);
    } catch (err) {
      console.error('Random post redirect failed:', err);
    } finally {
      pending = false;
    }
  };
})();
```

然后在 `_config.butterfly.yml` 的 `inject.bottom` 里引入。

```yaml
inject:
  bottom:
    - <script defer src="/static/js/randomPost.js"></script>
```

如果和我一样用了 JS 自动注入，就在 `source/static/js/_inject.yml` 的 `bottom` 里添加文件名，不要重复引入。这里绑定了全局事件的脚本设为 `pjax: false`，避免切换页面时重复绑定。

**3.** 添加按钮

Markdown 页面可以直接放下面的按钮；在导航模板里添加时，沿用相同的 `onclick` 即可。

```html
<button type="button" onclick="toRandomPost()">随便逛逛</button>
```

这份这版代码保留本站读取 `baidusitemap.xml` 的方案，补了 HTTP 状态检查、XML 解析错误、同源和文章路径过滤。原代码最多重试十次避开当前页，这里直接先从候选列表排除，只有一篇文章时也不会无休止循环。

示例默认站点部署在域名根目录、文章路径为 `/posts/`。使用子目录或其他永久链接规则时，需要一起改 `fetch` 地址和路径过滤，不能只改其中一个。

## 22. 提高网站访问速度

小提示

在[店长](/go.html?u=aHR0cHM6Ly9ha2lsYXIudG9wLw%3D%3D)的建议下，把插件都改为了源码版，更换了`cdn`，现在访问速度快了很多

[🔗 站外链接，请注意甄别

Butterfly CDN链接更改指南，替换jsdelivr提升访问速度

张洪Heo](/go.html?u=aHR0cHM6Ly9ibG9nLnpoaGVvLmNvbS9wLzc5MDA4N2Q5Lmh0bWw%3D)

## 23. 鼠标样式

### 修改方案

 修改方案

新增`cursors.css`

```css
/* 鼠标样式 */
body {
    cursor: url(https://img.june-pj.cn/img/default.cur),
    default;
}
a,
img {
    cursor: url(https://img.june-pj.cn/img/pointer.cur),
    default;
}
```

## 24. 足迹页

### 效果图

[🏠 站内链接，放心访问

藏宝阁

June's Blog](/collect/)

![](./images/07.webp)

[🏠 站内链接，放心访问

Butterfly藏宝阁收藏卡片页面

June's Blog](/posts/916fa6dd/)

## 25. 持久化url

我使用的`hexo-abbrlink`插件

[🔗 站外链接，请注意甄别

优化 Hexo 网站的永久链接格式

Dejavu's Blog](/go.html?u=aHR0cHM6Ly9ibG9nLmRlamF2dS5tb2UvcG9zdHMvaGV4by1wZXJtYWxpbmtzLw%3D%3D)

## 26. SEO搜索引擎收录

[🔗 站外链接，请注意甄别

Butterfly 进阶篇（一） - SEO 优化搜索引擎收录

悠悠の哉](/go.html?u=aHR0cHM6Ly9xbWlrZS50b3AvcG9zdHMvMmExYjVhNjI%3D)

## 27. 卡片边框

### 修改方案

 修改方案

修改`[blogRoot]\themes\butterfly\source\css\_global\function.styl`的`cardHover`部分

```stylus
// card hover
.cardHover
  border-radius: 8px
  background: var(--card-bg)
  box-shadow: var(--card-box-shadow)
  transition: all .3s
+  border: 1px solid transparent

  &:hover
    box-shadow: var(--card-hover-box-shadow)
+    border: 1px solid var(--june-border)
```

 小贴士

原本我只在hover的时候加了个border，但是每次鼠标滑过的时候，页面布局都会变动，于是我这只小趴菜就去问ChatGPT

边框浮动问题

在你的CSS代码中，当鼠标悬停在卡片上时，通过添加`border: 1px solid var(--june-border);`属性，你引入了一个1像素宽度的边框。这个边框的添加会改变卡片的尺寸，因为边框会占用一定的空间。

这种改变可能会导致卡片的宽度增加，从而导致卡片中的文字发生换行，因为它们现在必须适应较小的可用宽度。如果在未悬停时没有边框，鼠标悬停时添加了边框，这种尺寸变化可能会导致文字重新布局，导致换行。

于是才解决😓

## 28. 标签外挂

警告

原本采用的是插件版，但是因为`cdn`访问过慢，现已改为源码版，并修改了cdn

采用的店长的`Tag Plugins Plus`，但是引用链接的样式我不是很喜欢，于是找了洪哥的方案，修修改改。

[🔗 站外链接，请注意甄别

Tag Plugins Plus

Akilarの糖果屋](/go.html?u=aHR0cHM6Ly9ha2lsYXIudG9wL3Bvc3RzLzYxNWUyZGVjLw%3D%3D)

[🔗 站外链接，请注意甄别

Hexo的Butterfly魔改教程：网址卡片外置标签

张洪Heo](/go.html?u=aHR0cHM6Ly9ibG9nLnpoaGVvLmNvbS9wL2NjYWY5MTQ4Lmh0bWw%3D)

### 修改方案

 修改方案

下面粘出我的样式

```css
#article-container .tag-Link {
    background: var(--june-secondbg);
    border-radius: 12px!important;
    display: flex;
    border: var(--style-border);
    flex-direction: column;
    padding: 0.5rem 1rem;
    border-width: 1px!important;
    margin-top: 1rem;
    text-decoration: none!important;
    color: var(--june-fontcolor);
    margin-bottom:10px
}
#article-container .tag-Link:hover {
    border-color: var(--june-theme);
    background-color: var(--june-theme);
    --gcolor: white!important;
    box-shadow: 0 0 5px var(--june-theme);
}

#article-container .tag-Link .tag-link-tips {
    border-bottom: var(--style-border);
    padding-bottom: 4px;
    font-size: 0.6rem;
    color: var(--june-gray);
    font-weight: normal;
}

#article-container .tag-Link:hover .tag-link-tips {
    color: var(--june-white);
}

#article-container .tag-Link .tag-link-bottom {
    display: flex;
    margin-top: 0.5rem;
    align-items: center;
    justify-content: space-around;
}

#article-container .tag-Link .tag-link-bottom .tag-link-left {
    width: 60px;
    min-width: 60px;
    height: 60px;
    background-size: cover;
}

#article-container .tag-Link .tag-link-bottom .tag-link-right {
    margin-left: 1rem;
}

#article-container .tag-Link .tag-link-bottom .tag-link-right .tag-link-title {
    font-size: 1rem;
    line-height: 1.2;
}

#article-container .tag-Link .tag-link-bottom .tag-link-right .tag-link-sitename {
    font-size: 0.7rem;
    color: var(--june-gray);
    font-weight: normal;
    margin-top: 4px;
}

#article-container .tag-Link:hover .tag-link-bottom .tag-link-right .tag-link-sitename {
    color: var(--june-white);
}

#article-container .tag-Link .tag-link-bottom i {
    margin-left: auto;
}

.tag-link-title{
    color:var(--gcolor);
}
```

小提示

folding折叠栏样式失效，可以执行`npm install hexo-butterfly-tag-plugins-plus@1.0.5 --save`，也可能是`cdn`没加载出来，多刷新几次或者更换源码版即可

他的样式我也按照[安知鱼](/go.html?u=aHR0cHM6Ly9ibG9nLmFuaGV5dS5jb20v)大佬的调整了一下

```css
/* 折叠栏样式 */
details.folding-tag[open] {
    border-radius: 15px !important;
    border-color: var(--june-main) !important;
    border: 1px solid var(--june-main) !important;
}

li details.folding-tag {
    border-radius: 8px;
}

li details.folding-tag summary {
    border-radius: 8px;
}

details.folding-tag {
    transition: border 0s ease !important;
    border: none !important;
}

details.folding-tag[open] > summary {
    color: var(--june-white) !important;
    background: var(--june-main) !important;
    border: 1px solid var(--june-main) !important;
    border-top: none !important;
    border-left: none !important;
    border-right: none !important;
    border-bottom-left-radius: 0 !important;
    border-bottom-right-radius: 0 !important;
}
details.folding-tag > summary {
    border: var(--style-border) !important;
    background: var(--june-card-bg);
    border-radius: 14px !important;
    box-shadow: var(--june-shadow-border);
    color: var(--font-color) !important;
    user-select: none;
}
details.folding-tag > summary::marker {
    color: var(--june-main);
    font-size: 16px;
}
details.folding-tag > summary::before {
    content: " ";
    margin-right: 2px;
}
details.folding-tag[open] > div.content {
    border-radius: 0 0 16px 16px;
}
details.folding-tag summary:hover::marker {
    color: var(--june-white);
}
details.folding-tag[open] > summary::marker {
    color: var(--june-white);
}
details.folding-tag summary:hover {
    cursor: pointer;
    background: var(--june-main) !important;
    color: var(--june-white) !important;
    transition: 0.3s;
    box-shadow: var(--june-shadow-main);
}
details .content > *:nth-child(1) {
    margin-top: 0 !important;
}

.flink details.folding-tag[open] > div.content {
    padding: 20px;
    margin: 0px;
    margin-top: 0;
}
```

标签美化

[🏠 站内链接，放心访问

Butterfly标签外挂美化

June's Blog](/posts/7f0440a7/)

## 29. Twikoo评论

我采用的是`Vercel`部署，以`Mongodb`作为数据库。跟着视频教程一步步做就可以。

[🔗 站外链接，请注意甄别

Vercel-部署

Twikoo 文档](/go.html?u=aHR0cHM6Ly90d2lrb28uanMub3JnL2JhY2tlbmQuaHRtbCN2ZXJjZWwt6YOo572y)

### 修改方案

 修改方案

**1.** 邮件回复样式

原参考教程已失效，暂未找回邮件模板，后续补充。

**2.** 评论输入提醒

[🏠 站内链接，放心访问

Twikoo输入提示与评论区样式

June's Blog](/posts/3b61be69/)

**3.** 测试正常，评论时收不到邮件

[🔗 站外链接，请注意甄别

配置完成，测试邮件收发正常，但是正常评论的时候即发不出去也收不到提醒 · Issue #625 · twikoojs/twikoo

github](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL3R3aWtvb2pzL3R3aWtvby9pc3N1ZXMvNjI1)

**4.** 评论区样式

```css
.tk-extras {
    padding-bottom: 15px;
    border-bottom: 2px dashed var(--hr-border)
}

.tk-extra {
    border: var(--style-border);
    padding: 4px 6px 4px 6px;
    border-radius: 8px;
    margin-right: 4px!important
}

.tk-expand {
    margin-top: 16px;
    background-color: var(--june-secondbg);
    color: var(--june-fontcolor);
    border-radius: 8px;
    border: var(--style-border);
}

.tk-expand:hover {
    background-color: var(--june)!important;
    color: var(--june-white)
}
```

**5.** 表情包配置

[🔗 站外链接，请注意甄别

Twikoo 添加自定义表情包

Mo的记事簿](/go.html?u=aHR0cHM6Ly9ibG9nLnhpb3dvLm5ldC9wb3N0cy83NTllOGM3NC8%3D)

**6.** 表情包放大预览

[🏠 站内链接，放心访问

Twikoo自定义表情包与悬停预览

June's Blog](/posts/e3321bb4/)

**7.** 评论数据备份

[🔗 站外链接，请注意甄别

使用 GitHub Actions 自动备份 Twikoo 评论数据

小嘉的部落格](/go.html?u=aHR0cHM6Ly9ibG9nLmltemp3LmNuL3Bvc3RzL2UzN2NmZGFjLw%3D%3D)

 小插曲

我在跟着教程做的时候出了点小问题，`workflow`的时候爬不到数据，一看是403

![action日志报错](./images/08.webp)

然后我看日志，以为是没读到`secrets`的值，拉到本地后，给参能运行。折腾了好久，想看`Action`读没读到，结果怎么打印都是`*`，最后还是打印长度才确定没问题。

后面我一想，本地没问题，`Action`有问题，会不会是被`Vercel`搭的`Twikoo`评论给墙了（因为我挂了`cf`），于是把`cf`的`dns`一关，就能访问了

万能的糖果屋

可以不用关`dns`，把安全性的自动程序关掉就行（感谢群里的佬教我）

![cf关掉安全性自动程序](./images/09.webp)

## 30. FriendCircle朋友圈

[🏠 站内链接，放心访问

Butterfly友链朋友圈FriendCircle

June's Blog](/posts/28141906)

## 31. 首页首个文章添加class

[🏠 站内链接，放心访问

Butterfly给首页首个文章添加class

June's Blog](/posts/e8d2f03e)

## 32. 那年今日（历史上的今天）

[🏠 站内链接，放心访问

Butterfly那年今日（历史上的今天）

June's Blog](/posts/a3b1623a)

## 33. 本站运行时间

[🏠 站内链接，放心访问

Butterfly页脚网站运行时间

June's Blog](/posts/f2a47765/)

## 34. 轮播图Swiper

[🏠 站内链接，放心访问

Butterfly首页轮播图Swiper（源码版）

June's Blog](/posts/811bada5)

## 35. 分类磁贴（简略版）

[🔗 站外链接，请注意甄别

教程：hexo-magnet 插件 1.0

小冰博客](/go.html?u=aHR0cHM6Ly96ZmUuc3BhY2UvcG9zdC9oZXhvLW1hZ25ldC5odG1s)

### 修改方案

 修改方案

样式调整（自用）

因为我首页双栏是直接调整样式的，所以挂载在`.recent-posts`里元素的样式可能有点小问题，所以稍微调整了一下

修改`temple_html`字段，新增样式`margin-top: 20px;`

```yml
temple_html: '<div class="recent-post-item" style="width: 100%; height: auto; margin-top: 20px;"><div id="catalog_magnet">${temple_html_item}</div></div>'
```

 监视器（感觉效率不高，没用）

在`ChatGPT`的帮助下，实现了，但是感觉会比较慢，就没用

```js
// 监视器回调函数
var mutationCallback = function(mutationsList, observer) {
    for(var mutation of mutationsList) {
        if (mutation.type === 'childList') {
            var parent = document.querySelectorAll('.recent-post-item > #catalog_magnet')[0];
            if (parent) {
                parent.parentNode.classList.add('catalog_magnet_style');
                observer.disconnect(); // 一旦找到目标元素，停止监视
            }
        }
    }
};

// 配置监视器
var observer = new MutationObserver(mutationCallback);

// 配置监视器以监视根节点
observer.observe(document.body, {
    childList: true, // 子节点的变动
    subtree: true // 包括后代节点
});
```

 旧版调整方案（已弃用）

之前的做法是找到父元素class为`recent-post-item`且子元素id为`catalog_magnet`，然后对其父元素添加样式`catalog_magnet_style`，但是这样只会在加载页面时生效，通过`a标签`跳转到根路径时不生效，不知道啥问题，我debugger调试的时候明明加上样式了的😭

```js
// 定义一个函数来执行你的 JavaScript 代码
function executeCodeOnRootPath() {
    var parent = document.querySelectorAll('.recent-post-item > #catalog_magnet')[0];
    if (parent) {
        parent.parentNode.classList.add('catalog_magnet_style');
    }
}

// 检查当前页面路径是否为根路径
function checkRootPath() {
    if (window.location.pathname === '/') {
        executeCodeOnRootPath();
    }
}

// 页面加载完成时检查一次路径
window.onload = function() {
    checkRootPath();
};

// 监听所有 <a> 标签的点击事件
document.addEventListener('click', function(event) {
    // 获取点击的元素
    var target = event.target;

    // 检查点击的元素是否为 <a> 标签
    if (target.tagName === 'A') {
        // 获取链接的目标路径
        var href = target.getAttribute('href');
        if (href === '/') {
            // 如果目标路径为根路径，则执行你的 JavaScript 代码
            executeCodeOnRootPath();
        }
    }
});
```

## 36. TianliGPT

[🏠 站内链接，放心访问

Butterfly接入TianliGPT文章摘要

June's Blog](/posts/1547939e/)

字段配置：`let tianliGPT_Title = "文章摘要"; let tianliGPT_Name="June";`

![甜梨酱的gpt](./images/10.webp)

## 37. Toc目录卡片

可能我的版本有问题，`_config.butterfly.yml`里的`nav`可以直接配置

### 修改方案

 修改方案

**1.** 固定 Toc 目录卡片

在文章页面，滑动滚轮时Toc会随着一起上下移动，参考鹊楠（原站目前无法访问）佬的意见，稍微修改了一下，下面两种任选其一即可

- 添加css样式
- 修改aside.styl

```css
@media screen and (min-width: 900px) {
    #aside-content .sticky_layout {
        top: 70px !important;
    }
}
```

修改`[blogRoot]\butterfly\source\css\_layout\aside.styl`，大概在第`82`行左右

```stylus
  ...
  .sticky_layout
    +minWidth900()
      position: sticky
      position: -webkit-sticky
-      top: 20px
+      top: 70px
      transition: top .3s
  ...
```

**2.** Toc 目录卡片点击后文章定位调整

点击目录时，如果点击的是当前位置之前的目录，文章定位没被遮挡；但如果点击当前位置之后的目录，文章就会被导航栏遮挡

修改`[blogRoot]\butterfly\source\js\utils.js`，找到函数`scrollToDest`，大概在第`123`行左右

```diff
  scrollToDest: (pos, time = 500) => {
    const currentPos = window.pageYOffset
-    if (currentPos > pos) pos = pos - 70
+    pos = pos - 70

    if ('scrollBehavior' in document.documentElement.style) {
      window.scrollTo({
        top: pos,
        behavior: 'smooth'
      })
      return
    }
```

## 38. 热评弹幕

[🏠 站内链接，放心访问

Butterfly热评弹幕

June's Blog](/posts/2bf217d4)

## 39. 和风天气卡片

请注意

该插件在2024年5月1日停止服务

下面保留当时的样式，插件已停用，不再按旧教程接入。

旧插件创建页面已无法访问，这一项仅保留历史记录。

[🔗 站外链接，请注意甄别

Butterfly主题的一些侧边栏插件

Ariasakaの小窝](/go.html?u=aHR0cHM6Ly9ibG9nLnlhcmlhLnRvcC9wb3N0cy80YWUyZWM0MS8%3D)

### 修改方案

 修改方案

适配夜晚

```css
#he-plugin-standard {
    width: 100% !important;
    margin-bottom: 20px !important;
}

.wv-n-h-now-aqi-item {
    display: none;
}

.wv-n-h-now-tmp > span, .wv-n-h-now-txt > span, .wv-n-h-now-rain > span[data-v-6ffbc261], .wv-lt-location > span, .wv-lt-location > a, .wv-lt-refresh a, .wv-f-forecast-date > a, .wv-f-forecast-tmp > a {
    color: var(--font-color) !important;
    font-family: 'HYTMR', serif !important;
    font-size: 14px
}
```

## 40. 移动端侧边栏悬浮窗

[🔗 站外链接，请注意甄别

Butterfly fixed card widget

Akilarの糖果屋](/go.html?u=aHR0cHM6Ly9ha2lsYXIudG9wL3Bvc3RzLzQ1MWFjNWY4Lw%3D%3D)

### 修改方案

 修改方案

**1.** 样式调整

微调了一下店长的样式`fixed_card_widget.styl`

```stylus
// 垂直居中卡片样式（排除toc目录卡片）
.fixed-card-widget
  &:not(#card-toc)
    visibility visible!important
    display block!important
    position fixed!important
    bottom 0
    left 0
    top 0
    right 0
    margin auto
    margin-bottom auto!important
    margin-top auto!important
    max-width 300px
    max-height 85%
    width auto
    height fit-content
    overflow-y: scroll
    z-index 999
    animation rotateX 0.5s ease
    animation-fill-mode forwards
    &::-webkit-scrollbar
      width: 0
// 针对说说卡片做样式兼容适配
.card-shuo
  &.fixed-card-widget
    #artitalk_main
      max-height 460px
      overflow scroll
      &::-webkit-scrollbar
        display: none
    #operare_artitalk
      .c2
        z-index 1000
// 针对标签卡片做样式兼容适配
.card-tags
  &.fixed-card-widget
    .card-tag-cloud
      max-height 460px
      overflow scroll
      &::-webkit-scrollbar
        display: none
// 控制手机端可见
@media screen and (max-width: 768px)
  div#fixedcard-dashboard
    display flex!important
// 侧栏悬浮按钮样式
div#fixedcard-dashboard
  position fixed
  top 150px
  width fit-content
  height 40px
  opacity 0.3
  transition all 0.5s
  display none
  background rgba(255,255,255,0.9)
  padding 5px 10px
  border-top-right-radius 20px
  border-bottom-right-radius 20px
  z-index 1000
  &:hover
    opacity 1
    button
      &.fixedcard-activebtn
        width 30px
        opacity 1
        pointer-events all
// 按钮样式
button
  &.fixedcard-activebtn
    width 0px
    height 30px
    transition all .5s
    display flex
    opacity 0
    align-items center
    justify-content space-around
    pointer-events none
    color #757273
// 悬浮按钮头像
.fixedcard-user-avatar
  display inline-block
  img
    &.fixedcard-user-avatar-img
      width 30px
      height 30px
      border-radius 50%
// 悬浮按钮夜间模式适配
[data-theme="dark"]
  div#fixedcard-dashboard
    background rgba(55,55,55,0.9)
  button
    &.fixedcard-activebtn
      color #bcbdbd

// 卡片开启动画效果
@keyframes rotateX
  from
    transform rotateX(90deg)
  to
    transform rotateX(0deg)
// 退出蒙版效果
div#quit-box
  position fixed
  display block
  left 0
  top 0
  width 100vh
  height 100vh
  z-index 99
  background rgba(25,25,25,0.3)

[data-theme="dark"]
  div#quit-box
    background rgba(147, 146, 128, 0.3)
```

**2.** JS 逻辑

新建 `source/static/js/fixed_card_widget.js`，控制卡片的显隐逻辑，并在 `_config.butterfly.yml` 的 `inject.bottom` 中引入。

```js
// 侧栏悬浮卡片控制按钮
// 参考：https://akilar.top/posts/451ac5f8/
function FixedCardWidget(type, name, index) {
  var tempcard;
  if (type === "id") {
    tempcard = document.getElementById(name);
  } else {
    tempcard = document.getElementsByClassName(name)[index];
  }

  if (tempcard) {
    if (tempcard.className.indexOf('fixed-card-widget') > -1) {
      RemoveFixedCardWidget();
    } else {
      RemoveFixedCardWidget();
      CreateQuitBox();
      tempcard.classList.add('fixed-card-widget');
    }
  }
}

function CreateQuitBox() {
  var quitBox = '<div id="quit-box" onclick="RemoveFixedCardWidget()"></div>';
  var asideContent = document.getElementById('aside-content');
  if (asideContent) {
    asideContent.insertAdjacentHTML("beforebegin", quitBox);
  }
}

function RemoveFixedCardWidget() {
  var activedItems = document.querySelectorAll('.fixed-card-widget');
  if (activedItems) {
    for (var i = 0; i < activedItems.length; i++) {
      activedItems[i].classList.remove('fixed-card-widget');
    }
  }
  var quitBox = document.getElementById('quit-box');
  if (quitBox) quitBox.remove();
}
```

**3.** inject 引入

```yaml
inject:
  bottom:
    - <script data-pjax defer src="/static/js/fixed_card_widget.js"></script>
```

**4.** Pug 模板调整

因为我只有首页和文章页有侧边栏，所以其他页面点击的时候没有这些卡片，打不开，因此限制了只在首页和文章页显示。

另外把头像按钮的点击事件从”关闭”改为”打开配置中的第一个卡片（用户信息）”，点击后直接展示用户信息卡片，再点一次收起。

`fixed_card_widget.pug`：

```
if is_post() || is_home()
    - const firstCard = is_post() ? theme.fixed_card_widget.post[0] : theme.fixed_card_widget.page[0]
    #fixedcard-dashboard
        if is_post()
            each poitem in theme.fixed_card_widget.post
                button.fixedcard-activebtn(type="button" title=poitem.title onclick=`FixedCardWidget("` + poitem.type + `","` + poitem.name + `","` + poitem.index + `")`)
                    i(class=poitem.icon)
        else
            each paitem in theme.fixed_card_widget.page
                button.fixedcard-activebtn(type="button" title=paitem.title onclick=`FixedCardWidget("` + paitem.type + `","` + paitem.name + `","` + paitem.index + `")`)
                    i(class=paitem.icon)
        .fixedcard-user-avatar.fixedcard-activebtn(onclick=`FixedCardWidget("` + firstCard.type + `","` + firstCard.name + `","` + firstCard.index + `")`)
            img.fixedcard-user-avatar-img(src=url_for(theme.avatar.img) title=config.author)
```

## 41. 来访者信息

[🏠 站内链接，放心访问

Butterfly来访者信息

June's Blog](/posts/829808c4/)

### 修改方案

 修改方案

```js
// 全局变量定义
var ipLoacation;

// 获取来访者信息
function welcometxmap() {
    // 请求数据
    ipLoacation = window.saveToLocal.get('ipLocation');
    if (ipLoacation) {
        // 使用 ipLocation
        showWelcome();
    } else {
        // 数据已过期或不存在
        var script = document.createElement('script');
        var url = `https://apis.map.qq.com/ws/location/v1/ip?key=${txkey}&output=jsonp`;
        script.src = url;
        window.QQmap = function (data) {
            ipLoacation = data;
            // 将数据保存到 localStorage，过期时间设置为 1 天
            window.saveToLocal.set('ipLocation', ipLoacation, 1);
            document.body.removeChild(script);
            delete window.QQmap;
            // 获取到数据后立即显示欢迎信息
            showWelcome();
        };
        document.body.appendChild(script);
    }
}

function getDistance(e1, n1, e2, n2) {
    const R = 6371;
    const { sin, cos, asin, PI, hypot } = Math;
    let getPoint = (e, n) => {
        e *= PI / 180;
        n *= PI / 180;
        return { x: cos(n) * cos(e), y: cos(n) * sin(e), z: sin(n) };
    };

    let a = getPoint(e1, n1);
    let b = getPoint(e2, n2);
    let c = hypot(a.x - b.x, a.y - b.y, a.z - b.z);
    let r = asin(c / 2) * 2 * R;
    return Math.round(r);
}

function showWelcome() {
    if (!ipLoacation) return; // 确保 ipLoacation 存在

    let dist = getDistance(longitude, Latitude, ipLoacation.result.location.lng, ipLoacation.result.location.lat);
    let pos = ipLoacation.result.ad_info.nation;
    let ip;
    let posdesc;

    // 根据国家、省份、城市信息自定义欢迎语
    switch (ipLoacation.result.ad_info.nation) {
        case "日本":
            posdesc = "よろしく，一起去看樱花吗";
            break;
        case "美国":
            posdesc = "Let us live in peace!";
            break;
        case "英国":
            posdesc = "想同你一起夜乘伦敦眼";
            break;
        case "俄罗斯":
            posdesc = "Высушите эту бутылку водки!";
            break;
        case "法国":
            posdesc = "C'est La Vie";
            break;
        case "德国":
            posdesc = "Die Zeit verging im Fluge.";
            break;
        case "澳大利亚":
            posdesc = "一起去大堡礁吧！";
            break;
        case "加拿大":
            posdesc = "拾起一片枫叶赠予你";
            break;
        case "中国":
            pos = ipLoacation.result.ad_info.province + " " + ipLoacation.result.ad_info.city; //  + " " + ipLoacation.result.ad_info.district;
            ip = ipLoacation.result.ip;
            switch (ipLoacation.result.ad_info.province) {
                case "北京市":
                    posdesc = "北——京——欢迎你~~~";
                    break;
                case "天津市":
                    posdesc = "讲段相声吧";
                    break;
                case "河北省":
                    posdesc = "山势巍巍成壁垒，天下雄关铁马金戈由此向，无限江山";
                    break;
                case "山西省":
                    posdesc = "展开坐具长三尺，已占山河五百余";
                    break;
                case "内蒙古自治区":
                    switch (ipLoacation.result.ad_info.city) {
                        case "通辽市":
                            posdesc = "可汗宇宙中心";
                            break;
                        default:
                            posdesc = "天苍苍，野茫茫，风吹草低见牛羊";
                            break;
                    }
                    break;
                case "辽宁省":
                    posdesc = "我想吃烤鸡架！";
                    break;
                case "吉林省":
                    posdesc = "状元阁就是东北烧烤之王";
                    break;
                case "黑龙江省":
                    posdesc = "很喜欢哈尔滨大剧院";
                    break;
                case "上海市":
                    posdesc = "众所周知，中国只有两个城市";
                    break;
                case "江苏省":
                    switch (ipLoacation.result.ad_info.city) {
                        case "南京市":
                            posdesc = "这是我挺想去的城市啦";
                            break;
                        case "苏州市":
                            posdesc = "上有天堂，下有苏杭";
                            break;
                        case "无锡市":
                            posdesc = "无锡太美，无锡太美";
                            break;
                        default:
                            posdesc = "散装是必须要散装的";
                            break;
                    }
                    break;
                case "浙江省":
                    posdesc = "东风渐绿西湖柳，雁已还人未南归";
                    break;
                case "河南省":
                    switch (ipLoacation.result.ad_info.city) {
                        case "郑州市":
                            posdesc = "豫州之域，天地之中";
                            break;
                        case "南阳市":
                            posdesc = "臣本布衣，躬耕于南阳此南阳非彼南阳！";
                            break;
                        case "驻马店市":
                            posdesc = "峰峰有奇石，石石挟仙气嵖岈山的花很美哦！";
                            break;
                        case "开封市":
                            posdesc = "刚正不阿包青天";
                            break;
                        case "洛阳市":
                            posdesc = "洛阳牡丹甲天下";
                            break;
                        default:
                            posdesc = "可否带我品尝河南烩面啦？";
                            break;
                    }
                    break;
                case "安徽省":
                    posdesc = "蚌埠住了，芜湖起飞";
                    break;
                case "福建省":
                    posdesc = "井邑白云间，岩城远带山";
                    break;
                case "江西省":
                    posdesc = "落霞与孤鹜齐飞，秋水共长天一色";
                    break;
                case "山东省":
                    posdesc = "遥望齐州九点烟，一泓海水杯中泻";
                    break;
                case "湖北省":
                    switch (ipLoacation.result.ad_info.city) {
                        case "黄冈市":
                            posdesc = "红安将军县！辈出将才！";
                            break;
                        default:
                            posdesc = "来碗热干面~";
                            break;
                    }
                    break;
                case "湖南省":
                    switch (ipLoacation.result.ad_info.city) {
                        case "衡阳市":
                            posdesc = "老乡见老乡，两眼泪汪汪！";
                            break;
                        default:
                            posdesc = "74751，长沙斯塔克";
                            break;
                    }
                    break;
                case "广东省":
                    switch (ipLoacation.result.ad_info.city) {
                        case "广州市":
                            posdesc = "看小蛮腰，喝早茶了嘛~";
                            break;
                        case "深圳市":
                            switch (ipLoacation.result.ad_info.district) {
                                case "南山区":
                                    posdesc = "好巧！博主也在南山区生活喔~";
                                    break;
                                default:
                                    posdesc = "今天你996了嘛~";
                                    break;
                            }
                            break;
                        case "阳江市":
                            posdesc = "阳春合水！博主家乡~ 欢迎来玩~";
                            break;
                        default:
                            posdesc = "来两斤福建人~";
                            break;
                    }
                    break;
                case "广西壮族自治区":
                    posdesc = "桂林山水甲天下";
                    break;
                case "海南省":
                    posdesc = "朝观日出逐白浪，夕看云起收霞光";
                    break;
                case "四川省":
                    posdesc = "康康川妹子";
                    break;
                case "贵州省":
                    posdesc = "茅台，学生，再塞200";
                    break;
                case "云南省":
                    posdesc = "玉龙飞舞云缠绕，万仞冰川直耸天";
                    break;
                case "西藏自治区":
                    posdesc = "躺在茫茫草原上，仰望蓝天";
                    break;
                case "陕西省":
                    posdesc = "来份臊子面加馍";
                    break;
                case "甘肃省":
                    posdesc = "羌笛何须怨杨柳，春风不度玉门关";
                    break;
                case "青海省":
                    posdesc = "牛肉干和老酸奶都好好吃";
                    break;
                case "宁夏回族自治区":
                    posdesc = "大漠孤烟直，长河落日圆";
                    break;
                case "新疆维吾尔自治区":
                    posdesc = "驼铃古道丝绸路，胡马犹闻唐汉风";
                    break;
                case "台湾省":
                    posdesc = "我在这头，大陆在那头";
                    break;
                case "香港特别行政区":
                    posdesc = "永定贼有残留地鬼嚎，迎击光非岁玉";
                    break;
                case "澳门特别行政区":
                    posdesc = "性感荷官，在线发牌";
                    break;
                default:
                    posdesc = "带我去你的城市逛逛吧！";
                    break;
            }
            break;
        default:
            posdesc = "带我去你的国家逛逛吧";
            break;
    }

    // 根据本地时间切换欢迎语
    let timeChange;
    let date = new Date();
    if (date.getHours() >= 5 && date.getHours() < 11) timeChange = "<span class='welcome-time'>🌤️ 早上好，一日之计在于晨</span>";
    else if (date.getHours() >= 11 && date.getHours() < 13) timeChange = "<span class='welcome-time'>☀️ 中午好，记得午休喔~</span>";
    else if (date.getHours() >= 13 && date.getHours() < 17) timeChange = "<span class='welcome-time'>🕞 下午好，饮茶先啦！</span>";
    else if (date.getHours() >= 17 && date.getHours() < 19) timeChange = "<span class='welcome-time'>🚶‍♂️ 即将下班，记得按时吃饭~</span>";
    else if (date.getHours() >= 19 && date.getHours() < 24) timeChange = "<span class='welcome-time'>🌙 晚上好，夜生活嗨起来！</span>";
    else timeChange = "<span class='welcome-time'>夜深了，早点休息，少熬夜</span>";

    try {
        // 自定义文本和需要放的位置
        document.getElementById("welcome-info").innerHTML =
            `<span>欢迎来自 <b>${pos}</b> 的小伙伴</span><br>
            ${timeChange}<br>
            <span class="welcome-message">${posdesc}</span><br>
            当前位置距<b> June </b>约 <b>${dist}</b> 公里！<br>
            <span>IP地址为：<b>${ip}</b></span>`;
    } catch (err) {
        console.log("无法获取#welcome-info元素", err);
    }
}

// 在页面加载时调用welcometxmap
document.addEventListener('DOMContentLoaded', welcometxmap);
```

## 42. RSS订阅

[🔗 站外链接，请注意甄别

【Hexo博客】配置RSS插件，生成 Atom1.0 或 RSS2.0 摘要文件

百里飞洋](/go.html?u=aHR0cHM6Ly9ibG9nLm1ldGEtY29kZS50b3AvMjAyNC8wNC8xMS8yMDI0LTExLw%3D%3D)

## 43. 美化文章底部分享打赏按钮

[🏠 站内链接，放心访问

Butterfly美化文章底部分享打赏按钮

June's Blog](/posts/d228946e/)

## 44. 博客底部宠物

### 修改方案

 修改方案

**1.** 插入模板

打开 `themes/butterfly/layout/includes/layout.pug`，在 `footer#footer` 所在的页脚样式计算块之前插入下面结构，和 `footer#footer` 保持同级，仍放在非 404 页面分支中。

```
#footer-animal
  .animal-wall
  img.animal(src='https://img.june-pj.cn/img/footer_animal.avif' alt='页脚动物装饰' loading='lazy')
```

原站的图片节点还带了懒加载插件运行后留下的 class 和属性。这版代码去掉这些运行时标记，只保留图片、alt 和浏览器原生懒加载，避免把“已经加载”的状态硬写进模板。

**2.** 添加样式

新建 `source/static/css/footer-animal.css`，添加下面的样式。如果之前改过这一块，记得先合并旧样式。

```css
#footer-animal {
    position: relative;
    width: 100%;
}

#footer-animal img{
    /*pointer-events: none;*/
}

#footer-animal .animal-wall {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 36px;
    max-width: none;
    background: #bcb0a4 url(https://img.june-pj.cn/img/footer_wall.avif) repeat center;
    background-size: auto 100%;
    box-shadow: 0 4px 7px rgba(0,0,0,.15);
}

@media screen and (max-width: 1023px) {
    #footer-animal .animal-wall {
        height:4vw
    }
}

#footer-animal img.animal {
    position: relative;
    max-width: min(974px,100vw);
    margin: 0 auto;
    display: block;
}

#footer-bar {
    margin-top: 0 !important;
}
```

然后在 `_config.butterfly.yml` 的 `inject.head` 里引入：

```yaml
inject:
  head:
    - <link rel="stylesheet" href="/static/css/footer-animal.css">
```

**3.** 素材和尺寸

示例是本站已在用的 `footer_animal.avif` 和 `footer_wall.avif`。自己保存素材时，要保留来源和相应使用许可；本文不对素材另行授予版权。替换成不同大小的动物图片时，墙体高度和动物底边需要一起调。

宽屏限制动物图片最大 974px，手机宽度不超过视口；墙体背景重复平铺。源码保留了 `#footer-bar` 的间距覆盖，原版没有这个节点时不影响其他区域。

## 45. 日历卡片

[🏠 站内链接，放心访问

Butterfly日历卡片

June's Blog](/posts/c8344523/)

## 46. Umami

[🏠 站内链接，放心访问

Butterfly统计Umami及Vercel部署

June's Blog](/posts/a939a54d/)
