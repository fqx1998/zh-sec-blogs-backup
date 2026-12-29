---
title: '[CISCN2019 华北赛区 Day1 Web2]ikun'
author: fushuling
blog_name: fushulingのblog
blog_url: https://fushuling.com/
source_url: https://fushuling.com/index.php/2022/03/15/ciscn2019-%E5%8D%8E%E5%8C%97%E8%B5%9B%E5%8C%BA-day1-web2ikun
published_at: '2022-03-15'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 进入页面，仔细分析，可以找到许多的有用信息。首先有个登录和注册按钮，可以猜想会不会有sql注入，其次下面有一行…
license: 版权归原作者所有
content_hash: sha256:8f8e6f761bd6ff26c8faf32e39ca1da65ef5f6500f00494fddf6946366748eb7
---

> **原文标题**：[CISCN2019 华北赛区 Day1 Web2]ikun
> **作者 / 博客**：fushuling（[fushulingのblog](https://fushuling.com/)）
> **原文链接**：<https://fushuling.com/index.php/2022/03/15/ciscn2019-%E5%8D%8E%E5%8C%97%E8%B5%9B%E5%8C%BA-day1-web2ikun>
> **发布日期**：2022-03-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](http://82.157.233.217/wp-content/uploads/2022/03/1-1-1024x470.png)

进入页面，仔细分析，可以找到许多的有用信息。首先有个登录和注册按钮，可以猜想会不会有sql注入，其次下面有一行小字，ikun们冲，一定要买到lv6!!!可想，我们要通过什么方式购买lv6的账号。但往下面一看，只有低等级的账号，都不够lv6,一页一页翻着找不是很现实，所以我写了个爬虫跑了一下，寻找带有lv6的页数。

![](http://82.157.233.217/wp-content/uploads/2022/03/3-2-1024x425.png)

最后在181页找到了它，注册小号看看能不能买。

![](http://82.157.233.217/wp-content/uploads/2022/03/4-1-1024x688.png)

![](http://82.157.233.217/wp-content/uploads/2022/03/5-2.png)

bp抓个包，首先，我们的钱肯定是不够的。我们只有1000块，Lv6的号要一千来万。这时我们呢看到discount这里，这是一个支付逻辑漏洞，它把折扣放到前端了，确实很愚蠢，我们把discount改的很小很小，就可以成功买到这个东西了

![](http://82.157.233.217/wp-content/uploads/2022/03/6-1.png)

但它提示我们只有admin的账号才能访问该页面，看来要同级越权了。注意到之前我们抓包的时候,cookie的旁边有个jwt,这也是一种验证身份的东西，在网上解密一下。

![在这里插入图片描述](./images/01.webp)

这里就可以看到，就是这个东西阻碍了我们进入购买页面。直接把aaa改成admin可以吗？不可以，jwt是有独立密匙的，没有密匙是办不成的。用jwtcrack跑一下，找到密匙1Kun,这下就可以成功伪造了.

![在这里插入图片描述](./images/02.webp)

进入页面，查看源码，找到了出题人的提示

![在这里插入图片描述](./images/03.webp)

下载www.zip，寻找源码，发现源码在become这里用了pickel,这是存在python反序列化漏洞的

![在这里插入图片描述](./images/04.webp)

传入，得到flag

![在这里插入图片描述](./images/05.webp)
