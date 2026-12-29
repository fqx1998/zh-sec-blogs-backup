---
title: What3Words 使用指南
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/What3Words
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 介绍 What3Words 位置编码系统，讲解如何从 Google Maps 获取坐标并转换为此系统对应的三个英文单词，实现 3 米精度的位置分享与定位。
license: 版权归原作者所有
content_hash: sha256:cceaba3097d78bcf670b0ea0236075836e7908b69650e1b44b0683d88d6a8ddd
---

> **原文标题**：What3Words 使用指南
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/What3Words>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> IMPORTANT
>
> 完成本题需要有能够访问 Google 的环境，必须使用 [Google Maps](https://www.google.com/maps/) 解题

## 什么是 What3Words？

What3Words 是一个将全球划分为 3米×3米方格的位置编码系统。每个方格都有一个由三个英文单词组成的唯一地址，例如 `filled.count.soap`。本指南将教你如何使用 What3Words。

## 如何使用 What3Words？

### 步骤 1：获取坐标

- 从 Google Maps 获取位置的经纬度坐标
- 坐标格式应为十进制：`纬度, 经度`（例如：`51.5002962,-0.1239489`）

![What3Words-1](./images/01.webp)

### 步骤 2：访问 What3Words 网站

- 打开 <https://what3words.com/>

### 步骤 3：切换语言到英文

![What3Words-2](./images/02.webp)

### 步骤 4：输入坐标获取三个词

- 在搜索框中输入坐标（格式：`纬度, 经度`），系统将显示对应的三个英文单词，格式为 `word1.word2.word3`（例如：`occupy.recall.ranks`）

![What3Words-3](./images/03.webp)

### 步骤 5：使用三个词

- 你可以复制这三个单词用于分享或定位
- 如果需要通过三个词查找位置，在搜索框中输入英文单词（用点号分隔），地图将定位到对应区域
