---
title: Cloudreve/OneDrive/COS 离线下载方案
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/90bd4864
published_at: '2021-11-06'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Cloudreve
- Aria2
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文简述 Cloudreve/OneDrive/COS 离线下载方案的构建过程，介绍以 Cloudreve+Aria2 为主体的搭建方式，分析 OneDrive 和腾讯云 COS 作为存储方案的优劣，提及服务器配置及文件下载流程等内容。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:25de9039560c1cc3a87507d3a040d82c28fdf1c67df46c5adfed10e6f1fb07ca
---

> **原文标题**：Cloudreve/OneDrive/COS 离线下载方案
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/90bd4864>
> **发布日期**：2021-11-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Cloudreve/OneDrive/COS 离线下载方案理论篇

本篇为随笔，简述构建过程，非教程类文章。

## 一、前言

最近刷酷安的时候，看到一个卖 Office 服务的，看酷友评价时稳定了三年没掉，心想既然这么稳定，那就入手个 A1 账户仅作为网盘使用。*说实在的我对这类提供 A1P 的不是很信赖*，私人文件是不敢用他们的，至于网盘类另说，最起码没什么隐私文件。

关于程序，根据 [@瓦解](/link.html?target=https://www.hin.cool/) 的建议，离线部分主体方案为：Cloudreve+Aria2，存储部分原则上使用 OneDrive（容量 5T），额外扩展腾讯云对象存储作为存储盘使用。

## 二、搭建

搭建的主体为 Cloudreve+Aria2，前者为个人网盘，调用后者离线下载转存到指定的存储中。最初为了方便想着用 Docker 搭建这俩，可是使用的时候不知道为什么在 Cloudreve 创建的离线下载命令总是出错，明明在 Aria 设置的页面，点击测试报连接正常，不清楚什么原因造成的，随放弃。

接着改用执行已经编译好的程序，Cloudreve 使用 MySql 数据库，利用 Redis 加速，整挺好。Aria 从官方仓库下载，使用了第三方配置文件启动。两者利用 Supervisord 作持久化，且均通过 Nginx 反代访问。为了便于访问又在服务器上放了份 Aria2Ng，大致以上这些。

## 三、优劣

![离线下载](./images/01.svg)

一份文件最终下载到我本地大概是这样的流程：Aria 离线下载，服务器下行流量不收费不限速，Aria 下载完毕后 Cloudreve 转移文件到 OneDrive，走服务器的上行流量，限量还限速，而到从 OneDrive 取回时，不挂代理的情况下下载速度也不要理想，所以取回文件还要再来消耗机场的流量。

所以在这之外，想到了腾讯云对象存储方案，服务器与对象存储在同一内网了，所以直到取回文件前，只需要消耗对象存储的文件存储消费，而下载则是走 CDN 分发的流量，不限速但是限量。

两者综合，腾讯云送了我 50G 的免费对象存储空间，10G CDN 流量，而付费部分 100G 约二三十倒也能接受，所以在急需取回文件的情况下，走对象存储，反之走 OneDrive。

## 四、总结

服务器有独立 IP，下行宽带不限，下载 BT 文件有很大的优势，将文件离线进对象存储 or OneDrive 都挺好的（白嫖 5T 空间是真香）。

- [OneManager：枋柚梓的公共网盘](/link.html?target=https://pan.adc.ink/)
- [Cloudreve：枋柚梓的私人网盘](/link.html?target=https://cloud.adc.ink/)
- [Aria2：管理平台](/link.html?target=https://ariang.adc.ink/)
