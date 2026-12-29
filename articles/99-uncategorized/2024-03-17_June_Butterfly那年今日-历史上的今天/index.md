---
title: Butterfly那年今日（历史上的今天）
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/a3b1623a
published_at: '2024-03-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 按冰老师教程来的，但里面的cdn访问不了了，自己折腾了下，顺带小改了一点
license: 版权归原作者所有
content_hash: sha256:0d3462d27c60bf3b239780608930fbb580f27c0386340e193e17f6c6cdf80869
---

> **原文标题**：Butterfly那年今日（历史上的今天）
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/a3b1623a>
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

![那年今日侧栏](./images/01.webp)

## 参考链接

[🔗 站外链接，请注意甄别

基于butterfly主题的历史上的今天 2.0重置版

小冰博客](/go.html?u=aHR0cHM6Ly96ZmUuc3BhY2UvcG9zdC9oaXN0b3J5LWNhcmQuaHRtbA%3D%3D)

 小小折腾了一下

一开始就对冰老师的`历史上的今天`蛮感兴趣的，但是按照两个教程（插件版、源码版）来都不行，我还只是个小趴菜

![cdn访问不了](./images/02.webp)

无奈找到了店长的售后群，在群里咨询了大佬

![甜梨酱，嘿嘿嘿，我的甜梨酱🤤🤤🤤](./images/03.webp)

了解到要换反代后，就去找了下，于是将源码版教程里的`cdn.jsdelivr.net`换成了`gcore.jsdelivr.net`

感谢大佬：[记录一些优质的反向代理：反代Jsdelivr、反代Github Raw - 勿埋我心 (skyqian.com)](/go.html?u=aHR0cHM6Ly93d3cuc2t5cWlhbi5jb20vYXJjaGl2ZXMvcmV2ZXJzZV9wcm94eS1Kc2RlbGl2cl9HaXRodWJSYXcuaHRtbA%3D%3D)

换完教程里的链接后，结果又报错

![js里面的cdn也要换](./images/04.webp)

这里面的访问不了，那我就只能把源码拿下来改改了😓

## 修改方案

只有小差异

前三段和冰老师的一样，只是后面稍微改了一下

### 1. 添加`card_history.pug`

添加`[blogRoot]\themes\butterfly\layout\includes\widget\card_history.pug`

```
.card-widget.card-history
  .card-content
    .item-headline
       i.fas.fa-clock.fa-spin
       span= _p('那年今日')
    #history-baidu(style='height: 100px;overflow: hidden;')
      #history-container.history_swiper-container(style="width: 100%;height: 100%;")
          #history_container_wrapper.swiper-wrapper(style="height:20px" )
```

### 2. 修改`index.pug`

修改`[blogRoot]\themes\butterfly\layout\includes\widget\index.pug`

```
#aside-content.aside-content
  //- post
  if is_post()
    - const tocStyle = page.toc_style_simple
    - const tocStyleVal = tocStyle === true || tocStyle === false ? tocStyle : theme.toc.style_simple
    if showToc && tocStyleVal
      .sticky_layout
        include ./card_post_toc.pug
    else
      !=partial('includes/widget/card_author', {}, {cache: true})
      !=partial('includes/widget/card_announcement', {}, {cache: true})
      !=partial('includes/widget/card_top_self', {}, {cache: true})
      .sticky_layout
        if showToc
          include ./card_post_toc.pug
+        !=partial('includes/widget/card_history', {}, {cache: true})
        !=partial('includes/widget/card_recent_post', {}, {cache: true})
        !=partial('includes/widget/card_ad', {}, {cache: true})
  else
    //- page
    !=partial('includes/widget/card_author', {}, {cache: true})
    !=partial('includes/widget/card_announcement', {}, {cache: true})
    !=partial('includes/widget/card_top_self', {}, {cache: true})

    .sticky_layout
      if showToc
        include ./card_post_toc.pug
+      !=partial('includes/widget/card_history', {}, {cache: true})
      !=partial('includes/widget/card_recent_post', {}, {cache: true})
      !=partial('includes/widget/card_ad', {}, {cache: true})
      !=partial('includes/widget/card_newest_comment', {}, {cache: true})
      !=partial('includes/widget/card_categories', {}, {cache: true})
      !=partial('includes/widget/card_tags', {}, {cache: true})
      !=partial('includes/widget/card_archives', {}, {cache: true})
      !=partial('includes/widget/card_webinfo', {}, {cache: true})
      !=partial('includes/widget/card_bottom_self', {}, {cache: true})
```

### 3. 修改`_config.butterfly.yml`

修改`_config.butterfly.yml`的`aside`

```diff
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
+  card_history: # 添加开关名称
+    enable: true # 打开card_history开关
  card_author:
    enable: true
```

### 4. 引入`inject`

这里因为`cdn.jsdelivr.net`访问不了了，所以只需要引入下面的

```yml
inject:
  head:
    - <link rel="stylesheet" href="https://gcore.jsdelivr.net/gh/Zfour/Butterfly-card-history/baiduhistory/css/main.css">

  bottom:
    - <script data-pjax type="text/javascript" src="https://gcore.jsdelivr.net/npm/swiper/swiper-bundle.min.js"></script>
```

### 5. 添加`baiduhistory.js`

```js
if(document.getElementById('history-container')){
    function append(parent, text) {
        if (typeof text === 'string') {
            var temp = document.createElement('div');
            temp.innerHTML = text;
            // 防止元素太多 进行提速
            var frag = document.createDocumentFragment();
            while (temp.firstChild) {
                frag.appendChild(temp.firstChild);
            }
            parent.appendChild(frag);
        }
        else {
            parent.appendChild(text);
        }
    }

    function history_get_data(){
        var myDate = new Date();
        var myMonth = myDate.getMonth() + 1;
        if (myMonth < 10) {
            getMonth = "0" + String(myMonth);
        } else {
            getMonth = String(myMonth);
        }
        var getDate = String(myDate.getDate());
        if (getDate < 10) {
            getDate = "0" + String(getDate);
        } else {
            getDate = String(getDate);
        }
        var getMonthDate = "S" + getMonth + getDate;
        return ["https://gcore.jsdelivr.net/gh/Zfour/Butterfly-card-history@latest/baiduhistory/json/" + getMonth + ".json",getMonthDate]
    }
    var history_data = history_get_data()
    fetch(history_data[0]).then(data=>data.json()).then(data=>{
        console.log(data[history_data[1]])
        html_item =''
        for (var item of data[history_data[1]]){
            html_item += '<div class="swiper-slide history_slide"><span class="history_slide_time">A.D.' +
                item.year +'</span>' + '<span class="history_slide_link">'+ item.title +'</span></div>'

        }
        var history_container_wrapper = document.getElementById('history_container_wrapper')
        append(history_container_wrapper, html_item);
        var swiper_history = new Swiper('.history_swiper-container', {
            passiveListeners:true,
            spaceBetween: 30,
            effect: 'coverflow',
            coverflowEffect: {
                rotate: 30,
                slideShadows: false,
            },
            loop: true,
            direction: 'vertical',
            autoplay: {
                disableOnInteraction: true,
                delay:5000
            },

            mousewheel:false,
            // autoHeight: true,

        });

        var history_comtainer = document.getElementById('history-container');
        history_comtainer.onmouseenter = function () {
            swiper_history.autoplay.stop();
        };
        history_comtainer.onmouseleave = function () {
            swiper_history.autoplay.start();
        }
    })}
```

### 6. 添加`baiduhistory.css`

```css
.swiper-slide.history_slide {
    display: flex;
    flex-direction:column !important;
}
.history_slide {
    text-align:left;
    font-size: 16px;
    background: var(--card-bg);
    display: flex;
    flex-direction:column !important;
    align-items: flex-start;
}
#history-baidu > .blog-slider__pagination{
    display:none
}
.history_slide_time{
    color: #858585;
    Font-style: italic;
    font-weight: lighter;
}
```
