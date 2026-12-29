---
title: 使用 R820T2 电视棒监测空中飞机
author: imlonghao
blog_name: imlonghao
blog_url: https://imlonghao.com/
source_url: https://imlonghao.com/12.html
published_at: '2017-06-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 下载完上述文件后，我们需要先运行安装 VirtualRadarSetup.exe，安装需要.net 3.5 环境，建议你自己去其他地方下载，不然如果使用微软的服务器是很慢的
license: 版权归原作者所有
content_hash: sha256:190b131f5f547357d7702e4ced3dc8e8776a68d4ce8e1fcfe6e574761f8dff64
---

> **原文标题**：使用 R820T2 电视棒监测空中飞机
> **作者 / 博客**：imlonghao（[imlonghao](https://imlonghao.com/)）
> **原文链接**：<https://imlonghao.com/12.html>
> **发布日期**：2017-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 背景

[使用 R820T2 电视棒收听 FM 广播](https://imlonghao.com/11.html)

## 准备

您可能需要下载下面所列的文件，

- [rtl1090](https://copy.com/auhMiTrJtkmix7XH?download=1)
- [VirtualRadarSetup](https://copy.com/4aYc3EbJqzCvTSfw?download=1)
- [DatabaseWriterPluginSetup](https://copy.com/ftAoXOi7dXl2N3mq?download=1)

(链接可能已经失效)

### 安装

下载完上述文件后，我们需要先运行安装 `VirtualRadarSetup.exe` ，安装需要 `.net 3.5` 环境，建议你自己去其他地方下载，不然如果使用微软的服务器是很慢的。

VirtualRadar 的安装十分简单，你需要注意的地方就是安装的端口，你可以设置 `8000` 或者 `9001` 等，不建议设置 `80` 端口

一路下一步后，我们需要安装 DatabaseWriterPlugin，保证他安装的目录和 VirtualRadar 的目录一样，如果提示目录存在了，不需要理会，照样点 OK 安装即可。

## 运行

### rtl1090

![rtl1090 启动界面，可点击 START 开始接收飞机信号](./images/01.webp)

点击 START

然后进入了加载阶段

![rtl1090 接收到 CSH9529 航班信号，底部显示数据端口 31001](./images/02.webp)

这架 `CSH9529` 就是我们附近的飞机了

需要注意的是，我们要记下软件最下面的 `Port: 31001` ，接下来会用到

### VirtualRadar

第一次打开 VirtualRadar 时，会弹出几个错误的对话框，我们可以忽略这些对话框

首先，我们要启用我们的插件

选择 `Tools` ，然后选择 `Plugins` 。

![VirtualRadar 插件管理窗口中的 Database Writer 插件](./images/03.webp)

然后点击第一个 `Options` ，进去后勾选 `Enable` ，然后点击 `Create Database`

![Database Writer 插件设置，启用插件并创建数据库](./images/04.webp)

我们继续点击 `Tools` ，但这次选择 `Options` 。左侧的栏目选择 `Data Sources` – `Receivers` – `Receiver` 。然后将右边的 `Port` 填写我们上面看到的 `31001`

![VirtualRadar 接收器配置，将数据端口设为 31001](./images/05.webp)

然后我们就可以接收到数据了。

![VirtualRadar 主界面的接收器与数据接收状态](./images/06.webp)

由于可能台风的原因，我们这边搜不到飞机，而且我是在室内搜的&mldr;

这个就是 Web 界面了，Google Maps 可能需要翻墙访问。

![VirtualRadar 的网页地图与飞机列表界面](./images/07.webp)

至此，教程结束
