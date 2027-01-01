---
title: AI 时代的竞争力：一个语音按钮与一套可进化的 Harness
author: sumsec
blog_name: 像清水一般清澈透明 · SUMSEC
blog_url: https://sumsec.me/
source_url: https://sumsec.me/2026/ai-agent-harness-sharing.html
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 从语音输入、Skills 管理、语义边界、评测进化到个人与团队竞争力的 AI Agent 工程分享。
license: 版权归原作者所有
content_hash: sha256:35f23649517202bcf78f90fe97d196ef14f66992fd3846aa556fa06718adf00b
---

> **原文标题**：AI 时代的竞争力：一个语音按钮与一套可进化的 Harness
> **作者 / 博客**：sumsec（[像清水一般清澈透明 · SUMSEC](https://sumsec.me/)）
> **原文链接**：<https://sumsec.me/2026/ai-agent-harness-sharing.html>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

AI WORKING SYSTEM · SUMSEC

# AI 时代的 真正竞争力

语音按钮减少输入摩擦，Harness 把 Skills 变成可积累的资产；真正拉开差距的，是持续学习、验证和自我修正的速度。

[进入分享 ↓](#remote)
[阅读原文 ↗](https://sumsec.me/2026/ai-era-personal-team-competitiveness.html)

SkillPluginHarnessVersionEvalTraceRollbackSelf-correction
SkillPluginHarnessVersionEvalTraceRollbackSelf-correction

一个很小的输入改造

## 电视遥控器，成了我的语音按钮

我把麦克风键映射成语音输入快捷键。它没有让模型变强，只是让我更快地把需求说给 Codex 和 Claude Code。

真正完成语音转文字的仍然是输入法或语音软件。遥控器只把“找输入框、开麦克风、说完再关闭”压缩成一个不需要看屏幕的动作。这是输入体验的小改造，不是 Harness 的一部分。

按住*→*说话*→*松开

从零散经验到能力系统

## Skill 写出来， 只是开始

真正困难的是：多个平台怎么使用，数量多了怎么组织，修改如何同步与版本管理，效果变差怎么回滚，以及怎样根据真实结果继续改进。

Harness 管理 Skills 的完整生命周期：组织、分发、运行、验证和进化。

Three operating principles

- Skill 不是保存起来的 Prompt，而是结构化行为规范、参考资料和辅助脚本组成的能力包。
- Marketplace、Plugin、Skill、References 分层按需加载，不把无关能力塞进上下文。
- 技能资产属于个人和团队，不属于 Claude、Codex、Cursor 中的任何单一平台。

模型人人都能用，真正能带走的是经过验证、可以跨平台复用的方法。

01 / CORE

### 一份核心能力

核心 `SKILL.md` 只维护一份，平台差异交给 Plugin、Manifest 与 Adapter。

02 / DISTRIBUTE

### 跨平台分发

Claude、Codex、Cursor 共享同一套方法，一次更新同步多个入口。

03 / MANAGE

### 按领域管理

按写作、开发、安全、媒体组织 Plugin，按需安装、启用和更新。

04 / VERSION

### 记录与回滚

Git 保存修改原因和结果，Release 管发布，Diff 管审查，旧版本提供回滚点。

05 / EVOLVE

### 基于证据进化

真实结果触发小范围候选 Diff，门禁决定接受、拒绝或回滚，避免自由漂移。

### 我反复调用的 Skills

[SummerSec / SumSec-Skills ↗](https://github.com/SummerSec/SumSec-Skills)

我经常使用的不是一个万能 Skill，而是一组按场景分工的能力入口。每一个只解决一类问题，组合起来才是稳定的工作系统。

1. **writing-zh@sumsec-skills**写中文技术文章时调用：去 AI 味、统一语气，并为 SumSec 正文设计配图。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/writing-zh "打开 writing-zh")
2. **agents-dev@sumsec-skills**创建或维护 Agent 能力时调用：做 Skill、Hook、流程编排和多平台插件对齐。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/agents-dev "打开 agents-dev")
3. **claude-md-management@sumsec-skills**项目规则变旧或会话产生新经验时调用：审计 CLAUDE.md，把可复用经验沉淀进项目记忆。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/claude-md-management "打开 claude-md-management")
4. **skill-optimizer**Skill 不触发、结构臃肿或效果下降时调用：先基于规范与会话证据诊断，再给出小范围优化方案。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/agents-dev/skills/skill-optimizer "打开 skill-optimizer")
5. **claude-agents-symlink**仓库同时服务 Claude 与 Codex 时调用：让 CLAUDE.md 安全指向 AGENTS.md，保留单一规则源。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/agents-dev/skills/claude-agents-symlink "打开 claude-agents-symlink")
6. **taste-skill@sumsec-skills**制作页面或重做前端视觉时调用：确定布局、层级与节奏；这份分享 HTML 就由它辅助完成。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/taste-skill "打开 taste-skill")
7. **semantic-linter**编写或修改 SKILL.md、AGENTS.md、CLAUDE.md 等指令文件时调用：发现宽边界措辞，减少幻觉和范围漂移。
   [↗](https://github.com/SummerSec/semantic-linter "打开 semantic-linter")
8. **workflow-skill-creator**任务有三个以上顺序步骤、跨步骤状态和恢复需求时调用：把复杂流程做成可验证、可续跑的 Skill。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/agents-dev/skills/workflow-skill-creator "打开 workflow-skill-creator")
9. **multi-platform-plugin-guide**插件准备跨 Claude、Codex、Cursor 发布时调用：对齐 Manifest、版本、Hook 路径、市场条目和安装文档。
   [↗](https://github.com/SummerSec/SumSec-Skills/tree/master/agents-dev/skills/multi-platform-plugin-guide "打开 multi-platform-plugin-guide")

The portable advantage

### 把能力带走，而不是重新开始

换 Agent、换设备、换项目后，已经验证过的方法不再归零。没有版本记录的 Skill，只是一份会不断变形的提示词。

Skill 编写质量

## 关键词也是行为边界

高质量 Skill 不是把要求写得更长，而是把执行路径、外部状态、判断边界和工具选择收窄到可以验证。

**结构化工作流**

把任务拆成有依赖关系的步骤，明确每一步输入、动作和输出，防止跳步和乱序。

**校验 → 执行 → 验证**

关键步骤前读取状态，执行后回读结果，用外部文件对抗遗忘和“看起来做完”。

**定义文件与反例**

穷举什么属于范围、什么不属于范围，并提供输入、分析、结论的完整判定示例。

**领域定制工具**

提前回答何时用、为何用、如何用，减少 Agent 在通用工具之间反复试探。

完成这些结构以后，还要检查核心词汇本身。人类觉得相近的词，在模型语义空间里可能激活完全不同的范围。宽边界词会让模型觉得“多想一点也合理”，最终越过定义文件。

左侧不是永远更好的词，而是在当前任务中语义边界更窄、输出更容易验证的选择。

检查**>**审查

列出**>**描述

漏洞**>**风险

要求**>**建议

**89.3%**“漏洞”版本

**62.1%**“风险”版本

在同一批 56 个测试接口中，Skill 的结构、约束和示例完全相同，只把“漏洞”机械替换为“风险”，准确率就从 89.3% 降到 62.1%。错误并非随机，其中 68% 属于语义范围溢出。这不是普通的措辞润色，而是行为边界发生了变化。

让修改有证据、有版本、有退路

## 进化不是让 AI 自己教自己

LLM 只生成候选修改。诊断、验证、回滚、黑名单和停止条件交给可复查的工程规则。

**适用边界**

只有输出能够客观判定对错的任务才适合自动进化，例如漏洞判断、垃圾邮件分类、结构化字段抽取。开放式写作没有唯一标准答案，不能机械判断一次修改是否真的更好。

**同一批 63 个真实 case，进化后的 Skill 稳定做对了更多任务**

KIMI**77.8% → 84.1%**

GLM**77.8% → 88.9%**

DEEPSEEK**82.5% → 87.3%**

总分提高不等于没有回归。真实对比里，“修复旧错误”和“新增错误”会同时发生，所以必须逐 case 检查，并用 Guardrail 拦住被新修改破坏的旧能力。

`INPUT`**执行任务**

用一批带标准答案的真实 case 暴露稳定失败，而不是凭感觉修改 Skill。

`EVIDENCE`**结果 × 轨迹**

结果说明错没错，轨迹说明工具调用、步骤和结论是怎么偏离的。

`DIAGNOSE`**确定性诊断**

规则识别缺步、重复重试和工具错误；宁可少判，也不让 LLM 飘着判。

`PATCH`**候选 Diff**

LLM 只把已经收敛的根因写成不超过 80 行的小修改。

`MEMORY`**接受或回滚**

通过验证才写入新版本；失败进入跨版本黑名单，停滞或退化时停止。

`TARGET`**改了有用**

本次目标 case 至少有一个从错变对。

`GUARDRAIL`**没搞坏旧功能**

之前答对的 case 一个都不能回归。

`HOLDOUT`**泛化没有退步**

隔离测试集的 F1 不能下降超过 1 个百分点。

`VERIFY`**Skill 本身仍健康**

结构、触发词和文本质量不能因为补规则而变乱。

从工程系统回到个人与团队

## 真正的差距，是学习、验证和自我修正的速度

工具变化很快，做事逻辑也要跟着变。先问 AI 能做什么、需要什么上下文、怎样观察和验证，再决定人的分工。功能、代码和想法都会被复制；别人最难复制的是你持续获得反馈、推翻旧判断并继续向前的能力。

01 / Change the logic

### 先把脑子转过来

不要只在旧流程旁边加一个聊天框。先重新判断 AI 能做什么、需要什么上下文、怎样执行和验证，再重做工具入口、协作方式与人的分工。真正需要升级的，首先是做事逻辑。

02 / Reuse first

### 站在巨人的肩膀上

AI 写代码越快，造轮子也越容易。一个需求交给 Agent，它很容易从头搭一套东西，把简单功能写成一部史诗。最后留下的是一大堆要维护的代码，而很多需求其实早已有成熟方案：现有项目、内部平台、标准库、操作系统能力，或者 GitHub 上已经被反复维护的开源项目。

[Ponytail](https://github.com/DietrichGebert/ponytail) 的思路很值得复用：写代码前先问，需求真的存在吗？项目里是否已有实现？标准库、平台原生能力或已有依赖能不能解决？这些路都走不通，再写最小实现。

03 / Keep moving

### 真正的竞争力是自我修正速度

功能、代码和观点都会被复制。真正难以复制的，是持续获得反馈、验证判断、推翻旧结论并进入下一轮的速度。让别人复制到的永远只是你的上一版。

- **别只把 AI 当成电灯**
  不是在旧流程旁边挂一个 AI 助手，而是重新设计上下文、执行和验证入口。
- **让 AI 看得见结果**
  把日志、API 调用记录、测试结果和运行环境留给 AI 直接读取，让它不只生成代码，也能参与定位、核实和验证。
- **先验证，再建设**
  AI 降低了开发成本，却没有降低维护成本。先用可用 Demo 回答“问题是否真实、有没有人用”，再决定是否继续投入。
- **探索与工程化不能断开**
  先驱者继续解释判断和停止条件，成熟开发者补稳定性与维护能力；团队接的不只是代码，还有方法。
- **成功经验也有保质期**

  我们做得不好的地方之一，是没有及时发现一些成功经验已经过期。
  AI 技术更新太快。半年前有效的方法，在新模型、新工具和新理论出现后可能已经没有必要；但一旦贴上“成功落地”的标签，就容易被当成长久正确的做法继续维护。
  管理者不能只推广成功经验，还要盯着它何时失效：条件变了就重做验证，该替换就替换，该停就停。组织既要积累经验，也要会删除经验，否则知识库最终会变成没人敢动的历史包袱。

模型是公共能力，Harness 是可以积累的资产。

真正拉开差距的，是让这套资产不断接受反馈、更新和淘汰的速度。

[遥控器与语音输入](https://sumsec.me/2026/tv-remote-vibe-coding.html)
[可进化的 Skill 库](https://sumsec.me/2026/why-personal-agent-skills-repo.html)
[Skill 语义陷阱](https://sumsec.me/2026/skill-semantic-traps-anti-hallucination.html)
[评测与轨迹](https://sumsec.me/2026/skill-evolution-results-trace.html)
[个人与团队竞争力](https://sumsec.me/2026/ai-era-personal-team-competitiveness.html)
SUMSEC / 2026
