---
title: 在"错误"之外
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/agent-dev/iot-agent
published_at: '2026-08-17'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: mistake-agent 的世界是对话，改一句话就能重新来过。iot-agent 的世界是真实的：传感器、继电器、风扇和台灯，命令发出去就生效，没有撤销。 这是一个懒人做的毕设——懒得自己开关风扇和台灯，于是让 LLM 当宿舍里唯一能动手的人。
  仓库暂未公开 iot-agent 仓库目前是私有状态。等毕设答辩完成、论...
license: 版权归原作者所有
content_hash: sha256:45139d3dd948783f3e665f97882a55b351210d8e8d0489f4e804149ece49346a
---

> **原文标题**：在"错误"之外
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/agent-dev/iot-agent>
> **发布日期**：2026-08-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 在"错误"之外

[KanaDE](https://kanade-chan.top/)2026/8/17小于 1 分钟Agent 开发

---

mistake-agent 的世界是对话，改一句话就能重新来过。iot-agent 的世界是真实的：传感器、继电器、风扇和台灯，命令发出去就生效，没有撤销。

这是一个懒人做的毕设——懒得自己开关风扇和台灯，于是让 LLM 当宿舍里唯一能动手的人。

仓库暂未公开

iot-agent 仓库目前是私有状态。等毕设答辩完成、论文可以公开之后（预计 2028 年）再开放仓库，系列内容与结论以届时仓库为准。

## 目录

- [第一幕 把非确定性圈养起来](/study/agent-dev/iot-agent/act-1-deterministic-boundary.html)
- [第二幕 一个外部世界，只有一条时间线](/study/agent-dev/iot-agent/act-2-linear-timeline.html)
- [第三幕 闹钟响了，谁来决定做什么](/study/agent-dev/iot-agent/act-3-alarm-proactive-turn.html)
- [第四幕 是骡子是马，放出来遛遛？](/study/agent-dev/iot-agent/act-4-evaluation.html)
- [序章 因为懒](/study/agent-dev/iot-agent/prologue-lazy.html)

最近更新: 2026/8/17 06:21

贡献者: NAC_PROMIX

[上一页

从专有内核到可扩展架构](/study/agent-dev/so-lite-agent/)
