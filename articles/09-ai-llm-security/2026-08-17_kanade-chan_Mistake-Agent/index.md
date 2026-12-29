---
title: Mistake Agent
author: kanade-chan
blog_name: KanaDE Notes
blog_url: https://kanade-chan.top/
source_url: https://kanade-chan.top/study/agent-dev/mistake-agent
published_at: '2026-08-17'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: 当大语言模型开始替我们调用工具、记住上下文、在恰当的时候切换话题，
license: 版权归原作者所有
content_hash: sha256:bc789c8dab7a11ba2b51d428de45ae56e283ba4a488e5aad4ec8a3b146dfd797
---

> **原文标题**：Mistake Agent
> **作者 / 博客**：kanade-chan（[KanaDE Notes](https://kanade-chan.top/)）
> **原文链接**：<https://kanade-chan.top/study/agent-dev/mistake-agent>
> **发布日期**：2026-08-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[KanaDE](https://kanade-chan.top/)2026/8/17小于 1 分钟Agent 开发

---

当大语言模型开始替我们调用工具、记住上下文、在恰当的时候切换话题，"程序"这个词的边界就模糊了。

这里记录的是我们团队亲手搭建一个 Agent 的过程——从 LangChain 到自研内核，从 Web 到本地桌面，从"框架替我决策"到"我自己就是骨架"。有设计、有踩坑、有推倒重来的夜晚，也有终于跑通真实链路时的那一声"成了"。

## 目录

- [第一幕 把 Agent 当成操作系统来设计](/study/agent-dev/mistake-agent/act-1-agent-as-an-os.html)
- [第二幕 会话调度：从守卫模型到"先判断后回答"](/study/agent-dev/mistake-agent/act-2-session-scheduling.html)
- [第三幕 双模型与真实 API 优先](/study/agent-dev/mistake-agent/act-3-dual-models-and-real-api.html)
- [第四幕 给中学生的 UI 不是"简化版"](/study/agent-dev/mistake-agent/act-4-ui-for-students.html)
- [第五幕 磁盘 IO 铁律：把安全从纪律变成类型](/study/agent-dev/mistake-agent/act-5-disk-io-rule.html)
- [从 LangChain 到自研内核：Mistake Agent 开发记录](/study/agent-dev/mistake-agent/prologue-from-langchain-to-kernel.html)

最近更新: 2026/8/17 06:21

贡献者: NAC_PROMIX

[下一页

从专有内核到可扩展架构](/study/agent-dev/so-lite-agent/)
