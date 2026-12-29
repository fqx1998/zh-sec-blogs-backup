---
title: VPNFilter Stage 2/3
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/vpn-stager-2-3
published_at: '2018-05-31'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:786355a46288fe65517e2d8556ac53f1bb5753af2cc6ef843e60965ab4049a68
---

> **原文标题**：VPNFilter Stage 2/3
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/vpn-stager-2-3>
> **发布日期**：2018-05-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2018-05-31 20:59
更新时间: 2018-05-31 20:59

相对于 Stage 1，Stage 2 没有太多骚操作，更多的是为后期扩展做准备。

## 环境准备

与 Stage 1 相同，木马首先设置 daemon、自删除：

![](./images/01.webp)

解密相关字符串，这里的字符串包括：版本/架构信息、公网 Tor Socks 代理地址、C2 URL信息：

![](./images/02.webp)

加密方式也与 Stage 1 相同，唯一的区别是 Key 变更为：`g&*kdj$dg0_@@7'x`：

![](./images/03.webp)

而后根据自身文件名称创建工作目录，并写入 SSL 相关密钥：

![](./images/04.webp)

## 配置 Tor

在与 C2 通信之前，木马首先下载并运行 Tor：

![](./images/05.webp)

具体的操作是通过硬编码的公网 socks 代理连接 C2 服务器，进行下载并运行：

![](./images/06.webp)

![](./images/07.webp)

## C2 通信

在 Tor 配置完成后，通过 Tor 连接 C2 地址，样本中的是：

![](./images/08.webp)

首先回传基本信息，通知 C2 上线，上传的基本信息包括 IP、MAC、木马版本等：

![](./images/09.webp)

而后与 C2 通信，支持的命令包括：download、exec、reboot 等：

![](./images/10.webp)

以 exec 为例分析，调用常见 shell 执行命令：

![](./images/11.webp)

## 关于Stage 3

一些分析文章将 Stage 2 中下载的模块称为 Stage 3，个人拿到的样本中这一部分只有两个模块：

- Tor 通信：独立于主程序、X86
- 后渗透：多个漏洞利用、网络嗅探等、MIPS

但可以推断的是，还有更多的模块待发掘，或正处于编写中。

这部分是对木马功能的补充，但相较于整体而言，对其进行逆向的学习价值已不大，知其然即可。
