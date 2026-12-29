---
title: Agent 开发
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/agent-dev
published_at: '2026-08-04'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: 从给中学生做一个错题 Agent，到把内核抽成通用框架，再到用它指挥宿舍里的真实设备——Agent 开发的全过程，按三个项目分章： Mistake Agent：错题 Agent 本体，从 LangChain 到自研内核的全部幕次
  从专有内核到可扩展架构：内核从业务里剥出来，长成独立的 so-lite-agent 在
license: 版权归原作者所有
content_hash: sha256:6bac1869f1df58e66427d43014ba9d1ada8ba0b0326f3cbe82815f0758e6d2dc
---

> **原文标题**：Agent 开发
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/agent-dev>
> **发布日期**：2026-08-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/8/4小于 1 分钟Agent 开发

---

从给中学生做一个错题 Agent，到把内核抽成通用框架，再到用它指挥宿舍里的真实设备——Agent 开发的全过程，按三个项目分章：

- **Mistake Agent**：错题 Agent 本体，从 LangChain 到自研内核的全部幕次
- **从专有内核到可扩展架构**：内核从业务里剥出来，长成独立的 so-lite-agent
- **在"错误"之外**：iot-agent，一个用真实设备做毕设的 Agent（仓库暂未公开）

AIGC 警告

本部分内容包含大量 AIGC 内容：项目是 vibe coding 的产物，文章也由 AI 协助整理与撰写，请结合自己的判断阅读。

重要

此分区主要基于 KanaDE 本人开发过程中的总结与理解，**不保证完全正确**。由于运行环境、软件版本、系统差异等客观因素，若遇到报错，请自行：

- [STFW](https://bing.com) – 搜索引擎永远是最好的老师
- [RTFM](https://baike.baidu.com/item/RTFM/3961783) – 官方手册是最可靠的参考
- [ATFA](https://chat.deepseek.com) – 问那个该死的 AI 也行 😉

## 目录

- ### [Mistake Agent](/study/agent-dev/mistake-agent/)

  - [第一幕 把 Agent 当成操作系统来设计](/study/agent-dev/mistake-agent/act-1-agent-as-an-os.html)
  - [第二幕 会话调度：从守卫模型到"先判断后回答"](/study/agent-dev/mistake-agent/act-2-session-scheduling.html)
  - [第三幕 双模型与真实 API 优先](/study/agent-dev/mistake-agent/act-3-dual-models-and-real-api.html)
  - [第四幕 给中学生的 UI 不是"简化版"](/study/agent-dev/mistake-agent/act-4-ui-for-students.html)
  - [第五幕 磁盘 IO 铁律：把安全从纪律变成类型](/study/agent-dev/mistake-agent/act-5-disk-io-rule.html)
  - [从 LangChain 到自研内核：Mistake Agent 开发记录](/study/agent-dev/mistake-agent/prologue-from-langchain-to-kernel.html)
- ### [从专有内核到可扩展架构](/study/agent-dev/so-lite-agent/)

  - [两次自我推翻](/study/agent-dev/so-lite-agent/the-pivot.html)
- ### [在"错误"之外](/study/agent-dev/iot-agent/)

  - [第一幕 把非确定性圈养起来](/study/agent-dev/iot-agent/act-1-deterministic-boundary.html)
  - [第二幕 一个外部世界，只有一条时间线](/study/agent-dev/iot-agent/act-2-linear-timeline.html)
  - [第三幕 闹钟响了，谁来决定做什么](/study/agent-dev/iot-agent/act-3-alarm-proactive-turn.html)
  - [第四幕 是骡子是马，放出来遛遛？](/study/agent-dev/iot-agent/act-4-evaluation.html)
  - [序章 因为懒](/study/agent-dev/iot-agent/prologue-lazy.html)

最近更新: 2026/8/17 06:21

贡献者: sunsi,NAC_PROMIX

[上一页

嵌入式开发](/study/embedding-dev/)
