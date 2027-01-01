---
title: 使用IDA调试的简单示例
author: Potatowo
blog_name: Potatowo
blog_url: https://blog.potatowo.top/
source_url: https://blog.potatowo.top/2025/04/04/%E4%BD%BF%E7%94%A8IDA%E8%B0%83%E8%AF%95%E7%9A%84%E7%AE%80%E5%8D%95%E7%A4%BA%E4%BE%8B
published_at: '2025-04-04'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 工具
- Binary
summary: Let's Debuuuuuuuuuug!
license: 版权归原作者所有
content_hash: sha256:e3808f09cefa30d0854c7913c3d98834f6b09ea967cd3345643b962c8372040a
---

> **原文标题**：使用IDA调试的简单示例
> **作者 / 博客**：Potatowo（[Potatowo](https://blog.potatowo.top/)）
> **原文链接**：<https://blog.potatowo.top/2025/04/04/%E4%BD%BF%E7%94%A8IDA%E8%B0%83%E8%AF%95%E7%9A%84%E7%AE%80%E5%8D%95%E7%A4%BA%E4%BE%8B>
> **发布日期**：2025-04-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 远程debug

若可执行文件为Linux下编译的，IDA支持远程debug对其进行动态调试

![](./images/01.webp)

![](./images/02.webp)

首先需要准备ida的服务端

IDA的服务端位于ida目录下的dbgsrv中

![](./images/03.webp)

拖到远程之后跑起来

![](./images/04.webp)

在菜单栏点击Debugger->Select debugger

![](./images/05.webp)

我们是对Linux64位程序进行debug，所以这里选Remote Linux debugger

![](./images/06.webp)

再点击一次菜单debugger就会发现变化了，点击这里的Process options

![](./images/07.webp)

填入待调试文件**在linux中的位置以及目录**、以及远程主机的ip和debug端口

（切记是在linux中的路径）

![](./images/08.png)

打好断点，点击start process即可开始调试

![](./images/09.webp)

服务端已经运行程序了

若出现下图显示的问题实际上就是我笨比没给文件加x权限了chmod加一下就行

![](./images/10.webp)
