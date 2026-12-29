---
title: 第五章：整合——把模块变成播放器
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/embedding-dev/integrate
published_at: '2026-05-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 前面的章节各自为战：SDIO 读卡、VS1053 放音、AS5600 采角度、TIM1 转电机。这一章把它们全部装进 main.rs，由 Embassy 统一调度，变成一台能播歌、能显示、能“打碟”的音乐播放器。
license: 版权归原作者所有
content_hash: sha256:8bcd2b0260deb3c0baedaa42446c727c3a89126c4d6984ac3633259a71a89777
---

> **原文标题**：第五章：整合——把模块变成播放器
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/embedding-dev/integrate>
> **发布日期**：2026-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/5/9小于 1 分钟嵌入式开发STM32Embassy

---

前面的章节各自为战：SDIO 读卡、VS1053 放音、AS5600 采角度、TIM1 转电机。这一章把它们全部装进 `main.rs`，由 Embassy 统一调度，变成一台能播歌、能显示、能“打碟”的音乐播放器。

## 目录

- [第一幕：时钟与中断统一配置](/study/embedding-dev/integrate/%E7%AC%AC%E4%B8%80%E5%B9%95-%E6%97%B6%E9%92%9F%E4%B8%8E%E4%B8%AD%E6%96%AD%E7%BB%9F%E4%B8%80%E9%85%8D%E7%BD%AE.html)
- [第二幕：主循环与任务编排](/study/embedding-dev/integrate/%E7%AC%AC%E4%BA%8C%E5%B9%95-%E4%B8%BB%E5%BE%AA%E7%8E%AF%E4%B8%8E%E4%BB%BB%E5%8A%A1%E7%BC%96%E6%8E%92.html)
- [第三幕：转盘联动——堵转检测与手摇跳转](/study/embedding-dev/integrate/%E7%AC%AC%E4%B8%89%E5%B9%95-%E8%BD%AC%E7%9B%98%E8%81%94%E5%8A%A8%EF%BC%9A%E5%A0%B5%E8%BD%AC%E6%A3%80%E6%B5%8B%E4%B8%8E%E6%89%8B%E6%91%87%E8%B7%B3%E8%BD%AC.html)

最近更新: 2026/8/4 15:32

贡献者: sunsi

[上一页

第四章：转盘电机与角度反馈](/study/embedding-dev/as5600/)
