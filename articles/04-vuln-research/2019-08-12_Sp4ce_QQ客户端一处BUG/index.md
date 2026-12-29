---
title: QQ客户端一处BUG
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/7f02.html
published_at: '2019-08-12'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- 日常
summary: 无意中发现的一处问题
license: 版权归原作者所有
content_hash: sha256:cb425774e9d34d74598416dfda6af671ed9eb2607e846a60a47262e637ffe03a
---

> **原文标题**：QQ客户端一处BUG
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/7f02.html>
> **发布日期**：2019-08-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

无意中发现的一处问题

# 详情

因为我电脑安装的`flash`不是国版的（不是那个某公司二次打包后的）直接安装的adobe官网的导致一些应用无法使用，比如QQ客户端的空间选项卡中的上传图片功能

![](./images/01.webp)

然后呢，点击时会跳转到`aodobe`官网

![](./images/02.webp)

验证猜想，QQ集成了几个web页面，那么如果把`aodobe`官网重定向呢？

先获取下访问的域名，这点可以用`wireshark`抓出来

![](./images/03.webp)

本地`hosts`再改下，再架个web服务器

![](./images/04.webp)

再写个`html`文件，放置于于`/www/go/getflashGeoError/`

![](./images/05.webp)

HTML代码如下

```html
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Document</title>
</head>
<script>
    alert(document.cookie);//弹cookie
    alert(navigator.userAgent);//弹UA
    alert("tx");//弹tx
</script>

<body>
    <h1>It works!</h1>
</body>

</html>
```

好了，测试下

![](./images/06.webp)

第一个框是`Cookie`的，由于没有`Cookie`所以为空

![](./images/07.webp)

第二个框是UA，可以看到是`Chrome 43`的内核

![](./images/08.webp)

第三个框

然后显示页面

![](./images/09.webp)

此时的页面是无法使用右键的，改下JS代码

```html
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Document</title>
</head>
<script>
    alert(document.cookie); //弹cookie
    alert(navigator.userAgent); //弹UA
    document.onselectstart = document.oncontextmenu = document.onmousedown = document.onkeydown = function() {
        return true;
    }
    alert("Cracked!");
</script>

<body>
    <h1>It works!</h1>
</body>

</html>
```

然后依旧失效，推测是客户端屏蔽了相关设置并非内核屏蔽。。

最后上个跳转玩玩。。

![](./images/10.webp)

# 思考

如果一个内网中，DNS服务被更改，把奥多比域名和`Flash.cn`的域名指向了恶意服务器，结合最近爆出的`CVE-2019-5786`或者更早的漏洞（内核43+以上的漏洞），是否可以搞点事情？
