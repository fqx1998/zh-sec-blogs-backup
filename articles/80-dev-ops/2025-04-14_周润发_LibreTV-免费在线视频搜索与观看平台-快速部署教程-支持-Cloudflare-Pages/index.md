---
title: LibreTV 免费在线视频搜索与观看平台 快速部署教程（支持 Cloudflare Pages）
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/LibreTV
published_at: '2025-04-14'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Cloudflare
- GitHub
- Vercel
- 在线工具
- 开源
- 影音视听
- 腾讯视频
- 视频聚合
- 部署教程
summary: LibreTV之前用 serv00 部署的影视站挂掉了，正好在群里看到有大佬部署了这个项目，我找了一下，发现它完全可以代替之前那套方案，而且部署基本都是一键完成，非常简单。 LibreTV 是一个开源的免费视频搜索与聚合平台，支持在线观看并自动跳转至资源站点。它无需数据库、无需后端即可部署，支持多平台和多语言，尤其适合...
license: 版权归原作者所有
content_hash: sha256:0925b7c885c4fbeb88b6fb9da07b4453b695f287c96049343b8620d6578891fe
---

> **原文标题**：LibreTV 免费在线视频搜索与观看平台 快速部署教程（支持 Cloudflare Pages）
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/LibreTV>
> **发布日期**：2025-04-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# LibreTV

之前用 serv00 部署的影视站挂掉了，正好在群里看到有大佬部署了这个项目，我找了一下，发现它完全可以代替之前那套方案，而且部署基本都是一键完成，非常简单。

LibreTV 是一个开源的免费视频搜索与聚合平台，支持在线观看并自动跳转至资源站点。它无需数据库、无需后端即可部署，支持多平台和多语言，尤其适合想快速搭建一个免费影视平台的朋友。

## LibreTV 应用特点

- **聚合搜索**：整合多个资源站点，快速搜索影视资源。
- **多语言支持**：内置多国语言，默认支持中文。
- **静态部署**：无后端需求，可部署在 GitHub Pages / Cloudflare Pages。
- **响应式设计**：适配 PC 与移动端，体验流畅。
- **插件机制**：支持添加自定义资源站点插件。
- **快速配置**：配置简单，支持自定义默认语言、默认站点等。

演示地址：

- 影视站（本项目）：[https://ys.zrfme.com](https://ys.zrfme.com/)
- 聚合直播：[https://live.zrfme.com](https://live.zrfme.com/)

影视站体验账号的账号密码都是 zrfme，建议自己注册账号，独享自己的观影记录。另外我最近还做了一个 **ZRF.ME 聚合直播**，打开网页就能看各大平台直播，文章后面会单独介绍。

界面预览：

![LibreTV 首页截图](./images/01.webp)

![LibreTV 搜索截图](./images/02.webp)

## LibreTV 部署前准备

开搞之前，先准备好下面这些东西：

1. **一个 GitHub 账号**
   - 用来 Fork LibreTV 项目源码。
2. **一个部署平台账号**
   - Cloudflare 或 Vercel 都可以，二选一即可，下面两种方式我都会讲。
   - 建议准备一个已经托管到 Cloudflare 的域名，方便后续绑定自定义域名和加速。

## 第一步：Fork 项目

首先打开 LibreTV 项目地址：

<https://github.com/bestZwei/LibreTV>

来到项目页面后，可以先给项目点个 **Star**，然后点击右上角 **Fork**，把项目复制到你自己的 GitHub 账号下面。

![GitHub 项目 Fork 示例](./images/03.webp)

![GitHub 项目 Fork 完成示例](./images/04.webp)

## 第二步：部署项目

LibreTV 是纯静态项目，无需构建，可以部署在 Cloudflare Pages 或 Vercel 上。下面两种方式二选一即可。

### 方式一：使用 Cloudflare Pages 部署

1. 打开 [Cloudflare Pages 控制台](https://dash.cloudflare.com/)，选择 **Pages**，点击 **连接到 Git**。

![Cloudflare Pages 控制台界面](./images/05.webp)

2. 选择你刚刚 Fork 的仓库 `LibreTV`，点击 **开始设置**。

![选择 Fork 的 LibreTV 仓库](./images/06.webp)

3. 填写部署信息：

```txt
项目名称：可自定义（如 libretv）
构建命令：留空（无需构建）
输出目录：留空（默认为根目录）
```

![Cloudflare Pages 构建设置](./images/07.webp)

确认后保存并部署即可。

### 方式二：使用 Vercel 部署

1. 打开 [New Project](https://vercel.com/new)，选择你刚刚 Fork 的仓库 `LibreTV`，点击 **Import**，再点击 **Deploy**，等待部署完成即可。

![Vercel 新建项目界面](./images/08.webp)

![Vercel 部署完成界面](./images/09.webp)

2. 给项目设置自定义域名，套上 CDN 加速。详细教程可以参考：<https://blog.zrf.me/p/55/>。其实就是设置一个自定义域名，然后把 **CNAME** 内容设置为 `vercel.001315.xyz`，就套上加速了。
3. 设置访问密码。进入 Vercel：

```txt
Dashboard -> 你的项目 -> Settings -> Environment Variables
```

添加变量，**KEY** 为 `PASSWORD`，**VALUE** 为你想设置的访问密码（例如 `aizrf`）。

![设置 Vercel 访问密码](./images/10.webp)

## 第三步：自定义配置

### 豆瓣热门推荐

在右上角的 **设置 -> 内容推荐** 中打开即可。

![豆瓣热门推荐](./images/11.webp)

### 密码保护

要为你的 LibreTV 实例添加密码保护，只需在部署平台设置环境变量：

```txt
环境变量名：PASSWORD
值：你想设置的密码
```

各平台设置入口：

- **Cloudflare Pages**：`Dashboard -> 你的项目 -> 设置 -> 环境变量`
- **Vercel**：`Dashboard -> 你的项目 -> Settings -> Environment Variables`
- **Netlify**：`Dashboard -> 你的项目 -> Site settings -> Build & deploy -> Environment`
- **Docker**：启动参数添加 `-e PASSWORD=你的密码`

### 项目配置文件

项目主要配置在 `js/config.js` 文件中，你可以修改以下内容：

- **PROXY_URL**：修改为你自己的代理服务地址。
- **API_SITES**：添加或修改视频源 API 接口。
- **SITE_CONFIG**：更改站点名称、描述等基本信息。
- **PLAYER_CONFIG**：调整播放器参数，如自动播放、广告过滤等。
- **HIDE_BUILTIN_ADULT_APIS**：控制是否隐藏内置的采集站 API，默认值为 `true`。设置为 `true` 时，内置的某些敏感 API 将不会在设置面板中显示，可根据实际需要修改。

> 注意：若使用 Docker 部署，可进入容器，在 `/usr/share/nginx/html/js` 内修改相关配置。

## 顺带一提：ZRF.ME 聚合直播

除了上面这个影视站，我最近还做了一个 **ZRF.ME 聚合直播**：打开网页就能看直播，不用装客户端，也不用注册登录。

- 在线体验：[https://live.zrfme.com](https://live.zrfme.com/)

目前支持虎牙、斗鱼、哔哩哔哩、抖音、快手、网易CC、SOOP、YY 等平台，平台切换、分区、搜索、关注、清晰度切换和弹幕这些常用功能都有。之所以做它，主要是想要一个干净的观看页面，把礼物、广告和各种活动都省掉，打开就能看。关注列表默认保存在浏览器本地，也支持 WebDAV 备份，换设备后再合并回来。

想了解更多可以看这篇：[ZRF.ME 聚合直播：不用客户端，打开网页就能看全平台直播](https://blog.zrf.me/p/zrfme-live/)。

## 特别致谢

特别感谢 [YxVM](https://d.zrf.me/yxvm) 提供服务器赞助，让项目能够稳定运行，为大家带来更好的体验！

## 完结撒花

到这里，一个属于你自己的 LibreTV 免费影视站就部署完成了。整个流程回顾一下就是：Fork 项目、连接 Cloudflare Pages 或 Vercel、留空构建配置直接部署、按需设置访问密码和自定义配置。

如果你也部署成功了，欢迎顺手给项目点个 Star。相关链接都放在下面：

- 影视站（本项目）：[https://ys.zrfme.com](https://ys.zrfme.com/)
- 聚合直播：[https://live.zrfme.com](https://live.zrfme.com/)
- Vercel 托管站点提速小技巧：<https://blog.zrf.me/p/55/>
- GitHub LibreTV：<https://github.com/bestZwei/LibreTV>
