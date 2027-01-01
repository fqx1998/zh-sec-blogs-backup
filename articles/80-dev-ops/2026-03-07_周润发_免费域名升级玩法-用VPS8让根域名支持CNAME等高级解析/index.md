---
title: 免费域名升级玩法：用VPS8让根域名支持CNAME等高级解析
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/VPS8-Domains
published_at: '2026-03-07'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- CDN
- Cloudflare
- DNS
- 免费域名
- 域名托管
- 域名注册
- 白嫖域名
- 资源分享
- 部署教程
summary: 简单介绍之前我发过一篇最新免费域名资源汇总：实测免费渠道与超值付费方案。里面汇总了超多免费域名，而域名的使用来说，大多数免费域名平台都只能用「A记录」指向IP，像CNAME、MX、NS这些高级记录类型基本都不支持（当然能托管到Cloudflare的除外）。比如
  IDC.LC、9v4.net、Loc.cc 这些服务，大家...
license: 版权归原作者所有
content_hash: sha256:dc9cbba39790ab462d770c71e90969a374b64608064f6799f9edad1ec0ed30d0
---

> **原文标题**：免费域名升级玩法：用VPS8让根域名支持CNAME等高级解析
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/VPS8-Domains>
> **发布日期**：2026-03-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 简单介绍

之前我发过一篇[最新免费域名资源汇总：实测免费渠道与超值付费方案](https://blog.zrf.me/p/Free-Domains/)。里面汇总了超多免费域名，而域名的使用来说，大多数免费域名平台都只能用「A记录」指向IP，像CNAME、MX、NS这些高级记录类型基本都不支持（当然能托管到Cloudflare的除外）。比如 IDC.LC、9v4.net、Loc.cc 这些服务，大家用过就知道，功能很有限。

这次我来简单聊聊怎么用 VPS8（vps8.zz.cd）这个自带PowerDNS管理的免费域名平台，让你的免费域名也能用上专业DNS托管功能。

不同于那些免费域名平台，VPS8 解决了免费域名平台解析弱的痛点，VPS8 允许你直接配置 **“根域名 CNAME”** ，这对想要绑定 Vercel、GitHub Pages 或者 Cloudflare Pages 的小伙伴来说简直是刚需！

## 第一步：注册VPS8账号

1. 先打开这个链接：<https://vps8.zz.cd/signup> ，注册一个自己的账号。

   ![这是VPS8的注册页面，填好信息就能注册。](./images/01.webp)
2. 注册完之后，回到首页，点击订阅，选择DNS服务。

   ![这里是订阅DNS服务的界面，选DNS就行。](./images/02.webp)
3. 在页面上方输入框里填你的域名，然后去你的域名注册商那里，把域名服务器（NS）改成下面这两个：
   `ns1.vps8.zz.cd`
   `ns2.vps8.zz.cd`

   ![在这里输入你的域名，准备修改NS记录。](./images/03.webp)

## 第二步：修改域名名称服务器

- 我这里使用 IDC.LC 家的 nn.kg 后缀的免费域名为例子。

1. 登录你的域名注册平台，把NS服务器地址改成刚才那两个，然后点更新保存。

   ![域名平台修改NS服务器的操作界面。](./images/04.webp)

## 第三步：在Cloudflare绑定域名

1. 登录Cloudflare，来到你需要绑定域名的项目，添加你的域名，选择“自定义域名”设置。

   ![Cloudflare添加自定义域名的界面。](./images/05.webp)
2. 输入你的域名地址，然后点击继续。

   ![输入域名后，Cloudflare会让你继续下一步。](./images/06.webp)
3. 选择“我的DNS提供商”，意思是你继续用当前的DNS服务商。接下来设置CNAME记录，把你的域名指向Cloudflare，开始配置。

   ![这里是设置CNAME记录的界面。](./images/07.webp)
4. 复制Cloudflare给你的记录值，比如我的是`zrfweb.pages.dev`，你会拿到属于你自己的。

   ![复制你自己的CNAME记录值。](./images/08.webp)
5. 回到VPS8平台，添加解析记录，名称填@，意思是根域名。

   ![VPS8平台添加解析记录的界面，名称用@代表根域名。](./images/09.webp)
6. 等几分钟，你就可以看到域名设置完成，绑定成功，显示活动状态。

   ![域名绑定完成](./images/10.webp)
