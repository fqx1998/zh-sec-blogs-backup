---
title: 低成本看高清番剧
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/wankeyun
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 基于玩客云（30元矿渣）搭建Docker自动化家庭影音服务器，通过AutoBangumi订阅蜜柑计划RSS并利用qBittorrent下载番剧，配合Jellyfin实现媒体库自动刮削整理，低成本追番方案详解。
license: 版权归原作者所有
content_hash: sha256:9b417338e7c19590b57e0d17e3c9d7d7a1da494409a69646c8f53a87d00cdbe6
---

> **原文标题**：低成本看高清番剧
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/wankeyun>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 省流：在闲鱼用 30 元左右买一台矿渣玩客云就可以搭建一个基于 Docker 的自动化家庭影音服务器，通过 aria2 下载蜜柑计划订阅的番剧磁力/种子资源，配合 Jellyfin 实现媒体库自动刮削整理，打造低成本追番解决方案。

# 0x00 前言

盒友们似乎真的很需要，于是便有了这篇文章。

![wankeyun-1](./images/01.webp)

可能的成本（由于每人情况不同，此处成本按**最低**计算，需要根据你的实际情况进行调整）

| 设备 | 价格/元 |
| --- | --- |
| 没刷机的玩客云+电源线 | 30(包含邮费) |
| 网线 | 1 |
| SATA硬盘盒 | 10 |
| 闲置硬盘 | 0 |
| **总计** | 41 |

**注意：本文主要面向有时间并且肯折腾的人。**

**如果你满足下面两个条件其中之一：①对计算机一无所知，②没有时间或很没耐心 那么你就不必往下看了。**

**我认为玩客云更适合做下载机而非解码视频，因此用玩客云做媒体库我是不推荐的。换句话说，用它下载番剧很合适，但是直接看效果不佳，请务必做好心理准备。**

# 0x01 机器选购

小黄鱼上面直接搜`玩客云`就能搜到了。

![wankeyun-2](./images/02.webp)

购买二手物品需谨慎！切勿离开平台交易！

建议价格区间（包含邮费）：**25~35**

物件清单：一个完整的玩客云本体、电源线（如果你没有线那我就建议你买带线的，带线的一般在35左右）

如果你实在不会/不想刷机，那你可以在上面价格的基础上加10块买一个已经刷好系统的。建议看完后面的内容再决定。

# 0x01 刷机&docker安装

由于我几年前就已经把玩客云卖掉换新的设备了，因此本章引用其他博主的教程，我的文字仅作补充。

如果有一些细节不懂建议在搜索引擎（例如[必应](https://cn.bing.com/)、[谷歌](https://www.google.com/)、[百度](https://www.baidu.com/)）搜。

假如遇到了报错，建议直接问大模型（例如[DeepSeek](https://chat.deepseek.com/)、[Qwen](https://chat.qwenlm.ai/)）。

#### 推荐教程1：

<https://www.bilibili.com/video/BV1dM4m1f7t9>

只需要看前面5分钟，**拆机、刷机、部署CasaOS**跟着他做完就行。

这里解释一下，部署CasaOS时会自动安装docker，当你成功打开CasaOS的网页界面时就意味着你的机器里已经有docker了。

CasaOS 是一个简单易用的开源家庭云系统，界面美观，很多常用的 docker 应用都可以在自带的商店下载到。

至于为什么选择 CasaOS 而非其他，是因为我觉得 CasaOS 是开源的并且还在持续更新中，我用几年了目前还没发现什么大问题。如果你不是玩客云用户并且你的 CPU 是 X86 架构的，那我更推荐飞牛 OS，因为这个更无脑（玩客云用户就不用试了，目前还没有适配 ARM 架构的机器）。

#### 推荐教程2：

<https://blog.csdn.net/tongcheng985/article/details/133390258>

这篇教程的作者提供了资源链接。如果前面的视频没看懂的话可以看下这篇图文版的教程。

# 0x02 资源订阅

标题看心情填，图标路径可有可无，WebUI填一下端口**7892**。这两个后面是可以更改的，填错了也没关系。填好了点击右下角的`安装`，放一边等它安装完就好了。下载速度和网络环境有很大联系，如果多次下载失败，建议在搜索引擎搜索`docker换源`。

![wankeyun-3](./images/03.webp)

SSH 连接上玩客云，输入下方的命令安装`AutoBangumi`（来自项目文档「[使用 Docker-cli 部署](https://www.autobangumi.org/deploy/docker-cli.html)」）

yaml

```yaml
1docker run -d \
2  --name=AutoBangumi \
3  -v ${HOME}/AutoBangumi/config:/app/config \
4  -v ${HOME}/AutoBangumi/data:/app/data \
5  -p 7892:7892 \
6  -e TZ=Asia/Shanghai \
7  -e PUID=$(id -u) \
8  -e PGID=$(id -g) \
9  -e UMASK=022 \
10  --network=bridge \
11  --dns=8.8.8.8 \
12  --restart unless-stopped \
13  ghcr.io/estrellaxd/auto_bangumi:latest
```

等待时间和网络情况有很大关系。如果多次安装失败的话可以到搜索引擎搜索`docker换源`。

上面的命令运行完之后访问`{ip_address}:7892`，这里的 IP 地址指的是玩客云的 IP 地址。

![wankeyun-4](./images/04.webp)

当你看到这个界面就说明你安装成功了，默认用户名是`admin`默认密码是`adminadmin`。

![wankeyun-5](./images/05.webp)

然后回到 CasaOS，在`App Store`安装`qBittorrent`。

![wankeyun-6](./images/06.webp)

安装完成后先点击应用图标右上角的三个点（①），然后再点击下面的设置（②）。

![wankeyun-7](./images/07.webp)

点击上面的`终端与日志`。

![wankeyun-8](./images/08.webp)

先点击`日志`（①），然后就可以在下面找到密码（②）了。

回到 CasaOS 的主页面，点击 qBittorrent 的图标就可以来到 qBittorrent 的登录界面。默认用户名是`admin`，密码如上。

![wankeyun-9](./images/09.webp)

进来以后在这里改中文。

![wankeyun-10](./images/10.webp)

在这里修改用户名和密码（上面日志里的只是临时密码，进来后要尽快修改），记得滑到底部点击`保存`。

![wankeyun-11](./images/11.webp)

回到 AutoBangumi，在这里可以找到下载设置，详见项目文档「[下载器设置](https://www.autobangumi.org/config/downloader.html)」。修改完成后点击右下角的`应用`，右上角的圆点变绿就表示 AutoBangumi 正常运行了。

![wankeyun-12](./images/12.webp)

在这里填入 RSS 链接和名称，打开 `聚合 RSS`，添加即可。RSS 链接的获取方式会在下文中介绍。

# 0x03 获取聚合 RSS 链接

打开蜜柑计划的[官网](https://mikanani.me/)/[备用站](https://mikanime.tv/)（可能会由于🧱打不开，要是链接炸了可以在[官方微博](https://weibo.com/mikananime)蹲一下最新消息），先在右上角注册登录，然后打开[账号管理](https://mikanime.tv/Account/Manage)。

![wankeyun-13](./images/13.webp)

在这里打开`高级订阅`。

#### 下载番剧：

![wankeyun-14](./images/14.webp)

点击番剧的名字，右键点击你喜欢的字幕组旁边这个图标，复制链接。

![wankeyun-15](./images/15.webp)

然后回到 AutoBangumi，跟着上图的步骤添加 RSS。

![wankeyun-16](./images/16.webp)

等一段时间就会解析这个链接并开始下载了（默认的间隔时间是15分钟）。

如果迟迟下载不了就把官网域名改成备用站的或者镜像站的。

#### 自动追番：

![wankeyun-17](./images/17.webp)

在主页找到你想追的番剧，按照上面的步骤订阅。

![wankeyun-18](./images/18.webp)

点击`订阅`，在这里可以找到订阅的链接。添加 RSS 的步骤不变。

#### 其他推荐：

下面提供一些类似蜜柑计划的番剧聚合RSS站点：[动漫花园](https://share.dmhy.org/)、[萌番组](https://bangumi.moe/)

要是链接挂了可以到贴吧搜一下看有没有镜像站。

# 0x04 Jellyfin 的安装

Jellyfin 的功能跟 Emby 和 Plex 的一致，区别就是 Jellyfin 开源免费，另外两个闭源且有收费项。

![wankeyun-19](./images/19.webp)

打开 CasaOS，在`App Store`安装`Jellyfin`。

在`设置`，`卷`那里可以修改该主机目录和容器目录的挂载关系（不展开说，感兴趣的自己搜索`docker volume`）。将番剧在你的设备上的目录挂载到 Jellyfin 容器中，后面会用到。

打开`http://{ip_address}:8097/web/index.html#/wizardstart.html`[「点这里打开(把{ip_address}换成你设备的 IP 地址)」](http://%7Bip_address%7D:8097/web/index.html#/wizardstart.html)进行初始化，添加文件夹时选择刚刚挂载的目录。

等刮削完成就可以看到你下载的资源啦🎉

推荐使用客户端，因为网页端使用体验很差。

[Windows : Jellyfin Media Player](https://github.com/jellyfin/jellyfin-media-player/releases)

[Android : Findroid](https://github.com/jarnedemeulemeester/findroid/releases)

至此本篇教程已经结束。也许你会觉得我写的太简略，那是由于网上目前已经存在大量的教程，我也是在网上跟着其他大佬一步步做的。我不想过多地重复别人已经写过的东西，因此本篇相当于是对比较重点的部分进行了不太好的总结并给出了一些我个人的见解，希望各位在遇到麻烦时能善用搜索引擎。
