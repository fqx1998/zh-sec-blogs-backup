---
title: 被限速的日子，该过去了！
author: GamerNoTitle
blog_name: GamerNoTitle
blog_url: https://bili33.top/
source_url: https://bili33.top/posts/baidunetdisk-limit-break
published_at: '2019-08-04'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Software
- Baidu
- BaiduNetdisk
- Aria2
summary: The blog of a fameless developer & CTFer. Tech Otakus Save the World.
license: 版权归原作者所有
content_hash: sha256:8d75a8686612ce6dbc97140e891a0a463ced868fcb347895561ec78e4afbbac2
---

> **原文标题**：被限速的日子，该过去了！
> **作者 / 博客**：GamerNoTitle（[GamerNoTitle](https://bili33.top/)）
> **原文链接**：<https://bili33.top/posts/baidunetdisk-limit-break>
> **发布日期**：2019-08-04 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本页目录

1. [本教程可能已经过时](#本教程可能已经过时)
2. [辣鸡百度云，又限我速！](#辣鸡百度云又限我速)
3. [第一步、部署本地aria2](#第一步部署本地aria2)
4. [第二步（可选）：部署ariaNg](#第二步可选部署ariang)
5. [第三步、打开你的分享链接，在分享链接后面加上wp进入PanDownload](#第三步打开你的分享链接在分享链接后面加上wp进入pandownload)
6. [第四步、点击想下载的文件，选择Aria2下载，输入内容如下：](#第四步点击想下载的文件选择aria2下载输入内容如下)

> CAUTION
>
> ### 本教程可能已经过时
>
> 鉴于Pandownload网页端经常服务器维护，本页面教程可能已经过时！

### 辣鸡百度云，又限我速！

![百度云限速（真实）](./images/01.webp)

百度云天天限速，8M/s的网速硬生生被拖到8kb/s，太真实了，这限速估计也烦了不少人，但是用speedpan之类的软件可能就有封号风险，所谓的封号不是封禁账号，是直接断你的线程断剩下一个，这样就可以拖慢你的网速。

那么我们要怎么样不被封号的同时又能告诉下载呢？（鉴于好多小伙伴看不懂我的在线版本教程，所以我在2019/8/13修改了教程，只剩下普通版）

### 第一步、部署本地aria2

下载[Aria2c All In One工具包](https://github.com/GamerNoTitle/Aria2c-Break-BaiduNetDisk/raw/master/Aria2c%20All%20In%20One.zip)，然后打开里面的start.bat文件，会弹出一个cmd窗口，防火墙提示请允许！你也可以打开start-vanish.vbs文件，这样就不会弹出cmd窗口，若要关闭Aria2c，直接双击stop.bat即可！

#### 1、开启aria2

直接点开文件里面的start.bat文件就可以打开aria2，但是这样做就会生成一个窗口，有些人就认为它不美观，不想要它，那就可以打开文件里面的start-vanish.vbs，就可以做到既没有窗口又可以打开aria2

#### 2、配置aria2

##### ①、第二十七行

```json
# 单个任务最大线程数, 添加时可指定, 默认:5
split=5
```

split后面的数字随便改，只要你认为你的电脑能吃那么多的线程。

##### ②、第六十一行

```json
# 设置的RPC授权令牌, v1.18.4新增功能, 取代 --rpc-user 和 --rpc-passwd 选项
#rpc-secret=secret
```

这是你的aria2密钥，不过如果你是本地用或者局域网内用就不建议设置密钥，rpc-secret前面的#去掉，然后把后面的secret改成你自己的密钥即可！

### 第二步（可选）：部署ariaNg

[下载AriaNg文件](https://github.com/GamerNoTitle/Aria2c-Break-BaiduNetDisk/raw/master/AriaNg.zip)，并解压到自定义目录

打开里面的index.html文件，进入AriaNg设置

填写以下内容：

Aria2c RPC 别名：【自己填写】

Aria2c RPC 地址：127.0.0.1或localhost 6800 jsonrpc

Aria2c RPC 协议：HTTP

Aria2c RPC HTTP 请求方法：POST

Aria2c RPC 密钥：（填写自己的密钥，默认为空）

### 第三步、打开你的分享链接，在分享链接后面加上wp进入PanDownload

[无图警告]

### 第四步、点击想下载的文件，选择Aria2下载，输入内容如下：

#### 主机：127.0.0.1 或 localhost

#### 端口：6800 （如果自己改了端口就请填写自己的）

#### 密钥：（默认留空，如果设置了密钥就填写密钥）

#### 下载路径：（填自己电脑的文件夹路径，例如C:\Users\GamerNoTitle\Download，就是我的文档里面的下载文件夹）

##### （以下是一个例子，请不要按照我这么填！！！）

![pandownload aria配置图](https://github.com/GamerNoTitle/Aria2c-Break-BaiduNetDisk/blob/master/img/pandownload.png?raw=true)

填好以后点确定会直接开始下载

这种方式是可以飞速下载的，当然这样下载的结果就是文件存放在了自己设定的目录。

忘了说了，pandownload是有每日获取次数限制的，限制是限制公网ip，也就是同网络下一个人被限制了，其他人也会被限制，不知道具体是多少次。。。

祝各位突破限速成功！

封面下载（来自Watch_Dogs 2）：[点我下载！（4K图）](https://assets.bili33.top/img/Aria2c-Break-BaiduNetDisk/Cover.jpg)

狗二图包详见育碧！

![DedSec](./images/02.webp)

  [![](https://ausdroid.net/wp-content/uploads/2019/09/office365-1024x488.jpg)

  上一篇 白嫖Office365？这种好事我当然要来！](/posts/office365)   [![](./images/03.webp)

  下一篇 别再问我怎么装系统了，再问我就把这边文章丢到你脸上！](/posts/windows-setup)

## Comments

留下你的见解与看法吧🎉

评论区准备中… 正在加载评论… 评论加载失败，请重试。  重新加载
