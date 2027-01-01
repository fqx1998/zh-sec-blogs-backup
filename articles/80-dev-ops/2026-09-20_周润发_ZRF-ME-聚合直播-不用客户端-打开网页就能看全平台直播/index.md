---
title: ZRF.ME 聚合直播：不用客户端，打开网页就能看全平台直播
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/zrfme-live
published_at: '2026-09-20'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Cloudflare
- 在线工具
- 日常
- 直播平台
- 软件
- 闲聊
summary: ZRF.ME 聚合直播：不用客户端，打开网页就能看全平台直播之前一直在用 lemon-live，后来它不能用了，找了一圈也没找到特别顺手的替代品，索性就自己做了这个网页直播聚合站。 客户端和 PC 端其实都有不少现成开源项目，也支持这些平台。但我不想为了看一个直播，把各种客户端、软件一个个装上去，只想用网页版，打开浏览...
license: 版权归原作者所有
content_hash: sha256:94f1e003c62e23726c9fd9260a842e8dff34de56245eb87831b699313e50fa56
---

> **原文标题**：ZRF.ME 聚合直播：不用客户端，打开网页就能看全平台直播
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/zrfme-live>
> **发布日期**：2026-09-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

之前一直在用 lemon-live，后来它不能用了，找了一圈也没找到特别顺手的替代品，索性就自己做了这个网页直播聚合站。

客户端和 PC 端其实都有不少现成开源项目，也支持这些平台。但我不想为了看一个直播，把各种客户端、软件一个个装上去，只想用网页版，打开浏览器就能看，点开即用最省事。这也是我做这个网页版的主要原因。

其实我要的很简单，就是安安静静看个直播，弹幕也不想发。去虎牙这些平台看的时候，中间是播放器，周围全是礼物、广告和各种活动，整个屏幕几乎没有清净的地方。这个站主要就是把这些东西省掉，页面简单一点，打开就能看。

现在支持虎牙、斗鱼、哔哩哔哩、抖音、快手、网易CC、SOOP 和 YY。电脑、平板、手机打开浏览器就能看，不用装客户端，也不用注册登录。平台、分区、搜索、关注、清晰度切换和弹幕这些功能都有，不过各个平台的接口不太一样，具体支持情况后面会整理。

## 在线体验

- Cloudflare：[https://live.zrfme.com](https://live.zrfme.com/)
- EdgeOne：[https://live.zrfme.net](https://live.zrfme.net/)
- Netlify：[https://live.itzrf.com](https://live.itzrf.com/)
- Vercel：[https://live.zrfme.de](https://live.zrfme.de/)

几个地址分别部署在不同平台，某一家出故障时换另一条即可。

前端用的是 Vue 3、Vite 和 UnoCSS，播放主要靠 `hls.js` 和 `mpegts.js`。

GitHub 上的地址只是项目展示：<https://github.com/shaoyouvip/zrfme-live>。

## 界面预览

首页：

![首页](./images/01.webp)

直播播放：

![直播播放](./images/02.webp)

分区：

![分区](./images/03.webp)

关注：

![关注](./images/04.webp)

我的：

![我的](./images/05.webp)

## 平台支持

| 平台 | 直播 | 分区 | 搜索 | 弹幕 |
| --- | --- | --- | --- | --- |
| 虎牙直播 | 支持 | 支持 | 支持 | 支持 |
| 斗鱼直播 | 支持 | 支持 | 支持 | 支持 |
| 哔哩哔哩直播 | 支持 | 支持 | 支持 | 支持 |
| 抖音直播 | 支持 | 支持 | 直播间 ID / URL | 支持 |
| 快手直播 | 支持 | 支持 | 不支持 | 支持 |
| 网易CC直播 | 支持 | 支持 | 支持 | 不支持 |
| SOOP直播 | 支持 | 支持 | 支持 | 支持 |
| YY直播 | 支持 | 支持 | 支持 | 支持 |

关注列表默认保存在浏览器本地，不需要注册账号。支持 JSON 导入 / 导出；也可以在「我的」页面配置 WebDAV，把关注数据备份到自己的网盘，换设备时从云端合并回来。WebDAV 地址仅支持 HTTPS，备份文件固定为 `follows.json`。

一开始就是想先把播放做稳定，后面才慢慢补上分区、搜索、关注和弹幕。没有做账号系统，主要是想让整个站干净一点，也不想在后端存用户的账号密码。关注数据本来就不复杂，直接接自己的 WebDAV 就够了，账号密码也只是用来保存这份数据。这样一来，我不用考虑怎么保存用户的关注数据，后续部署、存储和维护也能简单很多。

## 云端备份（推荐）

关注列表支持 WebDAV 备份，在站点的「我的」页面里填好地址、账号和密码就能用。下面推荐的 pCloud 和 InfiniCLOUD 都支持 WebDAV，哪个注册方便就用哪个。

### pCloud

pCloud 新用户同意把数据存在欧盟服务器后，可以拿到 20GB 永久免费空间，不是限时试用，支持 WebDAV，用来备份关注列表足够了。

注册时注意这几步：

1. 打开活动链接，用 Google、Apple ID 或普通邮箱注册。
2. 设置密码时确认数据区域，一定要选「欧盟」，并同意相关条款。
3. 注册完成后，20GB 空间会直接到账。

[pCloud 活动直达](https://landing.pcloud.com/zh/european-cloud-storage)

### InfiniCLOUD

1. InfiniCLOUD 是日本的云存储服务，支持 WebDAV，只需邮箱即可注册免费 20GB；填写推荐码后总计 25GB。我当时领到的空间更多一些，只用来存关注列表根本用不完。
2. 你在 [InfiniCLOUD-点击前往](https://infini-cloud.net/en/) 注册后，在 [My Page-点击前往](https://infini-cloud.net/en/modules/mypage/usage/) 里输入邀请码 `DYZYJ`，就能额外获得 5GB 永久免费空间。

![InfiniCLOUD](./images/06.webp)

## 配置 WebDAV

在项目的「我的」页面添加 WebDAV，按自己选择的平台填写：

- pCloud
  - WebDAV 服务地址：`https://ewebdav.pcloud.com`
  - WebDAV 用户名：你的 pCloud 账号
  - WebDAV 密码：你的 pCloud 登录密码
- InfiniCLOUD
  - WebDAV 服务地址：`https://miya.teracloud.jp/dav`
  - WebDAV 用户名：你的 InfiniCLOUD 账号
  - WebDAV 密码：你的 InfiniCLOUD 应用密码，不是登录密码

保存后测试一次备份，能正常同步即可。

## 致谢

这个项目参考了不少现成的开源项目：

- [lemon-live](https://github.com/lemonfog/lemon-live)：最早使用的聚合直播项目
- [pure_live](https://github.com/liuchuancong/pure_live)：平台接入和播放器部分参考
- [Simple Live](https://github.com/xiaoyaocz/dart_simple_live)：站点接口抓取思路参考
- [douyinLive](https://github.com/jwwsjlm/douyinLive) / [douyinlive-proto](https://github.com/jwwsjlm/douyinlive-proto)：抖音弹幕接入参考
- [hls.js](https://github.com/video-dev/hls.js)：HLS 播放内核
- [mpegts.js](https://github.com/xqq/mpegts.js)：FLV 播放内核

服务器由 [YXVM](https://yxvm.com/) 赞助，也一并感谢。

项目目前还处于测试状态，发出来主要是想让大家先体验一下。它本来只是准备给我自己用的，不过现在大体上已经定型，不会再有大的变化，后面主要就是修修 bug。
