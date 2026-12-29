---
title: 腾讯云 Webify 轻体验
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/5134cc9f
published_at: '2021-09-17'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Hexo
- 腾讯云
- Webify
- 枋柚梓
- Inkss
- 技术博客
- 智能家居
summary: 本文分享腾讯云 Webify 的轻体验，介绍其作为静态博客托管新选择的特点，包括对 Hexo 的支持、境内托管优势、自动部署（CI）功能及与其他托管方式的对比，提及个人站点扶持计划及使用要点。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:3fe114c80ae392c0a4481521fd271015ca68b4bf31cdf8e265f21117496baacb
---

> **原文标题**：腾讯云 Webify 轻体验
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/5134cc9f>
> **发布日期**：2021-09-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前些日子收到了一封腾讯云的站内信『Webify 个人网站扶持计划：免费托管你的网站』，秉着体验的态度测试了下，一句话概括如下：

> 博客托管的新选择，稳定可靠的境内托管方式。

## 一、Webify

对于 Hexo 这类静态博客来说，主观上体验类似于腾讯云的已有功能：位于 **云开发** 下的 **Web 应用托管**，Webify 则是对按量付费的免费扶持[[1]](#fn1)。关系类似于又拍云 CDN 和它的又拍云联盟计划，核心都需要在站点中添加指向到对方地址的链接，利用优惠券减免支出。*俗称白嫖！*

于用户来说，Webify 实现了从网站托管到 CDN 加速的整个流程，你只需要提供一个原始文件仓库，一个域名（*可选*）以及一份证书[[2]](#fn2)便完成了站点的建立，整个流程简洁、快速、优雅。此外从官方文档中也表示，未来其也拥有支持动态服务的可能，不局限于纯静态网站。

### With Hexo

我们先不关注那些令人眼花缭绕的模板，就简单的说说对于 Hexo，Webify 有那些优点。

如果你需要部署博客供其他人访问，直觉上你可以选择 Github Page，进一步还可以使用 Vercel。但若是博客的目标人群为中文用户，它们的境内访问体验可能不那么理想/稳定；如果是选择使用境内资源进行托管，对标 Github Page 服务的是 Gitee Pages，但是根据朋友们的反馈，Gitee 由于某些原因总归是不那么方便。而另一个选择是部署到对象存储，以腾讯云举例，在 COS 发展的初期，其为用户提供了一定的免费额度，这些额度足够支撑小型博客的运行了，但是好巧不巧的是：目前这个免费额度对于新用户来说只有六个月 。

所以，对于没有免费 COS 额度的用户来说，**既想使用境内的 CDN 资源加速访问又不想付费** 的话，Webify 是境内访问下对 COS 部署方案的完美替代。

### Other

然而，事实上，Webify 目前只有上海节点，所以自定义域名这块你还是需要备案，心理有芥蒂的小伙伴们这个还真是没辙，不过若是不在乎这点，那它还是蛮优秀的，流程简单、易上手。

## 二、CI

CI，Webify 具有自动部署的能力，类似于 Github Action，不过目前自定义的程度不高。

具体来说，你拥有两种选择，一是使用 Webify 进行博客部署，新建应用时导入的仓库为 **博客源码仓库**，框架预设选择 **Hexo**；另一种则是不使用 Webify 的自动部署，保持原先 deploy 到 Github 仓库的方式，此时新建应用导入的则是你 **网站源码仓库**，框架预设选择 **纯静态页面** 即可。

其实按照提示 Hexo 模板只是执行了 `npx hexo generate` 命令，有些时候可能不够用，你可以在 `package.json` 中添加自定义 `scripts` 命令，举个栗子：`"rebuild": "hexo clean && hexo g && && gulp"`，如此调用命令修改为 `npm run rebuild` 也不是说不行。

## 三、More

本站目前已经迁移到腾讯云 Webify 中，欢迎交流，以及这里是一些额外的信息：

[![link-card](./images/01.webp)

云开发 Webify 官网

https://webify.cloudbase.net](/link.html?target=https://webify.cloudbase.net/)

[![link-card](./images/01.webp)

Webify 个人站点扶持计划

https://cloud.tencent.com](/link.html?target=https://cloud.tencent.com/developer/article/1871549)

---

1. 以代金券的形式展开：一张面值 300.00 元为期 60 个月的云开发无门槛券。 [↩︎](#fnref1)
2. 按照其微信公众号说明：Webify 计划提供免费的 DV 型证书，并提供自动续期功能。 [↩︎](#fnref2)
