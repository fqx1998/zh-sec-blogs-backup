---
title: Butterfly即刻短文
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/73e89de
published_at: '2024-01-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 看到安知鱼大佬的即刻短文，像个朋友圈一样，改来玩玩
license: 版权归原作者所有
content_hash: sha256:b3b94b073c171d91d8f5723ef4b0419789baedf34abf47df534b3b763aaee4e5
---

> **原文标题**：Butterfly即刻短文
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/73e89de>
> **发布日期**：2024-01-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

更新日志

2026

08-05

新增：修复即刻短文相对时间显示异常（兼容 `GLOBAL_CONFIG.dateSuffix` 与 `GLOBAL_CONFIG.date_suffix`）、更新示例代码并添加 timeline 编辑规则文档，已在本地生成并启动预览以便验证。

2024

09-10

引入JS时未需加`Pjax`属性

08-29

教程缺失新增页面操作，已修正

06-23

修复图片加载时瀑布流加载重叠问题，将展示数量改为50条

06-21

调整图片样式，一张图时占满显示

04-24

新增插入B站视频功能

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

[🏠 站内链接，放心访问

即刻短文

June's Blog](/essay)

![](./images/01.webp)

## 参考链接

[🔗 站外链接，请注意甄别

即刻短文（瀑布流）部署方案

安知鱼](/go.html?u=aHR0cHM6Ly9ibG9nLmFuaGV5dS5jb20vcG9zdHMvYzI0OC5odG1s)

## 修改方案

### 1. 新增`essay`页面

在博客根目录`[blogRoot]`运行`hexo n page 'essay'`即可

### 2. 添加数据 `essay.yml`

添加`source/_data/essay.yml`

多了以下功能

- `content`下添加`<br>`，实现换行
- `bilibili`字段，插入BVid即可

![](./images/02.webp)

```yml
- class_name: 即刻短文
  essay_list:
    - content: 半夜刷到这个视频，给我绷不住了，连夜改了代码，适配了视频，发出来给大伙乐一乐
      bilibili: BV1RD421n7qo
      date: 2024/04/24
    - content:
        GitHub push开启代理： <br>
        git config --global http.proxy http://127.0.0.1:7890 <br>
        git config --global https.proxy http://127.0.0.1:7890 <br>
        关闭代理： <br>
        git config --global --unset http.proxy <br>
        git config --global --unset https.proxy <br>
      date: 2024/01/24 13:00:00
      from: June
    - content: 即刻短文搭起来啦🎉🎉🎉
      date: 2024/01/23 20:00:00
      from: June
    - content:
        IDM激活：<br>
        管理员身份打开PowerShell，<br>
        输入命令：irm https://massgrave.dev/ias | iex
      date: 2024/01/15
      link: https://massgrave.dev/idm-activation-script.html
    - content: 📮²⁰²⁴/₀₁.₀₁ 冬事未眠，祝我们都好在来年
      date: 2024/01/01
      image:
        - https://img.june-pj.cn/img/2024/01/23/6ac9ce1a846dbffe405ff18747fb07c.jpg
        - https://img.june-pj.cn/img/2024/01/23/1d54afeb4ba537ec21d96b8e76f99cb.jpg
        - https://img.june-pj.cn/img/cover.webp
        - https://img.june-pj.cn/img/2024/01/23/09846c94dc67c9455d0364046a71d37.jpg
      location: 深圳
    - content: 太棒啦，找到工作力😋
      image:
        - https://img.june-pj.cn/img/2024/01/23/20240123205614.png
      date: 2023/11/02
      from: June
      location: 长沙
    - content: 最近网易云音乐的会员忘记续费了，但充值活动还没到时间，就想着将就着听会，没想到歌单里蛮多想听的歌听不了，只能试听。这不能忍，直接在网上找到了Spotify，不过稍微有点麻烦。
      date: 2023/05/14
      link: https://blog.june-pj.cn/posts/a39a199/
```

### 3. 添加`essay.pug`

添加`[blogRoot]\themes\Butterfly\layout\includes\page\essay.pug`。如果需要修改图标，可以转到[Font Awesome](/go.html?u=aHR0cHM6Ly9mb250YXdlc29tZS5jb20v)

```
#essay_page
    #bber
        section.timeline.page-1
            ul#waterfall.list
                each i in site.data.essay
                    each item, index in i.essay_list
                        if index < 50
                            li.bber-item
                                .bber-content
                                    p.datacont!= item.content
                                        if item.image
                                            .bber-container-img
                                                if item.image.length === 1
                                                    a.bber-content-img-one(href=item.image[0], target="_blank", data-fancybox="gallery", data-caption="")
                                                        img(src=item.image[0])
                                                else
                                                    each iten, indey in item.image
                                                        a.bber-content-img(href=item.image[indey], target="_blank", data-fancybox="gallery", data-caption="")
                                                            img(src=item.image[indey])
                                                .bber-content-noimg
                                                .bber-content-noimg
                                                .bber-content-noimg
                                        if item.aplayer
                                            .bber-music
                                                .aplayer.no-destroy(data-id=item.aplayer.id data-server=item.aplayer.server data-type="song"  data-order="list" data-preload="none" data-autoplay="false" data-mutex="true" data-theme='var(--june-main)')
                                        if item.bilibili
                                            div.aspect-ratio
                                                iframe(src="https://player.bilibili.com/player.html?bvid="+ item.bilibili +"&&page=1&as_wide=1&high_quality=1&danmaku=0&autoplay=false", scrolling="no", border="0", frameborder="no", framespacing="0", high_quality="1", danmaku="1", allowfullscreen="true", sandbox="allow-same-origin allow-scripts allow-presentation allow-popups allow-modals allow-orientation-lock", referrerpolicy="no-referrer", loading="lazy")
                                hr
                                .bber-bottom
                                    .bber-info
                                        .bber-info-time
                                            - var datedata = new Date(item.date).toISOString()
                                            i.far.fa-clock
                                            time.datatime(datetime= item.date)= datedata
                                        if item.link
                                            a.bber-content-link(target="_blank", title="跳转到短文指引的链接", href=item.link, rel="external nofollow")
                                                i.fas.fa-link
                                                | 链接
                                        if item.from
                                            .bber-info-from
                                                i.fas.fa-fire
                                                span=item.from
                                        if item.location
                                            .bber-info-from
                                                i.fas.fa-location-dot
                                                span=item.location
                                    -
                                        var regexBr = /<br\s*\/?>/gi;
                                        var contentText = item.content.replace(regexBr, '');
                                    .bber-reply(onclick="june.commentText(" + `'${contentText}'` + ")", title="评论一下吧")
                                        i.fa-solid.fa-comment
    #bber-tips(style='color: var(--june-secondtext);')
        | - 只展示最近50条短文 -
```

### 4. 修改 `layout.pug`

修改 `[blogRoot]\themes\butterfly\layout\page.pug`

```
    case page.type
+      when 'essay'
+        include includes/page/essay.pug
      when 'tags'
        include includes/page/tags.pug
      when 'link'
        include includes/page/flink.pug
      when 'categories'
        include includes/page/categories.pug
```

### 5. 添加`essay_page.css`

```css
#page:has(#essay_page) {
    border: 0;
    box-shadow: none !important;
    padding: 0 !important;
    background: transparent !important;
}
#page:has(#essay_page) .page-title {
    display: none;
}
#web_bg ~ .page:has(#essay_page) {
    background: var(--june-background);
}
#bber .bber-container-img {
    display: flex;
    align-items: center;
    justify-content: space-around;
    width: 100%;
    flex-wrap: wrap;
    margin-bottom: 0.3rem;
}
#bber .bber-container-img .bber-content-noimg {
    width: calc(100% / 4 - 5px);
}

#bber .bber-content-img img,
#bber .bber-content-img-one img {
    object-fit: cover;
    max-height: 100%;
    border-radius: 12px;
    width: 100%;
}

#bber .bber-content-img {
    height: 100px;
    border-radius: 12px;
    overflow: hidden;
    display: flex;
    position: relative;
    width: calc(100% / 4 - 5px);
    margin-bottom: 10px;
}

#bber .bber-content-img-one {
    height: auto;
    border-radius: 12px;
    overflow: hidden;
    display: flex;
    position: relative;
    width: 100%;
    margin-bottom: 10px;
}

#bber .bber-content .datacont {
    order: 0;
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--font-color);
    width: 100%;
    line-height: 1.38;
    border-radius: 12px;
    margin-bottom: 0.5rem;
    display: flex;
    flex-direction: column;
    text-align: justify;
}
#bber p {
    margin: 0px;
}
#bber div.bber-content {
    display: flex;
    flex-flow: wrap;
    border-radius: 12px;
    width: 100%;
    height: 100%;
}
#bber .timeline ul li.bber-item {
    position: relative;
    width: 32%;
    border: var(--style-border-always);
    border-radius: 12px;
    padding: 1rem 1rem 0.5rem;
    transition: all 0.3s ease 0s;
    display: flex;
    flex-flow: column nowrap;
    justify-content: space-between;
    align-items: flex-start;
    background: var(--june-card-bg);
    box-shadow: var(--june-shadow-border);
    margin-right: 2%;
}
#bber .timeline #waterfall.show {
    opacity: 1;
}
#bber .timeline #waterfall {
    opacity: 0;
    transition: all 0.3s ease 0s;
}
#bber ul.list {
    display: flex;
    flex-flow: row wrap;
    justify-content: space-between;
}
#bber {
    margin-top: 1rem;
    width: 100%;
}
#bber > section > ul > li.bber-item {
    margin-bottom: 1rem;
}

#bber-tips {
    font-size: 14px;
    display: flex;
    justify-content: center;
    margin-top: 1rem;
}

#bber .timeline ul li.bber-item hr {
    display: flex;
    position: relative;
    margin: 8px 0px;
    border: 1px dashed var(--june-theme-op);
    width: 100%;
    content: linear-gradient(to right, var(--june-theme), var(--june-theme));
}

#bber .bber-info {
    display: flex;
    align-items: center;
}

#bber > section > ul > li > div .bber-info-time,
#bber > section > ul > li > div .bber-info-from {
    color: var(--june-fontcolor);
    font-size: 0.7rem;
    background-color: var(--june-gray-op);
    padding: 0px 8px;
    border-radius: 20px;
    cursor: default;
    display: flex;
    align-items: center;
}

#bber .bber-info .far.fa-clock {
    margin-right: 4px;
}
#bber > section > ul > li > div .bber-info-from span,
#bber > section > ul > li > div .bber-info-from {
    margin-left: 4px;
}

#bber .bber-bottom {
    display: flex;
    justify-content: space-between;
    width: 100%;
    margin-top: 10px;
}

#bber .bber-bottom .bber-reply {
    cursor: pointer;
}

#bber .bber-bottom .bber-reply :hover{
    color: var(--june);
}

#bber .timeline ul li.bber-item:hover {
    border: var(--style-border-hover);
}

#bber .bber-content-link {
    display: flex;
    margin-left: 0.5rem;
    font-size: 0.7rem;
    align-items: center;
    background-color: rgba(245, 108, 108, 0.13);
    color: rgb(245, 108, 108);
    padding: 0px 8px;
    border-radius: 20px;
}
#bber .bber-content-link i {
    margin-right: 3px;
}
#bber .bber-content-link:hover {
    background-color: var(--june-main);
    color: var(--june-white);
}
#bber .bber-music {
    width: 100%;
    height: 90px;
    margin: 0.5rem 0;
    border-radius: 8px;
    overflow: hidden;
    border: var(--style-border-always);
    background: var(--june-secondbg);
}
#bber .aplayer {
    margin: 0;
}

#bber .aplayer.aplayer-withlrc .aplayer-pic {
    height: 82px;
    width: 82px;
    margin: 4px;
    border-radius: 4px;
}
.bber-music .aplayer.aplayer-withlrc .aplayer-info {
    padding: 5px 7px 0;
}
#bber .aplayer .aplayer-info .aplayer-music {
    height: 23px;
}
#bber .aplayer .aplayer-info .aplayer-music .aplayer-title {
    font-size: 0.8rem;
    font-weight: 700;
    margin: 0;
    color: var(--june-fontcolor);
}

#bber .aplayer .aplayer-info .aplayer-controller {
    align-items: center;
}
#bber .aplayer .aplayer-info .aplayer-controller .aplayer-bar-wrap {
    padding: 0;
}
#bber .aplayer .aplayer-info .aplayer-controller .aplayer-time {
    position: initial;
}
#bber .aplayer .aplayer-info .aplayer-controller .aplayer-bar-wrap .aplayer-bar {
    background: var(--june-gray);
    height: 8px;
    border-radius: 12px;
    transition: 0.3s;
    overflow: hidden;
}
#bber .aplayer .aplayer-info .aplayer-controller .aplayer-bar-wrap .aplayer-bar .aplayer-loaded {
    height: 100%;
    border-radius: 12px;
}
#bber .aplayer .aplayer-info .aplayer-controller .aplayer-bar-wrap .aplayer-bar .aplayer-played {
    height: 100%;
    border-radius: 12px;
}
#bber .aplayer .aplayer-info .aplayer-controller .aplayer-bar-wrap .aplayer-bar .aplayer-played .aplayer-thumb {
    display: none;
}
#bber .aplayer .aplayer-info .aplayer-controller .aplayer-time {
    position: initial;
}

/* 顶部样式 */
.author-content.author-content-item.essayPage {
    height: 19rem;
    background: url(https://img.june-pj.cn/img/cover.webp) left 28% / cover no-repeat;
    color: var(--june-white);
    overflow: hidden;
    margin-top: 0px;
}
#page:has(#essay_page) .author-content-item .card-content .banner-button-group .banner-button:hover {
    color: var(--june-white);
    border-radius: 20px !important;
}

/* 响应式 */
@media screen and (max-width: 1300px) {
    #bber .timeline ul li.bber-item {
        width: 49%;
        margin-right: 1%;
    }
}
@media screen and (max-width: 768px) {
    #bber .timeline ul li.bber-item {
        width: 100%;
        margin-right: 0px;
    }
}
[data-theme="dark"] #bber .bber-music .aplayer,
[data-theme="dark"] #bber .aplayer .aplayer-lrc:before,
[data-theme="dark"] #bber .aplayer .aplayer-lrc:after {
    background: var(--june-card-bg);
    color: var(--june-fontcolor);
}
#bber .aplayer .aplayer-lrc p {
    color: var(--june-fontcolor);
}
```

### 6. 添加`essay.js`和`waterfall.js`

先修改`_config.butterfly.yml`，开启`Pjax`

```yml
# Pjax
# It may contain bugs and unstable, give feedback when you find the bugs.
# https://github.com/MoOx/pjax
pjax:
  enable: true
  exclude:
```

引入JS的时候需要`Pjax`属性

```yml
inject:
  head:
  	...

  bottom:
    - <script data-pjax type="text/javascript" src="/static/js/waterfall.js"></script>
    - <script data-pjax type="text/javascript" src="/static/js/essay.js"></script>
```

essay.js

```js
var percentFlag = false; // 节流阀
function essayScroll() {
    let a = document.documentElement.scrollTop || window.pageYOffset; // 当前滚动位置
    const waterfallResult = a % document.documentElement.clientHeight; // 滚动的视口高度余数

    if (
        !percentFlag &&
        waterfallResult + 100 >= document.documentElement.clientHeight &&
        document.querySelector("#waterfall")
    ) {
        setTimeout(() => {
            waterfall("#waterfall");
        }, 500);
    } else {
        setTimeout(() => {
            document.querySelector("#waterfall") && waterfall("#waterfall");
        }, 500);
    }

    const r = window.scrollY + document.documentElement.clientHeight;
    let p = document.getElementById("post-comment") || document.getElementById("footer");

    (p.offsetTop + p.offsetHeight / 2 < r || 90 < result) && (percentFlag = true);
}
function replaceAll(e, n, t) {
    return e.split(n).join(t);
}
var june = {
    diffDate: function (d, more = false) {
        const dateNow = new Date();
        const datePost = new Date(d);
        const dateDiff = dateNow.getTime() - datePost.getTime();
        const minute = 1000 * 60;
        const hour = minute * 60;
        const day = hour * 24;
        const month = day * 30;

        let result;
            if (more) {
            const monthCount = dateDiff / month;
            const dayCount = dateDiff / day;
            const hourCount = dateDiff / hour;
            const minuteCount = dateDiff / minute;

            // 兼容 Butterfly 配置命名：优先使用驼峰 `dateSuffix`，回退到下划线 `date_suffix`
            const ds = GLOBAL_CONFIG.dateSuffix || GLOBAL_CONFIG.date_suffix || {};

            if (monthCount >= 1) {
                result = datePost.toLocaleDateString().replace(/\//g, "-");
            } else if (dayCount >= 1) {
                result = parseInt(dayCount) + " " + ds.day;
            } else if (hourCount >= 1) {
                result = parseInt(hourCount) + " " + ds.hour;
            } else if (minuteCount >= 1) {
                result = parseInt(minuteCount) + " " + ds.min;
            } else {
                result = ds.just;
            }
        } else {
            result = parseInt(dateDiff / day);
        }
        return result;
    },
    changeTimeInEssay: function () {
        document.querySelector("#bber") &&
        document.querySelectorAll("#bber time").forEach(function (e) {
            var t = e,
                datetime = t.getAttribute("datetime");
            (t.innerText = june.diffDate(datetime, true)), (t.style.display = "inline");
        });
    },
    reflashEssayWaterFall: function () {
        document.querySelector("#waterfall") &&
        setTimeout(function () {
            waterfall("#waterfall");
            document.getElementById("waterfall").classList.add("show");
        }, 500);
    },
    commentText: function (txt) {
        const postCommentDom = document.querySelector("#post-comment");
        var domTop = postCommentDom.offsetTop;
        window.scrollTo(0, domTop - 80);
        if (txt == "undefined" || txt == "null") txt = "好棒！";
        function setText() {
            setTimeout(() => {
                var input = document.getElementsByClassName("el-textarea__inner")[0];
                if (!input) setText();
                let evt = document.createEvent("HTMLEvents");
                evt.initEvent("input", true, true);
                let inputValue = replaceAll(txt, "\n", "\n> ");
                input.value = "> " + inputValue + "\n\n";
                input.dispatchEvent(evt);
                input.focus();
                input.setSelectionRange(-1, -1);
                if (document.getElementById("comment-tips")) {
                    document.getElementById("comment-tips").classList.add("show");
                }
            }, 100);
        }
        setText();
    },
    initIndexEssay: function () {
        setTimeout(() => {
            let essay_bar_swiper = new Swiper(".essay_bar_swiper_container", {
                passiveListeners: true,
                direction: "vertical",
                loop: true,
                autoplay: {
                    disableOnInteraction: true,
                    delay: 3000,
                },
                mousewheel: true,
            });

            let essay_bar_comtainer = document.getElementById("bbtalk");
            if (essay_bar_comtainer !== null) {
                essay_bar_comtainer.onmouseenter = function () {
                    essay_bar_swiper.autoplay.stop();
                };
                essay_bar_comtainer.onmouseleave = function () {
                    essay_bar_swiper.autoplay.start();
                };
            }
        }, 100);
    },
};

june.initIndexEssay();
june.changeTimeInEssay();
june.reflashEssayWaterFall();

window.addEventListener("scroll", essayScroll);
```

waterfall.js

```js
function waterfall(a) {
    function b(a, b) {
        var c = window.getComputedStyle(b);
        return parseFloat(c["margin" + a]) || 0;
    }
    function c(a) {
        return a + "px";
    }
    function d(a) {
        return parseFloat(a.style.top);
    }
    function e(a) {
        return parseFloat(a.style.left);
    }
    function f(a) {
        return a.clientWidth;
    }
    function g(a) {
        return a.clientHeight;
    }
    function h(a) {
        return d(a) + g(a) + b("Bottom", a);
    }
    function i(a) {
        return e(a) + f(a) + b("Right", a);
    }
    function j(a) {
        a = a.sort(function (a, b) {
            return h(a) === h(b) ? e(b) - e(a) : h(b) - h(a);
        });
    }
    function k(b) {
        f(a) != t && (b.target.removeEventListener(b.type, arguments.callee), waterfall(a));
    }
    "string" == typeof a && (a = document.querySelector(a));
    var l = [].map.call(a.children, function (a) {
        return (a.style.position = "absolute"), a;
    });
    a.style.position = "relative";
    var m = [];
    l.length && ((l[0].style.top = "0px"), (l[0].style.left = c(b("Left", l[0]))), m.push(l[0]));
    for (var n = 1; n < l.length; n++) {
        var o = l[n - 1],
            p = l[n],
            q = i(o) + f(p) <= f(a);
        if (!q) break;
        (p.style.top = o.style.top), (p.style.left = c(i(o) + b("Left", p))), m.push(p);
    }
    for (; n < l.length; n++) {
        j(m);
        var p = l[n],
            r = m.pop();
        (p.style.top = c(h(r) + b("Top", p))), (p.style.left = c(e(r))), m.push(p);
    }
    j(m);
    var s = m[0];
    a.style.height = c(h(s) + b("Bottom", s));
    var t = f(a);
    window.addEventListener ? window.addEventListener("resize", k) : (document.body.onresize = k);
}
```

## 首页显示

### 效果

![](./images/03.webp)

### 参考链接

也是按照鱼佬的教程，但是调整了一下样式，另外还参考了[Leonus](/go.html?u=aHR0cHM6Ly9ibG9nLmxlb251cy5jbi8%3D)佬的样式

### 1. 添加`bbTimeList.pug`

添加`[blogRoot]\butterfly\layout\includes\bbTimeList.pug`，需要自行更换图标`icon`

```
#main_top.main_top
    #bbTimeList.bbTimeList.container
        i.iconfont.icon-laba.bber-logo
        #bbtalk.swiper-container.swiper-no-swiping.essay_bar_swiper_container(tabindex="-1")
            #bber-talk.swiper-wrapper(onclick=`pjax.loadUrl("/essay/")`)
                each i in site.data.essay
                    each item, index in i.essay_list
                        if index < 20
                            -
                                var regexBr = /<br\s*\/?>/gi;
                                var contentText = item.content.replace(regexBr, '');
                                contentText += item.image ? ' [图片]' : '';
                                contentText += item.bilibili ? ' [视频]' : '';
                            .li-style.swiper-slide= contentText
```

### 2. 修改`index.pug`

修改`[blogRoot]\butterfly\layout\includes\layout.pug`

```
	...

    if page.type !== '404'
      #body-wrap(class=pageType)
        include ./header/index.pug
+        if (is_home())
+          include ./bbTimeList.pug

	...
```

### 3. 添加`home_essay_bar.css`

我自用的样式，多了个`main_top`（参考Leonus的），自适应宽度

```css
#main_top {
    z-index: 1;
    max-width: 1400px;
    margin: 20px auto -20px;
    width: 100%;
    padding: 0 15px
}

@media screen and (max-width: 768px) {
    div#main_top {
        padding: 10px 6px 0;
        margin: 0 0 -10px
    }
}

#bbTimeList {
    width: 100%;
    min-height: 50px;
    background: var(--card-bg);
    color: var(--june-fontcolor);
    padding: .5rem 1rem;
    display: flex;
    align-items: center;
    overflow: hidden;
    font-weight: 700;
    border: var(--style-border);
    border-radius: 10px;
    box-shadow: var(--june-shadow-lightblack);
}

#bbtalk {
    width: 90%;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

#bber-talk {
    width: 100%;
    height: 25px;
    line-height: 25px;
    display: flex;
    flex-direction: column;
}

.bber-logo {
    font-size: 1.5rem !important;
    line-height: 22px;
    transition: all 0.3s ease 0s;
}

#bber-talk .li-style {
    width: 100%;
    max-width: 100%;
    height: 25px;
    text-align: center;
    overflow: hidden;
    text-overflow: ellipsis;
    transition: 0.3s;
    font-weight: 700;
    margin: auto;
    cursor: pointer;
    white-space: nowrap;
}

#bbTimeList:hover {
    border: var(--style-border-hover);
    box-shadow: var(--june-shadow-main);
}
```

### 4. 引入 swiper 依赖

在`_config.butterfly.yml`引入依赖, 如果有使用轮播图插件的话此处无需引入

```yml
inject:
  head:
    - <link rel="stylesheet" href="https://npm.elemecdn.com/hexo-butterfly-swiper-anzhiyu@1.0.4/lib/swiper.min.css">
  bottom:
    - <script data-pjax src="https://npm.elemecdn.com/anzhiyu-blog@1.1.6/js/swiper.min.js"></script>
```
