---
title: GitHub + PicList + Vercel 免费搭建高速图床，使用 CDN 轻松加速访问！
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/Notes-GitHub-PicList-Vercel
published_at: '2025-02-01'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Cloudflare
- Linux
- MacOS
- Vercel
- Windows
- hexo
- 办公
- 图像处理
- 图像软件
- 图床
- 开源
- 素材资源
summary: GitHub + PicList + Vercel 免费搭建高速图床，使用 CDN 轻松加速访问！在博客中，我偶尔会想分享一些视频资源，但一直没有找到合适的视频图床方案。哔哩哔哩需要审核，而 Cloudflare R2 虽然稳定，但并非所有人都能开通，并且我也不想将视频资源存放在
  R2 上。 此前，我们曾介绍过如何打造...
license: 版权归原作者所有
content_hash: sha256:79b61a67110336c7aefaa67928b69222ab97aaaebba03e7f0186333efc87785a
---

> **原文标题**：GitHub + PicList + Vercel 免费搭建高速图床，使用 CDN 轻松加速访问！
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/Notes-GitHub-PicList-Vercel>
> **发布日期**：2025-02-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在博客中，我偶尔会想分享一些视频资源，但一直没有找到合适的视频图床方案。哔哩哔哩需要审核，而 Cloudflare R2 虽然稳定，但并非所有人都能开通，并且我也不想将视频资源存放在 R2 上。

此前，我们曾介绍过如何打造个人图床：[免费稳定，Cloudflare R2 + PicGo + WebP Cloud，全球畅通无阻！](https://blog.zrf.me/p/Notes-CloudflareR2-PicGo/) 但这次，我们采用更简单的方案——**利用 GitHub 作为存储**。

通常情况下，GitHub 并不会主动审查私有仓库的内容或大小，**只要不影响 GitHub 基础设施或违反服务条款，就不会被干预**。因此，它可以成为一个不错的存储选择。

## 效果浏览

1. 金克斯，图片大小为 **19.7 MB**
   直链：<https://images.aizrf.com/20250202154648625.webp>

   ![金克斯](https://images.aizrf.com/20250202154648625.webp)
2. 柯洁恶搞视频，视频大小为 **22.8 MB**
   直链：<https://images.aizrf.com/20250202072513106.MP4>

[
](https://images.aizrf.com/20250202072513106.MP4)

1. [@兔总裁s](https://space.bilibili.com/15385187) [串门路上偶遇学姐跳舞！](https://www.bilibili.com/video/BV1ixFtefE5j) ，视频大小为 **18.4 MB**
   直链：<https://images.aizrf.com/20250202174408668.mp4>

[
](https://images.aizrf.com/20250202174408668.mp4)

1. IDM 6.42 ，浏览器直接下载可能报毒，压缩包大小为 **23.3 MB**
   直链：<https://images.aizrf.com/20250202175503956.zip>

---

## 事前准备

- 域名（**非必须**，你也可以使用免费域名，或者`Vercel`分配的域名也可以）
- [GitHub](https://github.com/)（**必须**，你需要注册一个GitHub帐号）
- [Vercel](https://vercel.com/)（**必须**，你需要注册一个Vercel帐号，你也可以直接使用`Vercel`分配的域名，当然你也可以使用Cloudflare部署，基本步骤流程一样。）

## 创建Github私库并获取Token

1. 创建一个Github仓库的私库,打开：<https://github.com/new>看图设置，项目名称随你设置，最后点击 **Create repository** 完成创建！

   ![1](./images/01.webp)
2. 获取 **Github Token** 打开：<https://github.com/settings/tokens>，然后点击 **Generate new Token(Classic)** ，把 **repo** 的勾打上，根据自己的需要设定过期时间(我设置的不过期)。然后翻到页面最底部，点击 **Generate Token** 的绿色按钮生成token。

   ![2](./images/02.webp)
3. Token只会显示一次，请复制Token后存到安全的地方，稍后设置软件需要用到，Github的相关设置完成！

   ![3](./images/03.webp)

## Vercel部署

1. 使用Vercel部署 打开：<https://vercel.com/new> 选择你刚创建的私库！

   ![4](./images/04.webp)
2. 直接点击 **Deploy** 部署即可，项目名称随你设置，我就默认了，等待部署完成。

   ![5](./images/05.webp)
3. 给项目设置自定义域名，套上 CDN 加速。这里我就不细说了，不想写过于重复的内容，详细教程参考：<https://blog.zrf.me/p/55/> 其实就是设置个自定义域名，然后 **CNAME** 内容设置为 `vercel.001315.xyz` 。就套上加速了。

   ![6](./images/06.webp)

   ![7](./images/07.webp)
4. 完成上一步操作后你设置的自定义域名，稍后设置软件需要用到，Vercel的相关设置完成！

## Cloudflare部署

- 可选项！！！这两个部署选一个就行，因为Vercel部署有现成的加速方案，我一般偏向使用Vercel进行部署，Cloudflare部署，我是没有什么好的加速方案，所以就不详细演示了。基本同理操作就是没有上方的套 CDN 加速的步骤。

1. 选择你刚创建的私库。

   ![8](./images/08.webp)
2. 保存并部署。

   ![9](./images/09.webp)

## PicList相关设置

1. 下载及详细教程参考：[PicList - 一款高效的云存储和图片托管平台管理工具](https://blog.zrf.me/p/PicList/#%E7%AE%80%E5%8D%95%E5%AE%89%E8%A3%85%E5%92%8C%E4%BD%BF%E7%94%A8%E6%95%99%E7%A8%8B) 如果你之前没用过PicGo，忽视 **2.PicGo 迁移** 步骤，忽视 **3.设置 AWS S3** 步骤。其他都可以按照教程设置一下，设置完成我们看下一步。
2. 好，默认你已经完成上面的相关设置。点击软件界面中的 **图床** → **Gihub** → **设置修改**

   ![10](./images/10.webp)
3. 按照下方图片进行设置，设置完成最后点击确定保存！

   ```
   "图床配置名" = 图床配置名，你自己随意设置
   "设定仓库名" = 格式是username/reponame，你的Github用户名/仓库地址，例如:zrf/images
   "设定分支名" = 分支名，默认是main
   "设定Token" = Github token
   "设定储存路径" = 用于指定图片存储位置，不填写则默认存储在默认位置，自定义存储路径，例如:img/
   "设定自定义域名" = 用于指定图片自定义域名，一般用于CDN加速。自定义域名，注意要加http://或者https://，域名最后面的/不要加
   ```

   ![11](./images/11.webp)
4. 软件首页 **上传区** 切换使用你的Github图床，也可在 **图床** → **Gihub** → **设置为默认图床**

   ![12](./images/12.webp)
5. 你可以使用 **PicList** 上传图片视频以及压缩包等，Github 支持很多上传格式，到此就完成了图床的所有设置！

   ![13](./images/13.webp)

## 博主总结

选择 Vercel （或 Cloudflare） 进行项目部署并配置自定义域名，实现 CDN 加速，该方案不仅满足了图片、视频和压缩包等多种格式的云存储需求，同时也提高了资源加载速度和使用体验，是面向开发者和站长的实用教程。通过本教程，用户将能够高效构建一个具备完整图床服务的云存储平台，有效提升项目部署和内容分发的效率。

---

## 相关链接

> Vercel托管站点提速小技巧 :<https://blog.zrf.me/p/55>

> PicList - 一款高效的云存储和图片托管平台管理工具 :<https://blog.zrf.me/p/PicList>

> 打造个人图床神器：免费稳定，Cloudflare R2 + PicGo + WebP Cloud，全球畅通无阻！ :<https://blog.zrf.me/p/Notes-CloudflareR2-PicGo>

> Fscarmen佬 图床方案 佬的视频我看着想睡觉一直没真正看完过 :<https://www.youtube.com/@fscarmen>
