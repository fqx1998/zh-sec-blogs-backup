---
title: Fable、Opus、Sonnet、Haiku 怎么选 | 笔记 / AI
author: cos
blog_name: cos
blog_url: https://blog.cosine.ren/
source_url: https://blog.cosine.ren/post/which-claude-model-to-build-with
published_at: '2026-11-10'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- AI
- Claude
- ClaudeCode
- 笔记
- cos
- cosine
- 博客
- 个人空间
- 技术
- 前端
summary: Fable 5.2 上线后，Anthropic 发了一篇选模型的指南。这篇整理它的要点：默认用哪个模型、什么时候换模型、effort 怎么调，以及 subagent 该用什么模型。
license: 版权归原作者所有
content_hash: sha256:803990f06ca55e2e91d365ff75845ce0f748a11bb11d9a78260e1c14c8264569
---

> **原文标题**：Fable、Opus、Sonnet、Haiku 怎么选 | 笔记 / AI
> **作者 / 博客**：cos（[cos](https://blog.cosine.ren/)）
> **原文链接**：<https://blog.cosine.ren/post/which-claude-model-to-build-with>
> **发布日期**：2026-11-10 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Fable 5.2 上线后，Addy Osmani 在 claude.dev 上发了一篇 [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/)，讲不同任务该用哪个 Claude 模型、effort 怎么调。这篇按我的理解整理文章要点，数字都来自原文。

这是我自己的小记，模型、价格和默认设置都以 2026-11-10 为准。模型随时可能升级或调整，用之前请以官方文档的最新信息为准。

现在正式可用（GA）的 Claude 模型有四个：Haiku 5.5、Sonnet 5.5、Opus 5.5、Fable 5.2。另外还有一个 Mythos 5.2，是网络安全和生命科学研究方向能力最强的模型，要通过 Anthropic 的验证计划才能用，原文没有展开。

## 一句话结论

**大部分工作从 Opus 5.5 开始，effort 用默认的 `medium`。** Claude Code 默认就是它，输入和输出的单价都只有 Fable 5.2 的一半，官方也推荐大多数编码和知识工作从它起步。

只在下面三种情况换模型：

- **降到 Sonnet 5.5**：范围明确的日常活，比如修 bug、按 spec 做功能。spec 写得清楚，也不代表 Sonnet 一定够用。难的迁移或性能优化，可能还是要 Opus，规模大的要 Fable。
- **降到 Haiku 5.5**：简单、量大的活，比如分类、路由、信息抽取，也适合给 subagent 做大模型的旁支任务。
- **升到 Fable 5.2**：最难的编码、金融、科研项目，Opus 开到 `high` 还不够的时候，或者要长时间无人值守地跑（长时间跑不会贵一倍，原因见下文「长会话的花费主要在上下文」）。

还有一条很重要：换模型之前先调 effort。[effort](https://platform.claude.com/docs/en/build-with-claude/effort) 是同时调成本和能力的细旋钮：

- 提高 effort，模型会想得更久、多调用工具、多检查自己的结果，代价是延迟。
- 超过 `high` 以后，再升一档的花费可能和换大一号的模型差不多，两种方案要在自己的任务上比一比。已经开到 `high` 以上的话，原文建议改试大一号的模型，从更低的 effort 起步。
- 反过来，降一档 effort 也许就能用更低的价格拿到想要的结果。
- 模型本身没有的知识和能力，effort 补不出来，这时才需要换更强的模型。

## 按任务选模型

| 任务 | 起步模型 | 起步 effort | 理由 |
| --- | --- | --- | --- |
| 日常开发、调试、跨多个 PR 的功能 | Opus 5.5 | `medium`（默认），不够再 `high` | 日常任务里成本和能力最平衡 |
| 分类、路由、打标签、大批量抽取 | Haiku 5.5 | `medium`（默认） | 全系列成本和延迟最低 |
| 负责搜索文件、读日志、做总结的 subagent | Haiku 5.5 或 Sonnet 5.5 | 模型默认 | 出错了很容易发现，需要判断的事本来就在主模型手里 |
| 聊天和交互式会话 | Sonnet 5.5（简单的大流量聊天用 Haiku 5.5） | `low` 或 `medium` | Sonnet 5.5 在这两档很快 |
| 范围明确的编码（修 bug、迭代功能、按 spec 开发） | Sonnet 5.5 | `medium`，难一点再 `high` | 处理范围明确的活没问题，单价是 Opus 5.5 的一半 |
| 日常文档、幻灯片、表格 | Sonnet 5.5 | `high`（默认；Claude Code 里是 `medium`） | 迭代快，设计感好；复杂的财务模型，或者要从一大堆材料里整理文档，从 Opus 5.5 起步 |
| 反复跑的 Agent 任务（调查、review、起草） | Sonnet 5.5 | `medium` | 定义清楚、重复做的任务很少需要更大的模型 |
| Computer use 和大量看图的流程 | Opus 5.5 | `medium` | 这类任务是在大量截图和图片上跑的长 Agent 循环，正是 Opus 5.5 擅长的长时间 Agent 工作 |
| 大重构、迁移、架构设计、指挥很多 subagent | Fable 5.2 | `medium`，不够再 `high`（API 默认是 `high`） | Anthropic 在技术领域最强的正式版模型 |
| 深度研究、科学或量化分析 | Fable 5.2 | `medium`，不够再 `high`（API 默认是 `high`） | 为编码、金融、科学里最难的项目而设计 |
| 拿不准 | Opus 5.5 | `medium`（默认） | Claude Code 在 Pro、Max、Ultra、Team、Enterprise 和 Anthropic API 上默认用它，[平台文档](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)也推荐从它起步 |

## 四个模型放在一起看

|  | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 | Fable 5.2 |
| --- | --- | --- | --- | --- |
| 定位 | 量大、对成本敏感 | 范围明确的活，快且能干 | 复杂编码和知识工作的主力 | 最有野心、最开放的技术工作 |
| 相对延迟 | 最快 | 快 | 中等 | 中等 |
| 每百万 token 输入 / 输出 | $0.10 / $0.50（prompt ≤100K）；$0.50 / $2.50（>100K） | $2 / $10 | $4 / $20 | $8 / $40 |
| 每百万 token 缓存读取 | $0.01（≤100K）；$0.05（>100K） | $0.10 | $0.20 | $0.20 |
| 上下文 / 最大输出 | 1M / 128K | 1M / 128K | 1M / 128K | 1M / 128K |
| API 上的思考 | 自适应，默认开，可以关 | 自适应，默认开；`between_tools` 跳过开头的思考 | 自适应，始终开 | 自适应，始终开 |
| 默认 effort（API） | `medium` | `high`（Claude Code 里 `medium`） | `medium` | `high`（Claude Code 里 `medium`） |
| Fast mode | 无 | 无 | 有 | 有 |

价格是 Claude API 的标价。Claude Code 里的默认 effort 可能和 API 不一样，用 `/effort status` 可以看自己当前的设置。基准测试结果见 [Fable 5.2 的页面](https://www.anthropic.com/claude/fable)。

## 几组取舍

选模型本质上是在做取舍，比如选更大的模型，就是拿延迟换能力。原文讲了三组。

### 能力和每个任务的成本

大模型每个 token 更贵、能力更强，但落到单个任务上，这个规律不一定成立。单价高不等于每个任务花得多，也不等于结果更好：

- Terminal-Bench 3.0 上，上一代的 Fable 5.1 开 `max` 得 58.0%，Opus 5.5 开 `high` 得 58.9%，token 只用了一半（数据来自 [Spending your effort](https://claude.dev/blog/spending-your-effort/)）。
- 在最难的题上，价差会缩小。FrontierCode 2.0 上，Fable 5.2 开 `high` 得 45.3%，Opus 5.5 开 `max` 得 45.5%，前者每个任务的成本大约只有一半。所以在难题上，把 Opus 开到超过 `high` 之前，先试一下 Fable 5.2。日常工作还是从 Opus 5.5 `medium` 开始。更多基准结果见 [Fable 5.2 发布文章](https://www.anthropic.com/claude-fable-and-mythos-5-2)。
- 小模型也有局限。Claude 平台的[成本与能力测量](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)显示，小模型适合量大、输出能核对的活，不太适合长 Agent 循环。
- 比较两个模型时，不光要算典型任务，也要算任务集里最难的那几个，因为它们占了大部分花费。在一个 20 道题的搜索基准上，两道题就占了 43% 的花费。

### 延迟和准确率

配置越快，完成得越早，也越容易出错。先想清楚用户能等多久，再选模型和 effort。用户在等回复的场景，从 Sonnet 5.5 `low` 或 `medium` 开始。

新一代模型通常比上一代快：Fable 5.2 的输出速度比 Fable 5.1 快最多 30%，Sonnet 5.5 比 Sonnet 5 快 30%。

effort 和延迟大致成正比，要判断多出来的准确率值不值得多等。SWE-bench Pro 上的 Opus 5.5，以 `high` 为基准：

- `medium` 低约 2.5 分，成本约为 70%；
- `low` 低约 8 分，成本约为三分之一；
- `xhigh` 高约 1.4 分，成本是 2.5 倍。

```
xychart-beta
  title "Opus 5.5 在 SWE-bench Pro 上的相对成本（high = 100%）"
  x-axis ["low（-8 分）", "medium（-2.5 分）", "high（基准）", "xhigh（+1.4 分）"]
  y-axis "相对成本 %" 0 --> 260
  bar [33, 70, 100, 250]
```

从 `high` 升到 `xhigh`，成本翻了 2.5 倍，只多 1.4 分。

给模型一个自我验证的手段，往往比调 effort 更省钱，增加的延迟也更少。模型不够好时，按这个顺序升级：

```
flowchart TD
  A[模型结果不够好] --> B{能自己验证结果吗？<br/>测试、构建、调用接口的脚本}
  B -- 不能 --> C[先补上自我验证]
  C --> D
  B -- 能 --> D{还不够好？}
  D -- 是 --> E[effort 升一级]
  E --> F{还不够好？}
  F -- 是 --> G[换上一级模型<br/>从更低的 effort 起步]
  D -- 否 --> H[就用当前配置]
  F -- 否 --> H
```

能自动判断对错的任务还有一个省钱的办法：全部先用 `low` 跑，只把失败的用 `high` 重跑。在同一个 SWE-bench Pro 子集上，这样大约 97% 通过，每个任务约 $0.17；全部用 `high` 跑是 95.3%，每个任务 $0.29。

如果想让同一个模型回得更快，可以花钱买速度，不用降能力：Claude API 上 Opus 5.5 和 Fable 5.2 都有 [fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode)，输出更快，价格更高。

### 长会话的花费主要在上下文

四个模型都有 1M 上下文。上下文大能帮模型完成任务，但每一轮都要把它重新发一遍，每一轮都要付钱。好在[长会话里大部分输入都按缓存读取计费](https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)。Fable 5.2 的缓存读取价格和 Opus 一样，都是 $0.20/M（Sonnet 5.5 是 $0.10），所以在缓存命中多的长会话里，两者的差价主要来自没命中缓存的输入和输出。

换句话说，长时间跑 Fable，总花费不会是 Opus 的两倍。单价翻倍的只有没命中缓存的输入（$8 vs $4）和输出（$40 vs $20），占输入大头的缓存读取两边同价。具体贵多少，要看这两部分在你的会话里占多少。

原文引用了 [What a task costs on Opus 5.5](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/) 里的数：Opus 5.5 一轮的缓存读取，上下文 150K 时约 $0.03，20K 时约 $0.004。所以主模型越大，主上下文越要保持精简：贵模型只负责做决定，大段的阅读交给便宜的 subagent。

Haiku 5.5 是唯一一个单价随 prompt 长度变化的模型：

- prompt 不超过 100K 按低档计费，超过 100K 的价格是低档的 5 倍；
- 高档也只有 Sonnet 5.5 单价的四分之一；
- 短 prompt 最划算，输入价只有 Sonnet 5.5 的二十分之一。

如果每次调用都要带很长的 prompt，Haiku 5.5 和 Sonnet 5.5 要按每个完成任务的成本比，别只看标价。

## 混用模型

原文有个演示：一个项目里四个模型各管一类活。Fable 5.2 把网店从 JavaScript 迁到 TypeScript，Opus 5.5 做月度订阅功能，Sonnet 5.5 写商品页，Haiku 5.5 给客户消息分类。下面是混用时要注意的几件事。

### 在自然断点切换

prompt 缓存属于写入它的模型。换模型后的第一轮，要为整段对话重新付缓存写入的钱。想让这一轮小一点：

- Claude Code 里先 `/compact`，或者带一份简短的书面计划开新会话；
- 直接调 API 的话，新模型的对话用一份「目前进展」的总结开头，别带完整历史。

思考块（thinking block）会记录是哪个模型生成的，而每个模型只能读一部分其他模型的思考块。在 Claude API 和 Google Cloud 上由 Google 托管的 Claude 模型上：

| 模型 | 能读谁的思考块 |
| --- | --- |
| Fable 5.2 | Opus 5.5、Sonnet 5.5、Haiku 5.5 |
| Opus 5.5 | Sonnet 5.5、Haiku 5.5 |
| Sonnet 5.5 | Haiku 5.5 |
| Fable 5.1（仅 Claude API） | Opus 5.5 |

按这张表，往低一级切换一定会丢掉之前的推理，因为模型读不了比自己高档的模型的思考块；从 Fable 5.2 切到其他任何正式版模型，它的推理都会被丢掉。其他方向的切换也可能丢：新模型读不了旧模型的思考块时，API 会直接丢弃它们，请求照样成功，新模型就在没有这段推理的情况下继续干活，不会报错提醒你。

完整的规则见文档 [Preserved thinking](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking)。

### subagent 用小模型

[subagent](https://code.claude.com/docs/en/sub-agents) 在自己的上下文里运行，只把总结交回来，按它自己的模型计费。在 Claude Code 里，可以在 subagent 定义里写 `model: haiku` 或 `model: sonnet`；没指定模型的 subagent，默认值由环境变量 `CLAUDE_CODE_SUBAGENT_MODEL` 决定。原文的例子，保存为 `.claude/agents/log-reader.md`：

```markdown
---
name: log-reader
description: Reads test output and logs, and reports each failing case. Use after a test run.
tools: Read, Grep, Glob, Bash
model: haiku
---

Read the logs you're given. For each failure, report the file, the test name and the first error line. Don't edit any files.
```

分工原则：小模型只做出错代价低、容易发现的活，比如找文件、跑测试、读日志；改代码和做判断留给主模型。小模型读错一个搜索结果，主模型就会去打开错误的文件，白白花掉 token。

几个容易忽略的配置细节：

- **内置的 Explore subagent 会使用会话的模型**，不再固定用 Haiku（在 Claude API 上最高用到 Opus）。想让探索便宜一点，可以自己定义一个名叫 `Explore`、写了 `model: haiku` 的 subagent。
- `haiku` 别名指向哪个模型可以用 `ANTHROPIC_DEFAULT_HAIKU_MODEL` 固定。
- 在 Anthropic API 上，`haiku` 别名现在指向 Haiku 5.5，需要 Claude Code v2.1.293 或更新版本。在 Amazon Bedrock、Google Cloud、Microsoft Foundry 和 Claude Platform on AWS 上，它仍然指向 Haiku 4.5。细节见 [Claude Code 模型配置文档](https://code.claude.com/docs/en/model-config)。
- `opusplan` 别名是在 plan mode 里用 Opus 规划，再用 Sonnet 执行，等于把改代码交给了 Sonnet，正好和上面「改代码留给主模型」的建议反过来。原文建议先在自己的任务上测一下，再决定要不要把它设为默认。

### advisor 的收益还没被证实

[advisor 工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool)（beta）是让一个更快更便宜的执行模型，搭配一个更强的顾问模型。执行模型负责干活，中途可以向顾问求助。大部分 token 按执行模型的价格计费。只有执行模型主动求助、而且顾问能补上执行模型没有的能力时，顾问才有用；effort 越低，执行模型求助得越少。

- **可能划算的场景**：大部分轮次都是常规操作的 Agent 工作。
- **原文的态度很谨慎**：平台成本指南的 advisor 表格里有四组搭配，没有一组明显胜过执行模型单干。所以要先测一下执行模型的求助频率。
- **不是任意搭配都行**：比如 Sonnet 5.5 当执行者，可以配 Fable 5.2、Opus 5.5、Opus 5 或 Sonnet 5.5 当顾问；Fable 5.2 当执行者，只能配 Fable 5.2 或 Mythos 5.2。
- **收益不大的例子**：在一个内部编码基准上，Opus 5.5 开 `high` 当执行者、Fable 5.1 当顾问，得 90.1%，每次尝试 $2.92。比 Opus 5.5 `high` 单干高 1.7 分，花费约 2.1 倍。这个差距已经接近两次运行之间的正常波动，和直接提高 effort 能换来的提升差不多。

### 批量的活才值得拆给多个 worker

上面的 subagent 是在一个主模型掌控全局时处理旁支任务。这一节说的是另一种模式：工作量超出一个上下文窗口时，让顶级模型当负责人，把任务拆给很多便宜的 worker 并行做，再汇总结果。

在一个约 2200 万 token 源码的内部找缺陷基准上，Opus 5.5 带最多 25 个并行的 Sonnet 5.5 worker，比 Opus 5.5 默认 effort 单干便宜约三分之一，分数差不多。

Claude 平台上，Claude Managed Agents 的 [multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) 提供了一个协调者 agent 和一组 worker。但如果只是一条有先后依赖的任务链，或者一个上下文就装得下，就别拆了：规划和合并的开销会比省下的还多。什么时候一个 agent 循环比一队 subagent 好，可以看 [When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)。

## 迁移前检查兼容性

选模型主要看能力和成本，但换模型不一定只改个模型名就行。现在所有模型都支持工具调用和图片输入，下面这些差异要在切换前测一下：

- **Fable 5.2 会保留思考**：所有 API 账号都开启了 [preserved thinking](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking)。Fable 5.2 思考块之前的任何内容（system prompt、工具、更早的消息）变了，API 就返回 400，除非你明确选择丢弃受影响的思考。通过 Claude Code、Claude Agent SDK 或 Claude Managed Agents 发请求的话，不用改任何东西。自己的代码会改历史的话，要改成只追加，切换前先测。
- **思考**：Opus 5.5 和 Fable 5.2 始终思考，请求里关掉思考会报错。Sonnet 5.5 默认思考，`between_tools` 把思考限制在工具调用之间。Haiku 5.5 默认思考，effort 在 `high` 及以下时可以关掉。所有模型都要按 `type` 读内容块，因为响应可能以思考块开头。
- **强制工具调用**：在 Sonnet 5.5、Opus 5.5、Fable 5.2 上，`tool_choice` 设为 `any` 或 `tool` 会返回 400。要用 `auto`，把工具标记为 `strict: true`，并在 prompt 里写清楚什么时候该用。
- **Computer use**：Opus 5.5、Sonnet 5.5、Haiku 5.5、Fable 5.2 只能通过 `computer_toolset_20260801` 工具集使用 computer use，仅限 Claude API 和 Google 托管的 Claude 模型。
- **从 Haiku 4.5 升到 5.5**：`budget_tokens` 换成 effort；非默认的 `temperature`、`top_p`、`top_k` 会返回 400；消息必须以用户消息结尾，最后一条是 assistant 消息让模型接着写也会返回 400。
- **安全回退**：Opus 5.5、Sonnet 5.5、Fable 5.2 都有安全分类器，最常拦截网络安全和生物类内容。Claude Code 里被拦截的请求可能改用旧模型重跑，记录里会标明用的是哪个。Fable 5.2 沿用 Fable 5.1 的回退模型：网络安全类回退到 Opus 4.8，生物类回退到 Opus 5。

一个系统里用多个模型时，原文建议按最严格的模型来写每一个请求：历史只追加、`tool_choice: auto` 配严格工具、按类型读内容块，prompt 和工具描述写到最「死板」的模型也不会误解的程度。这样任何一步换上换下一档模型都不用改代码。路由规则简单的话（比如每种步骤固定一个模型），就让代码来选模型，别让模型来选。

## 换模型前先跑一次对比

SWE-bench Pro、Terminal-Bench 这些公开分数只能帮你选个起点。在 Claude Code 里想知道换模型值不值，最省事的办法是拿手头的一个任务，用 `/model` 换两个模型各跑一次，再看 `/usage` 比较花费。

要在 API 上大量调用的团队，原文给了一套完整的评测流程：真实任务样本、多档 effort、「分数 vs 花费」图和影子流量，见原文的 [Measure on your own work](https://claude.dev/blog/which-claude-model-should-you-build-with/#measure-on-your-own-work)。

## 参考资料

- [Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku](https://claude.dev/blog/which-claude-model-should-you-build-with/)（Addy Osmani，claude.dev，2026-11-09）

原文推荐的延伸阅读：

- [Building with Claude Sonnet 5.5](https://claude.dev/blog/building-with-claude-sonnet-5-5/)：什么时候选 Sonnet 而不是 Opus，价格、迁移和调优
- [Getting the most out of Opus 5.5 in Claude and Claude Code](https://claude.dev/blog/getting-the-most-out-of-opus-5-5/)：怎么给 Opus 5.5 写 prompt、怎么引导长时间运行
- [What a task costs on Opus 5.5](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/)：effort、模型选择和 subagent 分别怎么影响价格
- [Spending your effort](https://claude.dev/blog/spending-your-effort/)：不同 effort 档位的花费和收益，Terminal-Bench 3.0 那组数据的出处

原文引用到的其他链接：

- [Claude Fable 5.2 和 Mythos 5.2 发布文章](https://www.anthropic.com/claude-fable-and-mythos-5-2)、[Fable 5.2 页面](https://www.anthropic.com/claude/fable)：基准测试结果
- [Claude Opus 5.5: built for coding sessions that use more context](https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)：长会话为什么大部分输入按缓存读取计费
- [Fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode)、[Preserved thinking](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking)、[Advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool)、[Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration)：正文提到的几个 API 功能的文档
- [When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)：什么时候一个 agent 循环比一队 subagent 好
- [Safely scaling multi-agent teams with Claude Fable 5.2](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)：claude.dev 同一天发的相关文章，讲用 Fable 5.2 扩展多 agent 团队
- Claude 博客：[Choosing the best Claude model for your use case](https://claude.com/blog/claude-models-explained-choosing-the-best-model-for-your-use-case)、[Picking a model and effort level in Claude Code](https://claude.com/blog/claude-model-and-effort-level-in-claude-code)
- 文档：[Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)、[Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)、[Effort](https://platform.claude.com/docs/en/build-with-claude/effort)、[Claude Code 模型配置](https://code.claude.com/docs/en/model-config)、[Subagents](https://code.claude.com/docs/en/sub-agents)
