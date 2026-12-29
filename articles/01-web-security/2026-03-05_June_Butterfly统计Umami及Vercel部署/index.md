---
title: Butterfly统计Umami及Vercel部署
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/a939a54d
published_at: '2026-03-05'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Hexo
- Butterfly美化
- Umami
summary: 之前一直使用 51la 做统计，但听说存在被投毒的情况。最近在整理博客后台时，决定更换统计工具，于是选择了更轻量、支持自托管的 Umami。
license: 版权归原作者所有
content_hash: sha256:c31361dd9904a2a19b8af7e5d6991ab9c6937a6f3560fa41efef5e6f3cff0dd5
---

> **原文标题**：Butterfly统计Umami及Vercel部署
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/a939a54d>
> **发布日期**：2026-03-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

相比 51la 等统计工具，**Umami更轻量、隐私友好，并且支持自托管**，非常适合个人博客使用。

### 美化之前

本站使用 **Hexo 6.0.0 + Butterfly 4.5.1**，其他版本请按实际情况调整。样式、脚本引入及全局变量用法可参考：

[🏠 站内链接，放心访问

Hexo博客添加自定义css和js文件

June's Blog](/posts/2e57d1d6/)

[🏠 站内链接，放心访问

Butterfly自用全局变量

June's Blog](/posts/cc83de85/)

## 参考链接

[🔗 站外链接，请注意甄别

在 Vercel 上部署 Umami 轻松实现网站流量统计

Heyjude'sBlog](/go.html?u=aHR0cHM6Ly93d3cuaGV5anVkZS5ibG9nL3poLWNuL3Bvc3RzL2hvdy10by1kZXBvbHktdW1hbWktd2l0aC12ZXJjZWwv)

[🔗 站外链接，请注意甄别

使用Docker搭建Umami统计，显示近一年的pv、uv数据的API搭建

张洪Heo](/go.html?u=aHR0cHM6Ly9ibG9nLnpoaGVvLmNvbS9wLzYxZTkuaHRtbA%3D%3D)

## 部署Umami

首先访问 [Umami GitHub仓库](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL3VtYW1pLXNvZnR3YXJlL3VtYW1p)，fork仓库后

打开[Vercel](/go.html?u=aHR0cHM6Ly92ZXJjZWwuY29tLw%3D%3D)，点击`Add New Project`，`import`刚刚fork的仓库，修改项目名称后点击`Deploy`。第一次部署通常会失败，因为此时还没有配置数据库，这是正常现象。

![](./images/01.webp)

回到`Vercel`仪表盘，进入刚刚创建的`Umami`项目，点击`Storage` ->`Create Database` -> `Neon`

![](./images/02.webp)

配置你的数据库的地区，我习惯用新加坡的

![](./images/03.webp)

然后就是配置`Resource Name`，创建好后可以直接管理项目

![](./images/04.webp)

回到项目，`Setting` ->`Environment Variables`，确认环境变量已添加，然后回到`Deployments`，点击刚刚失败的项目，重新部署`Redeploy`

![](./images/05.webp)

部署完后点击分配给你的域名（也可以去Damains配置你自己的域名）进入后台，第一次登陆的时候，默认为`admin/umami`，登陆完记得改密码

![](./images/06.webp)

## 配置Umami

添加需要统计的网站

![](./images/07.webp)

复制下面的`script`，添加到`_config.butterfly.yml` ->`inject`，可以添加下面的`data-domains`，避免本地访问产生统计脏数据

```html
<script defer src="https://XXX/script.js" data-website-id="XXX" data-domains="你的网站域名"></script>
```

![](./images/08.webp)

## 关于页面改造

在我原先的[关于页面](https://blog.june-pj.cn/posts/852ff07b/)基础上修改

### 获取token

[🔗 站外链接，请注意甄别

在线HTTP接口测试 - HTTP GET/POST模拟请求测试工具

JSON模拟请求](/go.html?u=aHR0cHM6Ly93d3cuc29qc29uLmNvbS9odHRwL3Rlc3QuaHRtbA%3D%3D)

输入：`https://你的地址/api/auth/login`，获取底下返回的token

```json
{
    "username": "用户名",
    "password": "密码"
}
```

![](./images/09.webp)

### 修改`about.pug`

由于原先是用`51la`的，所以要把原先那部分代码改造一下（注：上面的统计信息那块自己改一下就好，这里主要是改底下的script脚本）

修改`[blogRoot]\themes\butterfly\layout\includes\page\about.pug`

```
script.
    var initAboutPage = () => {
        const aboutPage = document.querySelector('#about-page');
        const statisticEl = document.getElementById('statistic');
        if (!aboutPage || !statisticEl) return;

        // --- 1. 配置信息 ---
        const config = {
            token: "刚刚获取的token".replace(/[\r\n\s]/g, ""),
            id: "你的data-website-id",
            api: "https://umami.june-pj.cn/api/websites/你的data-website-id/stats"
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

        // --- 6. 轮播逻辑优化 ---
        if (window.pursuitInterval) clearInterval(window.pursuitInterval);
        window.pursuitInterval = setInterval(() => {
            const show = document.querySelector('span[data-show]');
            if (!show) return;
            const next = show.nextElementSibling || document.querySelector('.first-tips');
            show.removeAttribute('data-show');
            show.setAttribute('data-up', '');
            next.setAttribute('data-show', '');
            setTimeout(() => {
                const up = document.querySelector('span[data-up]');
                if (up) up.removeAttribute('data-up');
            }, 400); // 延迟清理状态，匹配 CSS 动画时间
        }, 2000);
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
