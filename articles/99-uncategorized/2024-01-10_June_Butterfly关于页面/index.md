---
title: Butterfly关于页面
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/852ff07b
published_at: '2024-01-10'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 最开始逛大佬们的网站时，就被关于界面狠狠地吸引住了，动手改来看看
license: 版权归原作者所有
content_hash: sha256:ee2f9bd32c15a4f8ca0268295543176f8e2eba5aede6d7788e5308eebc67424a
---

> **原文标题**：Butterfly关于页面
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/852ff07b>
> **发布日期**：2024-01-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

更新日志

2026

05-07

添加打字机循环动画效果；性格板块上移至第一行；删除轮播、GSAP动画、追番、偏好等旧板块；统计数据源迁移到 Umami；清理无用样式文件（hello-about.css、genshinimpact.css、site.css）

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

关于

June's Blog](/about)

## 参考链接

[🔗 站外链接，请注意甄别

butterfly魔改关于页面

安知鱼](/go.html?u=aHR0cHM6Ly9ibG9nLmFuaGV5dS5jb20vcG9zdHMvZTYyYi5odG1s)

## 修改方案

### 1. 添加about页面

新建`[blogRoot]\source\about\index.md`

```markdown
---
title: 关于
date: 2024-01-08 22:14:37
aside: false
top_img: false
background: "#f8f9fe"
comments: false
type: "about"
---
```

### 2. 添加about.pug

新建 `[blogRoot]\themes\butterfly\layout\includes\page\about.pug`

```
#about-page
    .author-box
        .author-img
            img.no-lightbox(src='https://img.june-pj.cn/img/avatar.webp')
        .image-dot
    p.p.center.logo.large#about-typewriter
    .author-content
        .author-content-item.myInfoAndSayHello
            .title1 你好，很高兴认识你👋
            .title2
                | 我叫
                span.inline-word  June
            .title1
                | 是一名 后端工程师、
                span.inline-word 博主
        .author-content-item.personalities
            .author-content-item-tips 性格
            span.author-content-item-title 执政官
            .title2(style='color:#ac899c') ESFJ-A
            .post-tips
                | 在
                a(href='https://www.16personalities.com/', target='_blank', rel='noopener nofollow') 16personalities
                |  了解更多关于
                a(target='_blank', rel='noopener external nofollow', href='https://www.16personalities.com/ch/esfj-%E4%BA%BA%E6%A0%BC') 执政官
            .image
                img.no-lightbox(src='https://img.june-pj.cn/img/2025/06/ESFJ-A.svg')

    .author-content
        .author-content-item.skills
            .card-content
                .author-content-item-tips 技能
                span.author-content-item-title 开启创造力
                .skills-style-group
                    .tags-group-all
                        .tags-group-wrapper
                            each i in site.data.creativity
                                - const evenNum = i.creativity_list.filter((x, index) => index % 2 === 0);
                                - const oddNum = i.creativity_list.filter((x, index) => index % 2 === 1);
                                each item, index in i.creativity_list
                                    if ((index+1 <= evenNum.length) && (index+1 <= oddNum.length))
                                        .tags-group-icon-pair
                                            .tags-group-icon(style=`background: ${evenNum[index].color}`)
                                                img.no-lightbox(title=evenNum[index].name, src=evenNum[index].icon)
                                            .tags-group-icon(style=`background: ${oddNum[index].color}`)
                                                img.no-lightbox(title=oddNum[index].name, src=oddNum[index].icon)
                    .skills-list
                        each i in site.data.creativity
                            each item, index in i.creativity_list
                                .skill-info
                                    .skill-icon(style=`background: ${item.color}`)
                                        img.no-lightbox(title=item.name, src=item.icon)
                                    .skill-name
                                        span=item.name
                        .etc ...
        .author-content-item.careers
            .card-content
                .author-content-item-tips 生涯
                span.author-content-item-title 无限进步
                .careers-group
                    .careers-item
                        .circle(style='background:#357ef5')
                        .name EDU，电子信息工程
                    .careers-item
                        .circle(style='background:#ff1111')
                        .name SE，软件开发
                img.author-content-img.no-lightbox(alt='生涯', src='https://img.june-pj.cn/img/2024/07/life.webp')

    .author-content
        .about-statistic.author-content-item
            .card-content
                .author-content-item-tips 数据
                span.author-content-item-title 访问统计
                #statistic
                .post-tips
                    | 统计信息来自
                    a(href='https://github.com/umami-software/umami', target='_blank', rel='noopener nofollow') Umami
                .banner-button-group
                    a.banner-button(onclick='pjax.loadUrl("/archives/")', data-pjax-state)
                        i.fas.fa-circle-right
                        |
                        span.banner-button-text 文章隧道
        .author-content-item-group.column.mapAndInfo
            .author-content-item.map.single
                span.map-title
                    | 我现在住在
                    b 深圳，南山
            .author-content-item.selfInfo.single
                div
                    span.selfInfo-title 生于
                    |
                    span.selfInfo-content#selfInfo-content-year(style='color:#43a6c6') 2002
                div
                    span.selfInfo-title 湖南师范大学
                    |
                    span.selfInfo-content(style='color:#c69043') 电子信息工程
                div
                    span.selfInfo-title 现在职业
                    |
                    span.selfInfo-content(style='color:#b04fe6') 软件开发

    .author-content
        .create-site-post.author-content-item.single
            .author-content-item-tips 心路历程
            | Hi~欢迎来到我的博客。目前已成为一枚
            strong 社畜牛马
            | ，这里是我记笔记的地方，记录着编程学习时遇到的问题和一些奇奇怪怪的日常。
            .p 我是搞后端的，前端这些东西我就会JavaWeb里的前端三剑客，博客搭建是我一点点搬运过来的。
            | 致力于摆脱
            del CV工程师
            |  的称号。

    .author-content
        .author-content-item.single.reward
            .author-content-item-tips 赞赏名单
            .reward-header
                span.author-content-item-title 打赏名单
                if theme.reward.enable && theme.reward.QR_code
                    .post-reward
                        .reward-button
                            i.fas.fa-qrcode
                        .reward-main
                            ul.reward-all
                                each item in theme.reward.QR_code
                                    li.reward-item
                                        if item.link
                                            a(href=url_for(item.link) target='_blank')
                                                img.post-qr-code-img(src=url_for(item.img) alt=item.text)
                                        else
                                            a(href=url_for(item.img) data-fancybox='reward' data-caption=item.text)
                                                img.post-qr-code-img.no-lightbox(src=url_for(item.img) alt=item.text)
            span.reward-list-updateDate 感谢以下小伙伴的赞赏支持~
            .reward-list-all
                each i in site.data.reward
                    each item in i.reward_list
                        - var d = new Date(item.datatime)
                        - var dateStr = d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0')
                        - var moneyNum = item.amount
                        - var hasLink = !!item.link
                        if hasLink
                            a.reward-list-item(href=item.link target='_blank' rel='noopener')
                                if item.isFriend
                                    span.reward-friend-tag 友链
                                .reward-list-item-row
                                    .reward-list-item-left
                                        img.reward-list-avatar.no-lightbox(src=item.avatar alt=item.name)
                                        span.reward-list-item-name= item.name
                                    .reward-list-item-pay
                                        if item.method === 'wechat'
                                            i.fab.fa-weixin.reward-icon-wechat
                                        else
                                            i.fab.fa-alipay.reward-icon-alipay
                                        span.reward-list-item-money
                                            span.reward-money-num= moneyNum
                                            span.reward-money-unit ¥
                                span.reward-list-item-time= dateStr
                        else
                            .reward-list-item
                                if item.isFriend
                                    span.reward-friend-tag 友链
                                .reward-list-item-row
                                    .reward-list-item-left
                                        img.reward-list-avatar.no-lightbox(src=item.avatar alt=item.name)
                                        span.reward-list-item-name= item.name
                                    .reward-list-item-pay
                                        if item.method === 'wechat'
                                            i.fab.fa-weixin.reward-icon-wechat
                                        else
                                            i.fab.fa-alipay.reward-icon-alipay
                                        span.reward-list-item-money
                                            span.reward-money-num= moneyNum
                                            span.reward-money-unit ¥
                                span.reward-list-item-time= dateStr

    .author-content
        .create-site-post.author-content-item.single
            .author-content-item-tips 文章统计
            #posts-chart(data-start="2023-02" style="border-radius: 8px; height: 300px; padding: 10px;")
            #tags-chart(data-length="10" style="height: 300px; padding: 10px;")
            #categories-chart(data-parent="true" style="border-radius: 8px; height: 300px; padding: 10px;")

//- 脚本部分
script(src=url_for(theme.CDN.option.countup_js))
script.
    var initAboutPage = () => {
        const aboutPage = document.querySelector('#about-page');
        if (!aboutPage) return;

        // --- 打字机效果（循环：打字 → 停顿 → 删除 → 停顿 → 重新打字） ---
        const typewriterEl = document.getElementById('about-typewriter');
        if (typewriterEl) {
            if (window._typewriterTimer) clearTimeout(window._typewriterTimer);
            typewriterEl.textContent = '';
            const text = '遇事不决，可问春风';
            let i = 0;
            let deleting = false;
            const tick = () => {
                if (!deleting) {
                    typewriterEl.textContent = text.slice(0, i + 1);
                    i++;
                    if (i >= text.length) {
                        deleting = true;
                        window._typewriterTimer = setTimeout(tick, 1500);
                    } else {
                        window._typewriterTimer = setTimeout(tick, 150);
                    }
                } else {
                    i--;
                    typewriterEl.textContent = text.slice(0, i);
                    if (i <= 0) {
                        deleting = false;
                        window._typewriterTimer = setTimeout(tick, 500);
                    } else {
                        window._typewriterTimer = setTimeout(tick, 80);
                    }
                }
            };
            tick();
        }

        // --- Umami 统计 ---
        const statisticEl = document.getElementById('statistic');
        if (!statisticEl) return;

        // --- 1. 配置信息 ---
        const config = {
            token: "XXX".replace(/[\r\n\s]/g, ""),
            id: "XXX",
            api: "XXX"
        };

        // --- 2. 静态结构初始化 ---
        statisticEl.innerHTML = `
            <div><span>今日人数</span><span id="uvToday">0</span></div>
            <div><span>今日访问</span><span id="pvToday">0</span></div>
            <div><span>昨日人数</span><span id="uvYesterday">0</span></div>
            <div><span>昨日访问</span><span id="pvYesterday">0</span></div>
            <div><span>本月访问</span><span id="pvMonth">0</span></div>
            <div><span>总访问量</span><span id="pvTotal">0</span></div>
        `;

        // --- 3. 渲染函数 ---
        const renderVal = (id, val) => {
            const el = document.getElementById(id);
            if (!el) return;
            const num = val || 0;
            if (window.CountUp) {
                new CountUp(id, 0, num, 0, 1.5).start();
            } else {
                el.innerText = num;
            }
        };

        // --- 4. 时间计算 ---
        const now = Date.now();
        const todayStart = new Date().setHours(0, 0, 0, 0);
        const yesterdayStart = todayStart - 86400000;
        const monthStart = new Date(new Date().getFullYear(), new Date().getMonth(), 1).getTime();

        // --- 5. 获取数据 ---
        const fetchStats = (start, end) =>
            fetch(`${config.api}?startAt=${start}&endAt=${end}`, {
                headers: {'Authorization': `Bearer ${config.token}`, 'Content-Type': 'application/json'}
            }).then(res => res.json());

        // 使用 Promise.all 并行请求所有数据
        Promise.all([
            fetchStats(0, now),             // Total
            fetchStats(todayStart, now),    // Today
            fetchStats(yesterdayStart, todayStart - 1), // Yesterday
            fetchStats(monthStart, now)     // Month
        ]).then(([total, today, yesterday, month]) => {
            renderVal('pvTotal', total.pageviews);
            renderVal('uvToday', today.visitors);
            renderVal('pvToday', today.pageviews);
            renderVal('uvYesterday', yesterday.visitors);
            renderVal('pvYesterday', yesterday.pageviews);
            renderVal('pvMonth', month.pageviews);
        }).catch(err => console.error('Umami Stats Error:', err));
    };

    // 绑定初始化
    const startInit = () => {
        if (typeof btf !== 'undefined') {
            initAboutPage();
            if (btf.addGlobalFn) {
                btf.addGlobalFn('pjaxComplete', initAboutPage, 'initAboutPage');
            } else {
                document.addEventListener('pjax:complete', initAboutPage);
            }
        } else {
            setTimeout(startInit, 100);
        }
    };

    startInit();
```

Umami部分参考

[🏠 站内链接，放心访问

Butterfly统计Umami及Vercel部署

June's Blog](/posts/a939a54d/)

### 3. 添加 countup_js

使用的 countupJs 来实现数字递增滚动效果，如不需要可不做这一步，并去除 `about.pug` 中 js 的监听

在`_config.butterfly.yml`

```
  CDN:
    option:
      # main_css:
      .....
+     # countupJS
+     countup_js: /js/countup.js
```

新建 `[blogRoot]\source\js\countup.js`

```javascript
var CountUp = function (target, startVal, endVal, decimals, duration, options) {
  var self = this;
  self.version = function () {
    return "1.9.2";
  };
  self.options = {
    useEasing: true,
    useGrouping: true,
    separator: ",",
    decimal: ".",
    easingFn: easeOutExpo,
    formattingFn: formatNumber,
    prefix: "",
    suffix: "",
    numerals: [],
  };
  if (options && typeof options === "object") {
    for (var key in self.options) {
      if (options.hasOwnProperty(key) && options[key] !== null) {
        self.options[key] = options[key];
      }
    }
  }
  if (self.options.separator === "") {
    self.options.useGrouping = false;
  } else {
    self.options.separator = "" + self.options.separator;
  }
  var lastTime = 0;
  var vendors = ["webkit", "moz", "ms", "o"];
  for (var x = 0; x < vendors.length && !window.requestAnimationFrame; ++x) {
    window.requestAnimationFrame = window[vendors[x] + "RequestAnimationFrame"];
    window.cancelAnimationFrame =
      window[vendors[x] + "CancelAnimationFrame"] || window[vendors[x] + "CancelRequestAnimationFrame"];
  }
  if (!window.requestAnimationFrame) {
    window.requestAnimationFrame = function (callback, element) {
      var currTime = new Date().getTime();
      var timeToCall = Math.max(0, 16 - (currTime - lastTime));
      var id = window.setTimeout(function () {
        callback(currTime + timeToCall);
      }, timeToCall);
      lastTime = currTime + timeToCall;
      return id;
    };
  }
  if (!window.cancelAnimationFrame) {
    window.cancelAnimationFrame = function (id) {
      clearTimeout(id);
    };
  }
  function formatNumber(num) {
    num = num.toFixed(self.decimals);
    num += "";
    var x, x1, x2, x3, i, l;
    x = num.split(".");
    x1 = x[0];
    x2 = x.length > 1 ? self.options.decimal + x[1] : "";
    if (self.options.useGrouping) {
      x3 = "";
      for (i = 0, l = x1.length; i < l; ++i) {
        if (i !== 0 && i % 3 === 0) {
          x3 = self.options.separator + x3;
        }
        x3 = x1[l - i - 1] + x3;
      }
      x1 = x3;
    }
    if (self.options.numerals.length) {
      x1 = x1.replace(/[0-9]/g, function (w) {
        return self.options.numerals[+w];
      });
      x2 = x2.replace(/[0-9]/g, function (w) {
        return self.options.numerals[+w];
      });
    }
    return self.options.prefix + x1 + x2 + self.options.suffix;
  }
  function easeOutExpo(t, b, c, d) {
    return (c * (-Math.pow(2, (-10 * t) / d) + 1) * 1024) / 1023 + b;
  }
  function ensureNumber(n) {
    return typeof n === "number" && !isNaN(n);
  }
  self.initialize = function () {
    if (self.initialized) {
      return true;
    }
    self.error = "";
    self.d = typeof target === "string" ? document.getElementById(target) : target;
    if (!self.d) {
      self.error = "[CountUp] target is null or undefined";
      return false;
    }
    self.startVal = Number(startVal);
    self.endVal = Number(endVal);
    if (ensureNumber(self.startVal) && ensureNumber(self.endVal)) {
      self.decimals = Math.max(0, decimals || 0);
      self.dec = Math.pow(10, self.decimals);
      self.duration = Number(duration) * 1000 || 2000;
      self.countDown = self.startVal > self.endVal;
      self.frameVal = self.startVal;
      self.initialized = true;
      return true;
    } else {
      self.error = "[CountUp] startVal (" + startVal + ") or endVal (" + endVal + ") is not a number";
      return false;
    }
  };
  self.printValue = function (value) {
    var result = self.options.formattingFn(value);
    if (self.d.tagName === "INPUT") {
      this.d.value = result;
    } else {
      if (self.d.tagName === "text" || self.d.tagName === "tspan") {
        this.d.textContent = result;
      } else {
        this.d.innerHTML = result;
      }
    }
  };
  self.count = function (timestamp) {
    if (!self.startTime) {
      self.startTime = timestamp;
    }
    self.timestamp = timestamp;
    var progress = timestamp - self.startTime;
    self.remaining = self.duration - progress;
    if (self.options.useEasing) {
      if (self.countDown) {
        self.frameVal = self.startVal - self.options.easingFn(progress, 0, self.startVal - self.endVal, self.duration);
      } else {
        self.frameVal = self.options.easingFn(progress, self.startVal, self.endVal - self.startVal, self.duration);
      }
    } else {
      if (self.countDown) {
        self.frameVal = self.startVal - (self.startVal - self.endVal) * (progress / self.duration);
      } else {
        self.frameVal = self.startVal + (self.endVal - self.startVal) * (progress / self.duration);
      }
    }
    if (self.countDown) {
      self.frameVal = self.frameVal < self.endVal ? self.endVal : self.frameVal;
    } else {
      self.frameVal = self.frameVal > self.endVal ? self.endVal : self.frameVal;
    }
    self.frameVal = Math.round(self.frameVal * self.dec) / self.dec;
    self.printValue(self.frameVal);
    if (progress < self.duration) {
      self.rAF = requestAnimationFrame(self.count);
    } else {
      if (self.callback) {
        self.callback();
      }
    }
  };
  self.start = function (callback) {
    if (!self.initialize()) {
      return;
    }
    self.callback = callback;
    self.rAF = requestAnimationFrame(self.count);
  };
  self.pauseResume = function () {
    if (!self.paused) {
      self.paused = true;
      cancelAnimationFrame(self.rAF);
    } else {
      self.paused = false;
      delete self.startTime;
      self.duration = self.remaining;
      self.startVal = self.frameVal;
      requestAnimationFrame(self.count);
    }
  };
  self.reset = function () {
    self.paused = false;
    delete self.startTime;
    self.initialized = false;
    if (self.initialize()) {
      cancelAnimationFrame(self.rAF);
      self.printValue(self.startVal);
    }
  };
  self.update = function (newEndVal) {
    if (!self.initialize()) {
      return;
    }
    newEndVal = Number(newEndVal);
    if (!ensureNumber(newEndVal)) {
      self.error = "[CountUp] update() - new endVal is not a number: " + newEndVal;
      return;
    }
    self.error = "";
    if (newEndVal === self.frameVal) {
      return;
    }
    cancelAnimationFrame(self.rAF);
    self.paused = false;
    delete self.startTime;
    self.startVal = self.frameVal;
    self.endVal = newEndVal;
    self.countDown = self.startVal > self.endVal;
    self.rAF = requestAnimationFrame(self.count);
  };
  if (self.initialize()) {
    self.printValue(self.startVal);
  }
};
```

### 4. 判断 type=’about’ 引入结构

修改`[blogRoot]\themes\butterfly\layout\page.pug`, 在 case 中加入判断, 注意缩进

```
case page.type
  when 'tags'
    include includes/page/tags.pug
+  when 'about'
+    include includes/page/about.pug
```

### 5. 添加css

#### about.css

```css
b,strong {
    font-weight: bolder;
    color: var(--june-lighttext)
}

p.p.large, span.p.large {
    font-size: 2.5rem;
    line-height: 1.4;
}

p.p.center, span.p.center {
    display: block;
    text-align: center;
}

#about-typewriter::after {
    content: '|';
    animation: blink 1s step-end infinite;
    margin-left: 2px;
    font-weight: 300;
}

#about-typewriter {
    margin: 1.5rem 0;
}

@keyframes blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0; }
}

#gitcalendar {
    margin: 0 auto;
    border-radius: 24px;
    background: var(--june-card-bg);
    border: var(--style-border-always);
    box-shadow: var(--june-shadow-border);
    position: relative;
    padding: 1rem 2rem;
    overflow: hidden;
}

#page:has(#about-page) {
    border: 0;
    box-shadow: none !important;
    padding: 0 !important;
    background: transparent !important;
}

#page:has(#about-page) .page-title {
    display: none;
}

.page:has(#about-page) #footer-wrap {
    opacity: 1;
    overflow: visible;
    height: auto !important;
    min-height: 16px;
    /*color: #666;*/
}

#web_bg ~ .page:has(#about-page) {
    background: var(--june-background);
}

#about-page .author-box {
    position: relative;
}
#about-page .author-box .author-img {
    margin: auto;
    border-radius: 50%;
    overflow: hidden;
    width: 180px;
    height: 180px;
}
#about-page .author-box .author-img img {
    border-radius: 50%;
    overflow: hidden;
    width: 180px;
    height: 180px;
}

#about-page .author-box .image-dot {
    width: 45px;
    height: 45px;
    background: #6bdf8f;
    position: absolute;
    border-radius: 50%;
    border: 6px solid var(--june-background);
    top: 50%;
    left: 50%;
    transform: translate(35px, 45px);
}

.author-content {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    width: 100%;
    margin-top: 1rem;
}

#about-page .myInfoAndSayHello {
    display: flex;
    flex-direction: column;
    justify-content: center;
    color: var(--june-white);
    background: linear-gradient(120deg, #5b27ff 0, #00d4ff 100%);
    background-size: 200%;
    animation: gradient 15s ease infinite;
    width: 47%;
    gap: 0.5rem;
}

.author-content-item {
    width: 49%;
    border-radius: 24px;
    background: var(--june-card-bg);
    border: var(--style-border-always);
    box-shadow: var(--june-shadow-border);
    position: relative;
    padding: 1rem 2rem;
    overflow: hidden;
}

#about-page .myInfoAndSayHello .title1 {
    opacity: 0.8;
    line-height: 1.3;
}

#about-page .myInfoAndSayHello .title2 {
    font-size: 36px;
    font-weight: 700;
    line-height: 1.1;
    margin: 0.5rem 0;
}
.inline-word {
    word-break: keep-all;
    white-space: nowrap;
}

#about-page .myInfoAndSayHello .title1 {
    opacity: 0.8;
    line-height: 1.3;
}

@media screen and (max-width: 768px) {
    .author-content-item.map {
        margin-bottom: 0;
    }
}
#about-page .about-statistic {
    min-height: 380px;
    width: 39%;
    background: url(https://img.june-pj.cn/img/2024/05/640dc8c72f623.webp) no-repeat top;
    background-size: cover;
    color: var(--june-white);
    overflow: hidden;
}
#about-page .about-statistic::after {
    box-shadow: 0 -159px 173px 71px #0c1c2c inset;
    position: absolute;
    content: "";
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
}
.author-content-item .card-content {
    position: absolute;
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
    z-index: 2;
    display: flex;
    flex-direction: column;
    padding: 1rem 2rem;
}

.author-content-item .card-content .author-content-item-title {
    margin-bottom: 0.5rem;
}
.author-content-item .author-content-item-title {
    font-size: 36px;
    font-weight: 700;
    line-height: 1;
}
#statistic {
    font-size: 16px;
    border-radius: 15px;
    width: 100%;
    color: var(--june-white);
    display: flex;
    justify-content: space-between;
    flex-direction: row;
    flex-wrap: wrap;
    margin-top: 1rem;
    margin-bottom: 2rem;
}
#statistic div span:first-child {
    opacity: 0.8;
    font-size: 12px;
}
#statistic div span:last-child {
    font-weight: 700;
    font-size: 34px;
    line-height: 1;
    white-space: nowrap;
}
#statistic div {
    display: flex;
    justify-content: space-between;
    flex-direction: column;
    width: 50%;
    margin-bottom: 0.5rem;
}

.post-tips {
    color: var(--june-gray);
    font-size: 14px;
    position: absolute;
    bottom: 1rem;
    left: 2rem;
}
.post-tips a {
    color: var(--june-gray) !important;
    border: none !important;
}
.author-content-item .card-content .banner-button-group {
    position: absolute;
    bottom: 1.5rem;
    right: 2rem;
}
.author-content-item .card-content .banner-button-group .banner-button {
    height: 40px;
    width: 124px;
    border-radius: 20px;
    justify-content: center;
    background: var(--june-card-bg);
    color: var(--font-color);
    display: flex;
    align-items: center;
    z-index: 1;
    transition: 0.3s;
    cursor: pointer;
    border-bottom: 0 !important;
}
.author-content-item .card-content .banner-button-group .banner-button i {
    margin-right: 8px;
    font-size: 1rem;
}
#about-page .author-content-item .card-content .banner-button-group .banner-button i {
    font-size: 1.5rem;
}

.author-content-item .card-content .banner-button-group .banner-button:hover {
    background: var(--june-main);
    color: var(--june-white);
    border-radius: 20px !important;
}
.author-content-item.personalities {
    position: relative;
    width: 52%;
    min-height: 200px;
}

.author-content-item.personalities .image {
    position: absolute;
    right: 30px;
    top: 10px;
    width: 220px;
    transition: transform 2s cubic-bezier(0.13, 0.45, 0.21, 1.02);
}
.author-content-item.personalities .image img {
    display: block;
    margin: 0 auto 20px;
    max-width: 100%;
    transition: filter 375ms ease-in 0.2s;
}
.author-content-item.personalities:hover .image {
    transform: rotate(-10deg);
}
.author-content-item:hover .card-background-icon {
    transform: rotate(20deg);
}
.author-content-item.personalities .title2 {
    font-size: 36px;
    font-weight: 700;
    line-height: 1.1;
}

.author-content-item.map {
    background: url(https://img.june-pj.cn/img/2024/07/location.webp) no-repeat center;
    min-height: 160px;
    max-height: 400px;
    position: relative;
    overflow: hidden;
    margin-bottom: 0.5rem;
    height: 60%;
    background-size: 100%;
    transition: 1s ease-in-out;
}
[data-theme="dark"] .author-content-item.map {
    background: url(https://img.june-pj.cn/img/2024/07/location.webp) no-repeat center;
    background-size: 100%;
}

.author-content-item.single {
    width: 100%;
}

.author-content-item.map .map-title {
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    background: var(--june-maskbg);
    padding: 0.5rem 2rem;
    backdrop-filter: saturate(180%) blur(20px);
    -webkit-backdrop-filter: blur(20px);
    transition: 1s ease-in-out;
    font-size: 20px;
}
.author-content-item.map .map-title b {
    color: var(--font-color);
}
.author-content-item.selfInfo {
    display: flex;
    min-height: 100px;
    max-height: 400px;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    height: -webkit-fill-available;
    height: 40%;
}
.author-content-item.selfInfo div {
    display: flex;
    flex-direction: column;
    margin: 0.5rem 2rem 0.5rem 0;
}
.author-content-item.selfInfo .selfInfo-title {
    opacity: 0.8;
    font-size: 12px;
    line-height: 1;
    margin-bottom: 8px;
}
.author-content-item.selfInfo .selfInfo-content {
    font-weight: 700;
    font-size: 34px;
    line-height: 1;
}
.author-content-item-group.column.mapAndInfo {
    width: 59%;
}
.author-content-item.map:hover {
    background-size: 120%;
    transition: 4s ease-in-out;
    background-position-x: 0;
    background-position-y: 36%;
}
.author-content-item.map:hover .map-title {
    bottom: -100%;
}
.author-content-item-group.column {
    display: flex;
    flex-direction: column;
    width: 49%;
    justify-content: space-between;
}

.post-tips a:hover {
    color: var(--june-main) !important;
    background: none !important;
}

.author-content-item.single.reward {
    overflow: visible;
}

.author-content-item.single.reward .reward-list-updateDate {
    color: var(--june-gray);
    font-size: 14px;
}

.author-content-item.single.reward .post-reward {
    position: relative;
    margin-top: 0;
    width: auto;
    text-align: center;
    pointer-events: auto;
    z-index: 10;
}

.author-content-item.single.reward .post-reward .reward-button {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: var(--june-card-bg);
    color: var(--font-color);
    border: var(--style-border-always);
    box-shadow: var(--june-shadow-border);
    padding: 8px 18px;
    border-radius: 20px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.3s;
    white-space: nowrap;
}

.author-content-item.single.reward .post-reward .reward-button::after {
    content: '支持博主';
}

.author-content-item.single.reward .post-reward .reward-button:hover {
    background: var(--june-main);
    color: var(--june-white);
    border-color: var(--june-main);
}

.author-content-item.single.reward .post-reward .reward-button i {
    font-size: 14px;
}
.author-content .post-reward .reward-main {
    bottom: 0;
    top: 50px;
    left: auto;
    right: 0;
}
.author-content .post-reward .reward-main .reward-all:before {
    top: -11px;
    bottom: auto;
}
#about-page .post-reward .reward-item a:hover {
    background: transparent !important;
}
#about-page .post-reward .reward-item a {
    border-bottom: none !important;
}
#about-page .post-reward .reward-item a img {
    margin-bottom: 0 !important;
}
#about-page .post-reward .reward-main .reward-all {
    border-radius: 10px;
    padding: 20px 10px !important;
}
.post-reward .reward-main .reward-all .reward-item {
    padding: 0 8px !important;
}
.post-reward .reward-main .reward-all li.reward-item::before {
    content: none !important;
}
.post-reward .reward-main .reward-all:after {
    content: none !important;
}
.author-content-item .author-content-item-tips {
    opacity: 0.8;
    font-size: 12px;
    margin-bottom: 0.5rem;
}
.card-background-icon {
    font-size: 12rem;
    opacity: 0.2;
    position: absolute;
    right: 0;
    bottom: -40%;
    transform: rotate(30deg);
    transition: 2s ease-in-out;
}

.author-content-item .content-bottom {
    margin-top: auto;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.author-content-item .card-content .banner-button-group {
    position: absolute;
    bottom: 1.5rem;
    right: 2rem;
}

@media screen and (max-width: 768px) {
    #gitcalendar {
        display: none;
    }
    [data-theme="dark"] .author-content-item .card-content .banner-button-group .banner-button {
        color: var(--june-black) !important;
    }
    .author-content-item .card-content .banner-button-group .banner-button:hover {
        background: none !important;
    }
    .author-content {
        margin-top: 0;
    }
    .author-content-item {
        width: 100% !important;
        margin-top: 1rem;
        padding: 1rem;
    }
    .author-content-item.map {
        margin-bottom: 0;
    }
    .author-content-item-group.column {
        width: 100% !important;
    }
    .author-content-item.selfInfo {
        height: auto;
    }
    .author-content-item.selfInfo div {
        width: calc(50% - 1rem);
        margin-right: 0;
    }
    .author-content-item.personalities {
        min-height: 200px;
        height: auto;
    }
    .author-content-item.personalities .image {
        width: 150px;
        right: 10px;
        top: 10px;
    }
    p.p.large, span.p.large {
        font-size: 1.8rem;
    }
    .post-tips {
        left: auto;
    }
    .post-reward {
        display: none;
    }
    .layout > div:first-child:not(.recent-posts) {
        /* border-radius: 0; */
        padding: 0 1rem !important;
        box-shadow: none !important;
        background: var(--june-background);
    }
    .author-content-item .card-content .banner-button-group .banner-button-text {
        display: none;
    }
    .author-content-item .card-content .banner-button-group {
        right: 1rem;
        bottom: 1rem;
    }
    .author-content-item .card-content .banner-button-group .banner-button {
        background: 0 0;
        padding: 0;
    }
    .author-content-item .card-content .banner-button-group .banner-button i {
        margin-right: 0;
        font-size: 1.5rem;
        background: white;
        border-radius: 50%;
        padding: 6px;
        margin-left: 80px;
    }
    .author-content-item .card-content .banner-button-group .banner-button:hover i {
        background: var(--june-background) !important;
        color: var(--june-theme);
    }
    #selfInfo-content-year {
        width: 90px;
    }
}

/* 赞赏的css */

.author-content-item.single.reward .reward-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.author-content-item.single.reward .reward-header .author-content-item-title {
    font-size: 36px;
    font-weight: 700;
    line-height: 1;
}

.reward-list-all {
    display: flex;
    flex-wrap: wrap;
    flex-direction: row;
    margin-top: 1rem;
    margin-bottom: 0.5rem;
    margin-left: -0.375rem;
    margin-right: -0.375rem;
}

.reward-list-all > .reward-list-item,
.reward-list-all > a.reward-list-item {
    display: flex;
    flex-direction: row;
    align-items: center;
    padding: 0.875rem 1.25rem;
    border-radius: 12px;
    border: var(--style-border-always);
    width: calc(25% - 0.75rem);
    height: 88px;
    margin: 0 0.375rem 0.75rem 0.375rem;
    box-shadow: var(--june-shadow-border);
    position: relative;
    overflow: visible;
    transition: all 0.3s ease;
    color: var(--font-color);
    text-decoration: none;
    cursor: default;
}

a.reward-list-item {
    cursor: pointer !important;
}

a.reward-list-item:hover {
    border-color: var(--june-main) !important;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08) !important;
    transform: translateY(-3px);
    background: none !important;
}

/* 友链标签 - 丝带风格贴在右上角 */
.reward-friend-tag {
    position: absolute;
    top: -1px;
    right: -1px;
    background: linear-gradient(135deg, var(--june-main), var(--june-theme, #49b1f5));
    color: #fff;
    font-size: 12px;
    line-height: 1;
    padding: 4px 10px 4px 12px;
    border-radius: 0 12px 0 12px;
    font-weight: 600;
    z-index: 1;
    letter-spacing: 0.5px;
}

.reward-list-item-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
}

.reward-list-item > .reward-list-item-time,
a.reward-list-item > .reward-list-item-time {
    position: absolute;
    bottom: 6px;
    right: 1.25rem;
}

.reward-list-item-left {
    display: flex;
    align-items: center;
    min-width: 0;
    flex: 1;
}

.reward-list-avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    object-fit: cover;
    margin-right: 10px;
    flex-shrink: 0;
    border: 2px solid var(--june-card-border, #eee);
    transition: 0.3s;
}

a.reward-list-item:hover .reward-list-avatar {
    border-color: var(--june-main);
}

.reward-list-item-name {
    font-size: 0.95rem;
    font-weight: 700;
    line-height: 1.2;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

.reward-list-item-pay {
    display: flex;
    align-items: center;
    gap: 5px;
    flex-shrink: 0;
    margin-left: 12px;
}

.reward-icon-wechat {
    color: #07c160;
    font-size: 15px;
}

.reward-icon-alipay {
    color: #1677ff;
    font-size: 15px;
}

.reward-list-item-money {
    display: inline-flex;
    align-items: baseline;
    white-space: nowrap;
}

.reward-money-num {
    font-size: 22px;
    font-weight: 800;
    line-height: 1;
    letter-spacing: -0.5px;
}

.reward-money-unit {
    font-size: 12px;
    font-weight: 600;
    margin-left: 2px;
    opacity: 0.6;
}

.reward-list-item-time {
    font-size: 12px;
    color: var(--june-secondtext);
    white-space: nowrap;
    text-align: right;
    margin-top: 6px;
    opacity: 0.7;
}

@media screen and (max-width: 1200px) {
    .reward-list-all > .reward-list-item,
    .reward-list-all > a.reward-list-item {
        width: calc(33.333% - 0.75rem);
    }
}

@media screen and (max-width: 768px) {
    .reward-list-all > .reward-list-item,
    .reward-list-all > a.reward-list-item {
        width: calc(50% - 0.75rem);
    }
    .author-content-item.single.reward .reward-header .author-content-item-title {
        font-size: 28px;
    }
}
```

#### careers.css

```css
.author-content-item.careers {
    min-height: 400px;
}
.author-content-item.careers .careers-group {
    margin-top: 12px;
}
.author-content-item.careers .careers-item {
    display: flex;
    align-items: center;
}
.author-content-item.careers .careers-item .circle {
    width: 16px;
    height: 16px;
    margin-right: 8px;
    border-radius: 16px;
}
.author-content-item.careers .careers-item .name {
    color: var(--june-secondtext);
}
.author-content-item.careers .careers-item {
    display: flex;
    align-items: center;
}
.author-content-item.careers .careers-item .circle {
    width: 16px;
    height: 16px;
    margin-right: 8px;
    border-radius: 16px;
}
.author-content-item.careers .careers-item .name {
    color: var(--june-secondtext);
}
.author-content-item.careers img {
    position: absolute;
    left: 0;
    bottom: 20px;
    width: 100%;
    transition: 0.6s;
}
```

#### skills.css

```css
.site-card-group .site-card .info {
    margin-top: 0;
}
.site-card-group > a {
    width: calc(100% / 4 - 0.5rem);
    height: 150px;
    position: relative;
    display: block;
    margin: 0.5rem 0.25rem;
    float: left;
    overflow: hidden;
    padding: 0;
    border-radius: 8px;
    -webkit-transition: all 0.3s ease 0s, -webkit-transform 0.6s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    -moz-transition: all 0.3s ease 0s, -moz-transform 0.6s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    -o-transition: all 0.3s ease 0s, -o-transform 0.6s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    -ms-transition: all 0.3s ease 0s, -ms-transform 0.6s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    transition: all 0.3s ease 0s, transform 0.6s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    -webkit-box-shadow: none;
    box-shadow: none;
    border: var(--style-border) !important;
}

.site-card-group > a .wrapper {
    position: relative;
}

.site-card-group > a .cover {
    width: 100%;
    -webkit-transition: -webkit-transform 0.5s ease-out;
    -moz-transition: -moz-transform 0.5s ease-out;
    -o-transition: -o-transform 0.5s ease-out;
    -ms-transition: -ms-transform 0.5s ease-out;
    transition: transform 0.5s ease-out;
}

.site-card-group > a .info,
.site-card-group > a .wrapper .cover {
    position: absolute;
    top: 0;
    left: 0;
}

.site-card-group > a .info {
    display: -webkit-box;
    display: -moz-box;
    display: -webkit-flex;
    display: -ms-flexbox;
    /*display: box;*/
    display: flex;
    -webkit-box-orient: vertical;
    -moz-box-orient: vertical;
    -o-box-orient: vertical;
    -webkit-flex-direction: column;
    -ms-flex-direction: column;
    flex-direction: column;
    -webkit-box-pack: center;
    -moz-box-pack: center;
    -o-box-pack: center;
    -ms-flex-pack: center;
    -webkit-justify-content: center;
    justify-content: center;
    -webkit-box-align: center;
    -moz-box-align: center;
    -o-box-align: center;
    -ms-flex-align: center;
    -webkit-align-items: center;
    align-items: center;
    width: 100%;
    height: 100%;
    overflow: hidden;
    border-radius: 3px;
    background-color: rgba(255, 255, 255, 0.7);
    -webkit-transition: -webkit-transform 0.5s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    -moz-transition: -moz-transform 0.5s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    -o-transition: -o-transform 0.5s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    -ms-transition: -ms-transform 0.5s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
    transition: transform 0.5s cubic-bezier(0.6, 0.2, 0.1, 1) 0s;
}

.site-card-group > a .info img {
    position: relative;
    top: 45px;
    width: 80px;
    height: 80px;
    border-radius: 50%;
    -webkit-box-shadow: 0 0 10px rgb(0 0 0 / 30%);
    box-shadow: 0 0 10px rgb(0 0 0 / 30%);
    z-index: 1;
    text-align: center;
    pointer-events: none;
}

.site-card-group > a .info span {
    padding: 20px 10% 60px 10%;
    font-size: 16px;
    width: 100%;
    text-align: center;
    -webkit-box-shadow: 0 0 10px rgb(0 0 0 / 30%);
    box-shadow: 0 0 10px rgb(0 0 0 / 30%);
    background-color: rgba(255, 255, 255, 0.7);
    color: var(--font-color);
    white-space: nowrap;
    overflow: hidden;
    -o-text-overflow: ellipsis;
    text-overflow: ellipsis;
}

.site-card-group .site-card:hover {
    border-color: var(--june-main) !important;
    background-color: var(--june-main) !important;
    -webkit-box-shadow: var(--june-shadow-theme) !important;
    box-shadow: var(--june-shadow-theme) !important;
}
.site-card-group > a:hover .wrapper img {
    -webkit-transform: scale(1.2);
    -moz-transform: scale(1.2);
    -o-transform: scale(1.2);
    -ms-transform: scale(1.2);
    transform: scale(1.2);
}

.site-card-group > a .cover {
    width: 100%;
    -webkit-transition: -webkit-transform 0.5s ease-out;
    -moz-transition: -moz-transform 0.5s ease-out;
    -o-transition: -o-transform 0.5s ease-out;
    -ms-transition: -ms-transform 0.5s ease-out;
    transition: transform 0.5s ease-out;
}
.site-card-group > a .wrapper img {
    height: 150px;
    pointer-events: none;
}
.site-card-group .site-card .wrapper img {
    -webkit-transition: -webkit-transform 0.5s ease-out !important;
    -moz-transition: -moz-transform 0.5s ease-out !important;
    -o-transition: -o-transform 0.5s ease-out !important;
    -ms-transition: -ms-transform 0.5s ease-out !important;
    transition: transform 0.5s ease-out !important;
}
.site-card-group > a .wrapper .fadeIn {
    -webkit-animation: coverIn 0.8s ease-out forwards;
    -moz-animation: coverIn 0.8s ease-out forwards;
    -o-animation: coverIn 0.8s ease-out forwards;
    -ms-animation: coverIn 0.8s ease-out forwards;
    animation: coverIn 0.8s ease-out forwards;
}

.site-card-group > a:hover .info {
    -webkit-transform: translateY(-100%);
    -moz-transform: translateY(-100%);
    -o-transform: translateY(-100%);
    -ms-transform: translateY(-100%);
    transform: translateY(-100%);
}
```

### 6. 创建创造力数据

新建`[blogRoot]\source\_data\creativity.yml`

```yaml
- class_name: 开启创造力
  creativity_list:
    - name: Java
      color: "#fff"
      icon: https://img.june-pj.cn/img/2024/05/java-logo.webp
    - name: MySQL
      color: "#3e6e93"
      icon: https://img.june-pj.cn/img/2024/05/mysql.webp
    - name: MyBatis
      color: "#808B96"
      icon: https://img.june-pj.cn/img/2024/01/16/mybatis-removebg-preview.png
    - name: Spring
      color: "#186A3B"
      icon: https://img.june-pj.cn/img/2024/01/16/spring.png
    - name: Node
      color: "#333"
      icon: https://img.june-pj.cn/img/2025/06/node-logo.svg
    - name: SpringBoot
      color: "#fff"
      icon: https://spring.io/img/projects/spring-boot.svg
    - name: Git
      color: "#f05133"
      icon: https://img.june-pj.cn/img/2024/05/git.webp
    - name: Docker
      color: "#57b6e6"
      icon: https://img.june-pj.cn/img/2024/05/docker.webp
    - name: Nacos
      color: "#2E3034"
      icon: https://img.june-pj.cn/img/2024/05/Nacos%20logo.webp
    - name: Linux
      color: "#4c83bb"
      icon: https://img.june-pj.cn/img/2024/01/16/Ubuntu_logo.png
    - name: Vue
      color: "#fff"
      icon: https://img.june-pj.cn/img/2024/05/vue.webp
    - name: Redis
      color: "#333"
      icon: https://img.june-pj.cn/img/2024/01/16/redis_logo.png
    - name: SpringCloud
      color: "#fff"
      icon: https://spring.io/img/projects/spring-cloud.svg
    - name: ES
      color: "#CCD1D1"
      icon: https://img.june-pj.cn/img/2024/01/16/elasticsearch.png
    - name: React
      color: "#222"
      icon: data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9Ii0xMS41IC0xMC4yMzE3NCAyMyAyMC40NjM0OCI+CiAgPHRpdGxlPlJlYWN0IExvZ288L3RpdGxlPgogIDxjaXJjbGUgY3g9IjAiIGN5PSIwIiByPSIyLjA1IiBmaWxsPSIjNjFkYWZiIi8+CiAgPGcgc3Ryb2tlPSIjNjFkYWZiIiBzdHJva2Utd2lkdGg9IjEiIGZpbGw9Im5vbmUiPgogICAgPGVsbGlwc2Ugcng9IjExIiByeT0iNC4yIi8+CiAgICA8ZWxsaXBzZSByeD0iMTEiIHJ5PSI0LjIiIHRyYW5zZm9ybT0icm90YXRlKDYwKSIvPgogICAgPGVsbGlwc2Ugcng9IjExIiByeT0iNC4yIiB0cmFuc2Zvcm09InJvdGF0ZSgxMjApIi8+CiAgPC9nPgo8L3N2Zz4K
    - name: CSS3
      color: "#2c51db"
      icon: https://img.june-pj.cn/img/2024/05/css3.webp
    - name: JS
      color: "#f7cb4f"
      icon: https://img.june-pj.cn/img/2024/05/js.webp
    - name: HTML
      color: "#e9572b"
      icon: https://img.june-pj.cn/img/2024/05/html5.webp
```
