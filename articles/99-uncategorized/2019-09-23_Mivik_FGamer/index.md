---
title: FGamer
author: Mivik
blog_name: Mivik的小窝
blog_url: https://mivik.moe/
source_url: https://mivik.moe/2019/tech/fgamer
published_at: '2019-09-23'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 实用
- 程序
- Linux
- Windows
summary: A strange place where Mivik resides.
license: 版权归原作者所有
content_hash: sha256:7514a595d12f05995fef36b319f56e4b99b7140ed371b7f37fc0aafb5e6e75ab
---

> **原文标题**：FGamer
> **作者 / 博客**：Mivik（[Mivik的小窝](https://mivik.moe/)）
> **原文链接**：<https://mivik.moe/2019/tech/fgamer>
> **发布日期**：2019-09-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2019-09-23发表2026-03-26更新[编程](/categories/%E7%BC%96%E7%A8%8B/) / [项目](/categories/%E7%BC%96%E7%A8%8B/%E9%A1%B9%E7%9B%AE/) / [C](/categories/%E7%BC%96%E7%A8%8B/%E9%A1%B9%E7%9B%AE/C/)2 分钟读完 (大约292个字)

鉴于机房最近发生了一些扰乱人心的事件…

### 所以FGamer诞生了！

FGamer分为Linux服务端和Windows客户端两部分（别问我为什么是这样分配的QwQ）

当服务端按下Esc键时，所有客户端都会立刻隐藏前台窗口（在任务栏中也会消失！）；当然，再次按下Esc键也可以重新显示上次被隐藏的窗口

### 所以有什么用呢？

不予解释[笑]

### 安装

#### Linux服务端

[源码](/diq/Develop/C/FGamer/server.c)

[amd64可执行文件](/diq/Develop/C/FGamer/server)

#### Windows客户端

[源码](/diq/Develop/C/FGamer/client.c)

[64位可执行文件](/diq/Develop/C/FGamer/client.exe)

### 使用

#### Linux服务端

建议使用

```shell
nohup fgamer-server &
```

来把fgamer挂到后台执行，这样无论什么时候按下Esc都有效果

如果需要退出的话，执行

```shell
pkill -n fgamer-server
```

即可

（当然，你也可以直接运行`fgamer-server`来启动服务端）

#### Windows客户端

双击打开`fgamer-client.exe`即可

如果需要关闭，在任务管理器中关闭`fgamer-client.exe`即可

FGamer

<https://mivik.moe/2019/tech/fgamer/>

###### 作者

Mivik

###### 发布于

2019-09-23

###### 更新于

2026-03-26

###### 许可协议

#[实用](/tags/%E5%AE%9E%E7%94%A8/)[程序](/tags/%E7%A8%8B%E5%BA%8F/)[Linux](/tags/Linux/)[Windows](/tags/Windows/)
