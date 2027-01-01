---
title: Kimi Claw 使用尝鲜
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2026/02/kimi-claw
published_at: '2026-02-18'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- AI
- Kimi
summary: Intro 最近Kimi上线了Kimi Claw，可以关联自己的OpenClaw，能直接通过 Kimi 自由对话，自动配置 Kimi K2.5 Thinking 模型和实用技能库，支持多种聊天工具，主动完成各种任务。OpenClaw已经不算什么新东西了，但Kimi是我日用的AI之一。这代Kimi已经有了直接编写代码运行...
license: 版权归原作者所有
content_hash: sha256:cc698788609cc66084f73087f0077529d32051878f98eec25c2ee3408f461558
---

> **原文标题**：Kimi Claw 使用尝鲜
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2026/02/kimi-claw>
> **发布日期**：2026-02-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Intro

最近Kimi上线了Kimi Claw，可以关联自己的OpenClaw，能直接通过 Kimi 自由对话，自动配置 Kimi K2.5 Thinking 模型和实用技能库，支持多种聊天工具，主动完成各种任务。OpenClaw已经不算什么新东西了，但Kimi是我日用的AI之一。这代Kimi已经有了直接编写代码运行的能力，如果常用K2.5思考就能发现它很喜欢做各类数据分析图表。基模相比上一代K2也要强大不少。不过很多工具它仍然无法在WebUI或手机App上使用，如果能直接集成一个claw还是挺方便的。所以我准备配置一个，作为日常AI的能力扩展。

## 事前准备

购入Kimi会员并准备一台服务器，我的是2c2g，应该够用了

## 安装

如果是全新机子，需要先安装nodejs v22+和npm，不过OpenClaw安装脚本已经集成了这一步

```sh
curl -fsSL https://openclaw.ai/install.sh | bash
```

hk的服务器按理说不会有网络问题，配置大部分都可以选择Skip，模型选择Kimi Code提供的K2.5或者其他厂商，我配置的是GLM。如果不配置模型，会报错`gateway lifecycle error`

等待一切安装完成后运行官方提供的安装脚本

```sh
bash <(curl -fsSL https://cdn.kimi.com/kimi-claw/install.sh) --bot-token sk-XXXX
```

完成后即可使用Kimi Claw

## 使用体验

和OpenClaw类似，也算是OpenClaw的使用体验吧。交互很朴素，前端发送文本和文件，然后暂不支持让claw发送文件给用户，据说之后会更新（02/22已更新）。

依旧是很强的黑盒感，token用量也比较感人，轻轻松松几千万…

目前使用了一个月，大约烧了20亿token，只能说Claw类Agent还是得配上GPT/Claude这样的AI，GLM/Kimi虽说用量大，但能力不足以支撑其完成复杂的任务，我现在只用它偶尔盯一下金价/COMEX，在交易日每天向我汇报最新数据。3月底我让它建了一个10000元的模拟盘，一个月过去目前金额是10059.49，只能说如赚吧…凡是涉及金钱的，都不推荐全权交给AI决策，毕竟风险极高，把Claw随意暴露给其他人的小白更是可能因提示词注入被骗
