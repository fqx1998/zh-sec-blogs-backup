---
title: VPNFilter Stage 1
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/vpnfilter-stage-1
published_at: '2018-05-28'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:f11735f83235632eb797f5e23721fc8b74ee88e86fb50c0425020282de3628e6
---

> **原文标题**：VPNFilter Stage 1
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/vpnfilter-stage-1>
> **发布日期**：2018-05-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2018-05-28 22:56
更新时间: 2018-05-28 22:56

周五晚看了下 Stage 1，感觉此木马从跨平台、启动项到多阶段的下载，可以说处处都是亮点，值得分析一波～

## 符号表

拿到的样本为 x86 架构、静态编译，且去除了符号表，在 lscan/bindiff 无解后只能选择硬怼。根据 syscall 调用、上下文推断出了大部分符号：

![](./images/01.webp)

## 启动项

木马跑起来后会先进行一次 fork，设置 daemon：

![](./images/02.webp)

而后进行第二次 fork，父进程中通过写 crontab 作启动项，这在之前的 IoT 木马中是没有见过的：

![](./images/03.webp)

![](./images/04.webp)

## 解密敏感字符串

子进程中解密所需字符串及 Stage 2 下载地址：

![](./images/05.webp)

![](./images/06.webp)

对加解密实在是不了解，直接写脚本模拟执行跑了下：

![](./images/07.webp)

结果如下：

![](./images/08.webp)

## 下载 Stage 2

解密之后首先判断互斥体，避免多次运行：

![](./images/09.webp)

写入SSL密钥后，尝试多种方式下载 Stage 2：

![](./images/10.webp)

### 1) request_stage2_urls

请求 photobucket.com，下载图片：

![](./images/11.webp)

其中 photobucket.com 的地址来自于 0x08048b70 处的解密。

![](./images/12.webp)

![](./images/13.webp)

这一处 Exif 隐写 IP 可以说是此木马中比较亮眼的点之一，很优秀。

### 2) request_backup_stage2_url

与 request_stage2_urls 的唯一区别是此处的图片地址直接来源自程序解密，即 <http://toknowall.com/manage/content/update.php>。

### 3) listen_for_trigger_packet

这是此木马中另一个较亮眼的点。

如果两次图片下载都失败，木马将监听本地 socket：

![](./images/14.webp)

监听到报文后进行多次判断（目的IP、报文长度、Magic Char），提取 Stage 2 Server IP：

![](./images/15.webp)

并且下载后还对 Stage 2 长度进行判断，大于 1000 才返回。

之后的流程就简单了，写入 Stage 2、添加执行权限，fork 运行：

![](./images/16.webp)
