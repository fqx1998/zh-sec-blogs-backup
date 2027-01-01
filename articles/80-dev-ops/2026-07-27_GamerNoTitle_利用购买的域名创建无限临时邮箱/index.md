---
title: 利用购买的域名创建无限临时邮箱
author: GamerNoTitle
blog_name: GamerNoTitle
blog_url: https://bili33.top/
source_url: https://bili33.top/posts/unlimited-email-with-custom-domain
published_at: '2026-07-27'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Email
- Domain
summary: The blog of a fameless developer & CTFer. Tech Otakus Save the World.
license: 版权归原作者所有
content_hash: sha256:254ef386ccd720ddcfc3ff301808cb8882d2ea7cbfa26a92c2eccadb6ab25648
---

> **原文标题**：利用购买的域名创建无限临时邮箱
> **作者 / 博客**：GamerNoTitle（[GamerNoTitle](https://bili33.top/)）
> **原文链接**：<https://bili33.top/posts/unlimited-email-with-custom-domain>
> **发布日期**：2026-07-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本页目录

1. [购买域名](#购买域名)
2. [绑定到 Cloudflare](#绑定到-cloudflare)
3. [设置 catch-all 邮件转发](#设置-catch-all-邮件转发)
4. [验证](#验证)
5. [局限性](#局限性)
6. [结尾](#结尾)

> NOTE
>
> 其实本来没打算写这个的，只是跟别人聊天的时候被问到了怎么操作，然后写了一篇简单的指南给别人，干脆就直接搬过来吧

# 购买域名

我是在 Spaceship 上面买的，其实直接哪家便宜买哪家就行

> Spaceship: <https://www.spaceship.com/>

像下图这种 `0.98$` 的都能入手，一年不到 7 块钱（已更换为 CNY 结算单位价格图）

![](./images/01.webp)

Spaceship 比较好的一点是可以直接支付宝支付，有些厂商可能需要绑卡支付

# 绑定到 Cloudflare

去到 Cloudflare 上添加域名，把自己的域名加进去

![](./images/02.webp)

Cloudflare 会给你提供 NS 服务器地址，对着 NS 服务器地址抄过去就好了，**记得删掉原来的**

![](./images/03.webp)

设置好后等个大概 15 分钟就可以了

# 设置 catch-all 邮件转发

在完成上面的绑定后，进入自己的域名设置

![](./images/04.webp)

左边导航栏导航到 `电子邮件` -> `电子邮件路由`

![](./images/05.webp)

先去设置里面添加记录，直接傻瓜式地点一下就好了

![](./images/06.webp)

![](./images/07.webp)

去添加一个目标地址用于转发，顶上选择 `目标地址`

![](./images/07.webp)

输入一个你自己有的可以正常收件的邮箱，点击 `添加地址`

等待邮件发到填写的邮箱，验证一下邮箱

![](./images/08.webp)

验证完毕后，回到 Cloudflare 里面，设置一下路由规则，里面应该有一个默认的 `全收`

![](./images/09.webp)

直接修改全收规则，操作选 `发送到电子邮件`，然后发到刚刚验证的邮箱就行，然后保存

![](./images/10.webp)

搞定了以后记得打开它，变成活跃就对了

![](./images/11.webp)

# 验证

随便往 `[email protected]` 发一封邮件，看活动日志有没有东西就行

![](./images/12.webp)

# 局限性

这样绑定的邮箱不能发件，只能够收件，而且比较建议用于年抛域名，用在那种需要邮箱但不想暴露自己邮箱的地方就可以了

# 结尾

又水了一篇文章，最近已经在实习了，后面看看要不分享一下实习的事情？

以后应该不会有 CTF 文了，顶多是针对某一题的个人解析，工作了，不打 CTF 了

  [![](./images/13.webp)

  上一篇 游戏折腾记录：在 Mac 和 Linux 玩米游](/posts/play-hoyo-games-on-mac-and-linux)   [![](./images/14.webp)

  下一篇 iPhone 17/iOS 26 初体验](/posts/my-first-experience-on-iphone-and-ios)

## Comments

留下你的见解与看法吧🎉

评论区准备中… 正在加载评论… 评论加载失败，请重试。  重新加载
