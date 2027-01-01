---
title: B站视频下载全攻略 - 第三方工具推荐(PC/浏览器插件) - 哔哩哔哩(Bilibili)教程
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/bilibili-download
published_at: '2025-02-03'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Linux
- MacOS
- Windows
- bilibili
- chrome
- 下载工具
- 开源
- 影音视听
- 浏览器插件
- 破解
- 素材资源
- 软件
summary: B站视频下载全攻略 - 第三方工具推荐(PC/浏览器插件)今天给大家介绍两款，B站视频下载的第三方工具 Bili23-Downloader （PC端跨平台工具）和 bilibili哔哩哔哩下载助手 （浏览器插件） Bili23-Downloader：跨平台的
  B 站视频下载工具，支持 Windows、Linux、mac...
license: 版权归原作者所有
content_hash: sha256:b952ab4a7602d3fa032443acbaefe491e580864cb9d22450e271403645f2e1db
---

> **原文标题**：B站视频下载全攻略 - 第三方工具推荐(PC/浏览器插件) - 哔哩哔哩(Bilibili)教程
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/bilibili-download>
> **发布日期**：2025-02-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# B站视频下载全攻略 - 第三方工具推荐(PC/浏览器插件)

今天给大家介绍两款，B站视频下载的第三方工具 **Bili23-Downloader** （PC端跨平台工具）和 **bilibili哔哩哔哩下载助手** （浏览器插件）

**Bili23-Downloader**：跨平台的 B 站视频下载工具，支持 Windows、Linux、macOS 三平台，下载 B 站视频/番剧/电影/纪录片 等资源，程序支持多线程下载（最多 8 线程）、并行下载（上限为 8 个，支持动态调整）、断点续传、下载限速、出错重试等功能。

**bilibili哔哩哔哩下载助手**：帮你下载版权受限（能看不能缓存）的 番剧 电影 影视 电视剧 等 视频。

---

## Bili23-Downloader（PC）

### 应用特点

- 支持输入的 URL 链接的格式

| 类型 | 支持的功能 | 示例 |
| --- | --- | --- |
| **用户投稿视频**（含分P，合集视频） | 解析下载 | <https://www.bilibili.com/video/BV1t94y1C7fp> |
| **剧集**（含番剧、电影、纪录片、国创、电视剧、综艺） | 解析下载 | <https://www.bilibili.com/bangumi/play/ss45574> |
| **课程** | 解析下载 | <https://www.bilibili.com/cheese/play/ep69165> |
| **直播** | m3u8直链解析、录制 | <https://live.bilibili.com/1> |
| **b23.tv 短链接** | 解析下载 | <https://b23.tv/BV1UG411f7K1> |
| **活动页链接** | 解析下载 | <https://www.bilibili.com/blackboard/topic/activity-jjR1nNRUF.html> |
| 注意：本程序不提供付费视频解析服务，若您需要下载大会员专享内容，请登录大会员账号。程序支持扫码登录、账号密码*登录和验证码登录三种方式。 |  |  |

- 支持下载的弹幕 & 字幕 & 封面格式

| 类型 | 支持下载的格式 | 备注 |
| --- | --- | --- |
| **弹幕** | `xml`, `protobuf` | / |
| **字幕** | `srt`, `txt`, `json` | 需要登录才可下载 |
| **封面** | `jpg` | / |

- 支持下载的清晰度

| 类型 | 说明 |
| --- | --- |
| **超高清 8K** | 自行登录大会员账号使用 |
| **杜比视界** | 自行登录大会员账号使用 |
| **真彩 HDR** | 自行登录大会员账号使用 |
| **超清 4K** | 自行登录大会员账号使用 |
| **高清 1080P60** | 即 1080P 60帧 |
| **高清 1080P+** | 即 1080P 高码率 |
| **智能修复** | 部分年代久远的剧集支持 |
| **高清 1080P** | / |
| **高清 720P** | / |
| **清晰 480P** | / |
| **流畅 360P** | / |
| 可在设置中更改默认下载清晰度为 **自动** 程序将自动获取每个视频的最高可用清晰度，避免多个视频最高清晰度不统一，无法同时下载最高清晰度的情况。 |  |

### 安装与使用

1. 打开 [Github-Bili23-Downloader](https://github.com/ScottSloan/Bili23-Downloader/releases/) 下载应用程序（给开发者顺便点个 **Star** ），解压后运行 **GUI.exe** （注意：管理员身份运行本程序，若仍无法运行，请尝试修复 C++ 运行库。）

   ![1](./images/01.webp)
2. 由于 **B站** 限制，未登录状态下无法下载高清晰度视频，建议您登录后使用本程序。

   ![2](./images/02.webp)
3. 推荐这款软件最重要的原因就是 **视频合集下载** 与 **多线程下载** 我们接下来演示一下这两个功能。

**视频合集下载**

1. ：我们找[自说自话的总裁](https://space.bilibili.com/385805493)的视频合集[总裁聊聊](https://www.bilibili.com/video/BV1zr4y1o7q4)进行演示，直接复制视频链接。

   ![视频合集下载1](./images/03.webp)
2. 将视频链接粘贴到地址栏中，点击 **Get** 按钮开始解析视频链接，可在设置中更改默认下载清晰度为 **自动**，程序将自动获取每个视频的最高可用清晰度，避免多个视频最高清晰度不统一，无法同时下载最高清晰度的情况。（部分视频类型可直接输入编号：视频 av、BV 号 剧集 ep、md、ss 号）

   ![视频合集下载2](./images/04.webp)
3. 可以看到速度还是不错的，但是总裁的视频不是4K或8K,只为测试 **视频合集下载** 功能。

   ![视频合集下载3](./images/05.webp)

**多线程下载**

1. 我们在软件界面 **工具** → **设置** → **下载** → **多线程数** 调至最高 8

   ![多线程下载1](./images/06.webp)
2. 换个8K视频测试，可以看到我的清晰度选择的 **自动** 下载时是给我按照最高清晰度进行下载的。

   ![多线程下载2](./images/07.webp)
3. 测试下载速度，最快跑到 **60 MB/s** 左右，均值在 **55 MB/s** 左右，超级快呢，当然下载速度是根据你的网络带宽而定。

   ![多线程下载3](./images/08.webp)

**到此，这款软件介绍完毕，其他更多使用功能，请自行探索！**

---

## 哔哩哔哩下载助手（浏览器插件）

- 开发者公告： **注意：收到B站律师函了，近期将会从各商店下架，已经安装的大家应该是可以继续使用的。**
- 开发者既然这么说了，那我不得不保存一下。Github私库部署教程参考：[GitHub + PicList + Vercel 免费搭建高速图床，使用 CDN 轻松加速访问！](https://blog.zrf.me/p/Notes-GitHub-PicList-Vercel/)

### 安装与使用

1. 打开下方地址，根据你使用的浏览器选择，如 **Chrome 内核** 的浏览器基本都可以使用 **Google Chrome** 的安装，都没有选择 **crx文件** 手动安装。(目前最新版3.0.2)

   > - [Google Chrome 扩展商店安装](https://chromewebstore.google.com/detail/bfcbfobhcjbkilcbehlnlchiinokiijp)
   > - [Microsoft Edge 扩展商店安装](https://microsoftedge.microsoft.com/addons/detail/cagicamgdlbdmonbclkpgiabbldodgae)
   > - [Github博主私库-下载crx文件](https://images.aizrf.com/bilibili-helper-3.0.2.crx)
2. 打开B站视频的播放页面，正常可以看到右下角有一个按钮 **打开B站下载助手** ， 右侧点击 **收起** 可以把助手缩小成一个按钮（页面右下角处），下载过程中也可以点 **收起** ，我们在播放器中切换 **视频清晰度** ，下方解析的下载地址也会随着解析。

   ![哔哩哔哩下载助手1](./images/09.webp)

- 其中下载模式又分为 **高级模式** 与 **兼容模式** 两种！

**高级模式**

1. **合并下载** ：支持自动重命名（给你重命名为视频资源的标题）和自动合并分段（一般下载视频分为 **音频** 与 **画面** 两个资源或视频分为很多段，帮你自动合并在一起。）一般常用到此功能。

   ![高级模式1](./images/10.webp)
2. 关闭 **合并下载** ：有些使用者，可能会使用到我只要音频或视频，自己去剪辑一些内容，就可单独选择一个资源去下载！

   ![高级模式2](./images/11.webp)

**兼容模式**

1. 兼容模式直接使用浏览器的默认下载（主要是可以调用多线程下载工具），资源占用很小，但不支持自动重命名和合并下载。必须右键另存为方式下载。

   ![兼容模式1](./images/12.webp)
2. 浏览器默认的下载速度肯定没多线程下载工具的快！

   ![兼容模式2](./images/13.webp)
3. 使用[文件蜈蚣](https://blog.zrf.me/p/FileCentipede/) ，等截图素材马上都快下完了，峰值在 **120 MB/s** 左右，均值在 **90 MB/s** 左右，哥们快不快就完事了。

   ![兼容模式3](./images/14.webp)
4. 使用[IDM](https://blog.zrf.me/p/IDM-Crack/) , 右键选择 **使用IDM下载** ，峰值一闪而过没截图到，峰值在 **100 MB/s** 左右，均值在 **80 MB/s** 左右

   ![兼容模式4](./images/15.webp)

**到此，这款浏览器插件介绍完毕，其他更多使用功能，请自行探索！**

---

## 博主总结

下载工具对比

| 特性 | **Bili23-Downloader** | **哔哩下载助手插件** |
| --- | --- | --- |
| **跨平台兼容性** | ✅ Windows/Linux/macOS | ❌ 仅限浏览器插件 |
| **功能全面性** | ✅ 支持直播录制、分P解析、高弹幕字幕格式 | ❌ 仅提供基本下载 |
| **下载速度** | ✅ 多线程（最高8线程），最高60MB/s | ✅ 依赖外部工具（IDM等）提升速度 |
| **使用便捷性** | ❌ 需安装、配置 | ✅ 浏览器内一键解析 |
| **合并下载** | ✅ 自动合并音视频 | ✅ 提供合并模式 |
| **版权受限资源下载** | ❌ 需自行解决 | ❌ 需自行解决 |
| **清晰度限制** | ✅ 最高支持 8K（视账号权限） | ✅ 最高支持 8K（视账号权限） |
| **稳定性** | ✅ 受B站策略影响较小 | ❌ 可能因B站封锁失效 |
| **法律风险** | ✅ 开源项目，风险较低 | ❌ 插件作者已收到B站律师函 |
| **适用人群** | 适合开发者、大量下载需求者 | 适合普通用户、单次快速下载 |
| **未来建议** | 优先选择开源项目，关注更新 | 备份安装文件，防止插件下架 |

---

## 相关链接

> Github-Bili23-Downloader:<https://github.com/ScottSloan/Bili23-Downloader/releases/>

> 哔哩下载助手插件:<https://chromewebstore.google.com/detail/bfcbfobhcjbkilcbehlnlchiinokiijp>

> 文件蜈蚣:<https://blog.zrf.me/p/FileCentipede/>

> IDM:<https://blog.zrf.me/p/IDM-Crack/>

> GitHub + PicList + Vercel 免费搭建高速图床，使用 CDN 轻松加速访问！:<https://blog.zrf.me/p/Notes-GitHub-PicList-Vercel/>
