---
title: 第二章：SDIO——从TF卡读取音乐
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/embedding-dev/sdio
published_at: '2026-05-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 播放器的第一步不是发声，而是读文件。WAV 音乐躺在 SD 卡上，主控要用 SDIO 4-bit 总线把数据块搬进内存，再用文件系统把它们拼成一首首曲目。 本章完成三件事：初始化 SDMMC 外设识别 SD 卡、用 embedded-sdmmc
  挂载 FAT32、扫描根目录构建 WAV 播放列表。
license: 版权归原作者所有
content_hash: sha256:eb0ddb7243f2b1a6983aa5d90a39abc8ca1242055134334e58986198a75342bc
---

> **原文标题**：第二章：SDIO——从TF卡读取音乐
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/embedding-dev/sdio>
> **发布日期**：2026-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/9小于 1 分钟嵌入式开发STM32SDIO

---

播放器的第一步不是发声，而是读文件。WAV 音乐躺在 SD 卡上，主控要用 SDIO 4-bit 总线把数据块搬进内存，再用文件系统把它们拼成一首首曲目。

本章完成三件事：初始化 SDMMC 外设识别 SD 卡、用 embedded-sdmmc 挂载 FAT32、扫描根目录构建 WAV 播放列表。

## 目录

- [第一幕：SDMMC 初始化](/study/embedding-dev/sdio/%E7%AC%AC%E4%B8%80%E5%B9%95-SDMMC%E5%88%9D%E5%A7%8B%E5%8C%96.html)
- [第二幕：FAT32 文件系统挂载](/study/embedding-dev/sdio/%E7%AC%AC%E4%BA%8C%E5%B9%95-FAT32%E6%96%87%E4%BB%B6%E7%B3%BB%E7%BB%9F.html)

最近更新: 2026/8/4 15:32

贡献者: sunsi

[上一页

第一章——环境配置](/study/embedding-dev/build-env/)[下一页

第三章：SPI与VS1053——让硅片唱歌](/study/embedding-dev/vs1053/)
