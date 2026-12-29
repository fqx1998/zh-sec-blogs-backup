---
title: 渗透智能体的 RSI 离我们还有多远
author: fushuling
blog_name: fushulingのblog
blog_url: https://fushuling.com/
source_url: https://fushuling.com/index.php/2026/12/13/%E6%B8%97%E9%80%8F%E6%99%BA%E8%83%BD%E4%BD%93%E7%9A%84-rsi-%E7%A6%BB%E6%88%91%E4%BB%AC%E8%BF%98%E6%9C%89%E5%A4%9A%E8%BF%9C
published_at: '2026-12-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Introduction 如果说渗透智能体是目前 AI for Security 最火热的方向，那么 Recu…
license: 版权归原作者所有
content_hash: sha256:064252c4d2729182755bdb39afe2478c5c3e00fa7723b2cf70e8941025ff4f5c
---

> **原文标题**：渗透智能体的 RSI 离我们还有多远
> **作者 / 博客**：fushuling（[fushulingのblog](https://fushuling.com/)）
> **原文链接**：<https://fushuling.com/index.php/2026/12/13/%E6%B8%97%E9%80%8F%E6%99%BA%E8%83%BD%E4%BD%93%E7%9A%84-rsi-%E7%A6%BB%E6%88%91%E4%BB%AC%E8%BF%98%E6%9C%89%E5%A4%9A%E8%BF%9C>
> **发布日期**：2026-12-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Introduction

如果说渗透智能体是目前 AI for Security 最火热的方向，那么 Recursive Self-Improvement（RSI，递归式自我改进）就是目前整个 AI 领域最令人着迷的方向。过去我们总是幻想这样一个场景，买一个机器人，让机器人替我们打工挣钱，人类负责在家里享福，那么 RSI 就代表了这种幻想的一种可能路径——AI 将每一次自我改进的成果作为下一轮改进的起点，不断优化自身能力与架构，形成一个持续迭代的自我进化闭环，最终使 AI 在无需人工干预的情况下，研究并创造出更强大的 AI。到了那个时候，AI 终于能挣脱人类想象力的极限，为自己插上翅膀，以自己的方式让自己变得更强，并最终彻底超越人类，迎接 AGI 的到来。

抛开上述略带科幻色彩的设想，所谓的 RSI 其实就是在没有任何人工干预的情况下，让 AI 能够自己优化自己，并让自己变得更强大，从这个角度上看，RSI 需要回答下面几个问题：

- When to Improve
  - 什么时候应该进行自我改进？
- What to Improve
  - 应该修改自身的什么东西？
- How to Improve
  - 如何有效的进行修改？
- How to Evaluate
  - 如何判断修改是正优化还是负优化？
- How to Evolve
  - 如何管理、应用和积累历次修改并最终实现自我进化？

一种最直观的做法是，把 AI 执行的 trace 丢给 AI，让它根据这些 trace 优化 bug，这样看起来就和我们平时的开发流程差不多了，毕竟现在大家都是用 AI 写代码或者修改代码，人在其中的唯一作用可能就是发现问题或者指明方向，然后让 AI 根据指示完成任务，某种程度上其实这个过程本来也可以被 AI 代替，让 AI 自己发现问题并解决问题，不过有些时候 AI 并不会按我们的预期完美的完成任务，而是通过一些投机取巧的方式敷衍了事，严重偏离开发者原有的意图，因此需要人工介入，由人类把握全局，所以一个好的 RSI 工作有别于我们平时日常开发的核心，便是他们能很好的回答上面的五个问题，拥有不需要人工干预的情况下解决问题的能力。

## When to Improve

对于第一个问题，什么时候进行自我改进，学术界分为两类，第一类是 **Offline Self-Improvement（离线自我改进）**，顾名思义，整体的工作流程是：

![](./images/01.webp)

这样的 workflow 和我们的日常开发流程极其相似，有一个现成的 benchmark，有两个 Agent，比如一个外环 Agent，一个内环 Agent，内环 Agent 负责执行任务，而外环 Agent 负责根据 benchmark 的跑分结果和 Agent 的执行 trace 发现不足然后修正，这样的提分自然是肉眼可见的，如何判断这是一个好的修改也是一目了然的，只要分数比之前高即可。

但问题在于，一个真实世界的任务往往没有现成的 benchmark，而且这样的提升往往又有刷榜的嫌疑，于是，大家把目光投向了更加激动人心的方向——**Online Self-Improvement（在线自我改进）**，能不能不需要一个现成的 benchmark，AI 就能在执行任务的过程中就意识到自己存在的问题并进行自我修正呢？

![](./images/02.webp)

但此时又会面对一个新的问题，如何分配任务执行和自我进化的时间，不同于 Offline Self-Improvement 有清晰明确的自我迭代时间，Online Self-Improvement 在执行任务的过程中就需要面临时间的权衡。有一些工作比如 [BoxBox](https://arxiv.org/abs/2611.09218?)、[Exo](https://arxiv.org/abs/2611.00463)将这一问题完全放权给了 AI 自己，由 AI 自己决定什么时候自我迭代；还有一些工作比如 [Continual Harness](https://arxiv.org/abs/2605.09998) 按照固定的步数进行自我修改，每隔一定的执行步数就让 Refiner 分析最近的执行轨迹进行自我更新；一些近期的工作比如 [PILOT](https://arxiv.org/abs/2608.26530) 采取了类似 Offline Self-Improvement 的做法，做成双环 Agent，一个 Agent 正常工作，另一个 Agent 在旁边持续观察和改进。

## What to Improve

RSI 的第二个问题自然便是我们到底应该让 AI 修改什么，这里又分为了两种路线，一种比较激进，从基模本身入手，直接让 AI 修改 AI 的模型权重，或者由 AI 完成整个模型训练过程，自己分析 bad case，造数据，这样就能左脚踩右脚让模型训练出更牛逼的模型；另一种做法则更加贴近现实，直接对模型进行自我迭代太过困难，不如从 harness 环境入手，为模型搭好更好的脚手架，而从 harness 出发，能做的东西就多了，可以做提示词的自我迭代、skill 的自我迭代，还可以让 AI 改 Agent 架构，既贴近现实又能有肉眼可见的效果，而做这个领域的工作也有不少：

| 论文 | 会议 | 修改对象 |
| --- | --- | --- |
| [Gödel Agent](https://aclanthology.org/2025.acl-long.1354/) | ACL 2025 | Agent 自身逻辑与代码 |
| [GEPA](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) | ICLR 2026 | Prompt |
| [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) | ICLR 2026 | Agent 源代码、工具、执行机制 |
| [Hyperagents](https://arxiv.org/abs/2603.19461) | NeurIPS 2026 | Task Agent + Meta Agent |
| [AutoSaddler](https://autosaddler-projectpage.github.io/) | NeurIPS 2026 | Prompt、Tool、Middleware |
| [Skill-Pro](https://proceedings.mlr.press/v306/mi26d.html) | ICML 2026 | 可复用 Skill |

以 ICLR 2026 上的 [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) 为例，DGM 让 Coding Agent 自己修改自己的代码，每一轮从历史 Agent 版本库中选择一个 Agent，让它修改自身代码，再通过 SWE-bench 等 Benchmark 评估新版本，新版本也可以参与下一轮的自我修改。

![](./images/03.webp)

至少从实验结果上看，它确实从很多个方向修改了自己：

- 文件读取工具：支持更加细粒度的按行读取。
- 文件编辑工具：支持更精确的字符串替换。
- Context Management：长上下文管理与历史信息压缩。
- Peer Review：引入代码审查机制。
- Agent 自身解决任务的工作流程。

除了修改代码，另一种做法便是修改提示词，比如循环迭代 Skill，ICML 2026 上的 [Skill-Pro](https://proceedings.mlr.press/v306/mi26d.html)的思路，便是让 Agent 从执行经验中提取可复用的 Skill，而不是每次遇到类似任务都重新推理，基本流程如下：

- Agent 执行任务并收集 Trajectory。
- 从执行经验中提取可复用的操作策略。
- 对 Skill 进行验证、优化和维护。
- 后续任务根据当前状态调用合适的 Skill。
- 根据新的执行反馈继续更新 Skill Library。

## How to Improve

第三个问题便是如何更好的修改自己，最直接的做法自然是看 trace，让 AI 分析找出问题，下一轮修正，这也是最主流最直观的修改方法，除了完全放权的自由修改，另一种做法便是结构化变异，比如 [AutoSaddle](https://arxiv.org/abs/2608.23041) 认为即使给 Coding Agent 完整的 harness 修改权限，它仍然倾向于修改 Prompt，而不是修改系统架构，于是作者将 harness 的修改定义为两类变异操作：

- Capability Patch：增加工具、修改工具参数、修复工具实现、修改基础设施、修改 Agent Loop
- Steering Patch：增加 Prompt 规则、修改已有规则、修改工具描述、增加 Hook 引导

我们能发现这种思路其实有点像 fuzz 里的变异算子，一个是用 Mutation Operator 规定不同类型的 Harness 修改操作，另一个是用 Mutation Strategy 决定不同进化阶段应该优先采用哪类修改操作。

此外 [Agent Symbolic Learning](https://arxiv.org/abs/2406.18532) 用了和传统神经网络训练很相似的方法，作者认为直接将整个 Trace 交给 LLM 进行反思，缺乏对不同组件之间依赖关系的建模。因此，他们将 Agent 表示为一个由 Prompt、Tool 和 Workflow 构成的计算图，模拟梯度反向传播的过程进行优化。

![](./images/04.webp)

具体来说，整个过程分为四步：

1. 正常执行 Agent，记录每个节点的输入、输出、Prompt 和工具调用。
2. 对最终任务结果进行评价，生成自然语言形式的 Loss。
3. 从最后一个节点开始反向分析，将下游节点的反馈逐步传递给上游节点。
4. 根据每个节点得到的 Language Gradient，分别优化 Prompt、Tool 和 Pipeline。

例如，如果最终报告生成失败，系统不仅分析报告生成 Agent 自身的问题，还会向前追溯，分析信息收集 Agent 是否提供了充分的信息、规划 Agent 是否进行了合理的任务分解，因此将无结构的全局反思转化为了沿组件依赖关系进行的结构化反馈传播。

不过在这个问题上也有一些比较新奇的工作，比如 NeurIPS 2026 上的 [Hyperagents](https://arxiv.org/abs/2603.19461) 将”如何更好的修改自己”也当作一个可以不断优化的问题：

![](./images/05.webp)

同样是分为外环的修改 Agent 和内环的工作 Agent，修改 Agent 可能发现自己提出的修改缺乏有效验证，于是修改自己的工作流程，使下一代修改 Agent 在提出修改之前先分析历史实验结果，让系统不仅学习如何更好地完成任务，还在学习如何更好地改进自己。作者在 Coding、论文评审、机器人 Reward Design、数学解答评分等不同任务上进行了实验，并研究了自我改进机制的跨领域迁移，证明了自己的方法具有较好的跨领域迁移能力。

## How to Evaluate

第四个问题可以算是 RSI 中最难回答的问题——对于一次修改如何判断这到底是负优化还是正优化呢？对于有 benchmark 的场景，这个问题倒是还能给出直接了当的答案，我的跑分比之前高，自然是正优化，但如果没有现成的 benchmark，回答就变得异常难开口了，况且哪怕论文最终通过 benchmark 证明整个 RSI 框架有效，也不代表 RSI 在实际运行中能够判断每一次修改是否有效。

除了用 benchmark 比得分，一种主流的做法是用想优化的目标任务进行实际测试，比如 [HarnessLens](https://arxiv.org/html/2608.27311) 认为即使新 harness 的得分提高了，也需要判断这个收益是否真的来自本次修改，于是设计了两套机制：

- **Behavior-aware Task Selection：** 根据修改涉及的组件和目标行为，选择相关任务，而不是随机选择测试集。
- **Attributable-evidence Gating：** 比较新旧 Harness 的执行轨迹，确认被修改的组件实际参与了执行，而且观察到的行为变化能够支持收益归因。

通过针对性的对任务进行测试来判断这是否是一次好的效果。

[Self-Healing Harness](https://arxiv.org/html/2609.24130v1)选择了类似的思路，不要求事先准备一个完整 benchmark，而是将 Agent 在实际执行中遇到的历史案例逐渐积累为一个 Evaluation Corpus，其中包含两类案例：

- **Failure Cases：** 历史上执行失败的案例，用于判断修改能否解决问题。
- **Protected Cases：** 历史上执行成功的案例，用于判断修改是否破坏原有能力。

于是在完全不需要现成 benchmark 的情况下，Agent 通过在真实执行过程中不断积累设计了一套属于自己的完整测试用例。

还有一些 Online Self-Improvement 的工作则完全回避了这个问题，比如 [Exo](https://arxiv.org/html/2611.00463)和 [BoxBox](https://arxiv.org/html/2611.09218v1) 都只强调修改后的代码仍然能够正常运行、当前任务状态能够继承、修改失败能够恢复，自我修改不会导致整个系统崩溃，因此他们更多的是强调自我修改的运行时可靠性，而不是证明自我修改具有正向收益。

## How to Evolve

最后是这个终极问题，我们到底如何实现 AI 的自我进化呢？我认为这个问题可以分为两个维度：

- **知识层面的进化：** 将前过去成功和失败的执行经验沉淀为 Skill 和工具，使下一轮能够快速复用已有经验，避免重复探索，将更多时间用于尚未解决的目标。
- **能力层面的进化：** 根据执行反馈不断识别系统瓶颈，主动修改任务调度、上下文管理、工具实现乃至整体 Agent 架构，让 Harness 更适配当前模型和任务环境。

前者更多是让 Agent 知道如何解决一类问题，后者则是让 Agent 拥有更好的解决问题的机制。

知识层面的进化比较通俗易懂，为某些特定的场景定向生成或者优化 skill 其实就是知识层面的进化，2023 年的时候 [Voyager](https://arxiv.org/abs/2305.16291) 就提到可以让 Agent 在 Minecraft 中持续探索，将成功的执行经验封装为可执行的 JavaScript Skill 并存入 Skill Library，随着探索的深入，Agent 可以检索、复用和组合已有的 Skill，从而完成更加复杂的任务。

当然了，一个自然而然的问题是经验是具有时效性的，过去的经验放在今天反而可能成为副作用，比如 [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) 就提到 Agent 在不断总结经验的过程中可能反而丢失了原本有价值的细节，于是采用增量式的 Delta Update，对已有知识进行局部更新，并通过去重和整理维护知识库，而不是每次都重新生成整份上下文。因此，知识层面的进化不仅涉及如何从 Trace 中提取经验，还涉及如何管理经验的生命周期：哪些知识应该保留，哪些知识需要更新，哪些知识应该被遗忘，以及如何在新的任务中选择和组合已有知识。

而能力层面的进化其实面临着更有趣也更有挑战性的问题，我们的 Agent 新增了能力，但这些能力真的都是有效的吗，如果采用线性迭代，每次都基于上一次修改得到的 Agent 继续优化，会不会陷入局部最优的问题呢？一次错误的优化会不会影响后续所有的迭代呢？于是 [DGM](https://arxiv.org/abs/2505.22954) 采用了类似生物进化的思路，不只维护一个不断被修改的 Agent，而是通过 Archive 保存不同历史版本的 Agent，每轮根据历史版本的性能和探索情况选择一个 Parent Agent 进行自我修改，从而形成一棵不断扩展的进化树。有趣的是，DGM 并不会直接抛弃所有负优化的版本，因为从长期来看，一次暂时降低性能的修改也可能为未来的改进提供基础，而当前得分最高的 Agent 也不一定拥有最大的进化潜力。

后来[HGM](https://arxiv.org/abs/2510.21614) 进行了更加深入的研究，认为 Agent 当前的能力与它未来的自我进化潜力可能并不一致，提出了 Clade-level Metaproductivity（CMP）这一指标，通过一个 Agent 的后代版本的表现来估计从该 Agent 出发继续进化的潜力，而不是仅仅根据当前 Agent 的 benchmark 得分决定下一轮的进化方向。

## RSI in Pentest Agent

回顾完 RSI 在整个 AI 领域的发展，现在我们回到本文的标题——渗透智能体的 RSI 离我们还有多远？

将 RSI 引入渗透智能体，核心其实是回答两个问题：这是知识上的进化还是能力上的进化，知识上的进化其实很多师傅已经不知不觉的在实践了，让 AI 不断沉淀过去的经验打包成 skill 其实就是知识上的进化，而难以实现的其实是能力上的进化，如何让渗透智能体自我迭代越来越强，其实第三届腾讯 AI 渗透比赛初赛的冠军 [sapper-v2](https://github.com/N1nEmAn/sapper-v2) 算是给出了一种思路，通过生成不同的角色来实现能力上的进化。

不过这里有一个值得思考的问题，假如我们让一个 Agent 不断执行任务，将过去的经验全部沉淀为 Skill，随着时间的推移，它所拥有的 Skill 从 10 个变成了 100 个，再变成 1000 个，我们真的能认为这个 Agent 在不断变强吗？我们人类在学习的过程中，并不是简单地记忆自己过去做过的每一道题，而是从不同题目中抽象出共性，形成一种能够解决未知问题的能力。如果 Agent 只是不断地积累过去的经验，那么这种所谓的进化更多的是知识储备的增长，而不是能力本身的增长。

同样的，能够修改自身的 Harness，也不代表 Agent 就拥有了自我进化的能力。一个 Agent 可以不断增加新的角色、新的工具和新的工作流程，但如果我们无法证明这些修改能够改善它在未知任务上的表现，那么这个过程仅仅是 Self-Modification，而不是 Self-Improvement。因此，衡量一个渗透智能体是否真正实现了自我进化，关键不在于 skill 或者代码上的修改，而是它是否能够将过去的经验转化为能够泛化到未知任务上的能力。

在之前打字节的 AI 渗透比赛的时候，我们其实也进行了一次 Offline Self-Improvement 的 Harness-RSI 的实践，在模型不变的情况下，通过多轮自动化迭代提升 Agent 在未知任务中的泛化能力。虽然整体的流程和 Offline Self-Improvement 的经典做法双环 Agent 类似，内环 Agent 负责任务执行，外环 Agent 负责迭代优化，看起来好像和我们平时让 AI 分析 trace 做优化类似，但最后我们的分数比较高，我认为大概是几个原因，一是我们做了和 [AutoSaddle](https://arxiv.org/abs/2608.23041) 类似的设计，保持核心架构不变，鼓励 Agent 从知识和能力两个角度做自我进化，二是我们把 trace 也当作了一种可以优化的目标，一个 Agent 能够获得什么样的反馈，很大程度上决定了它能够进行什么样的改进。如果执行过程中存在大量不可见的信息，那么外环 Agent 的问题分析也必然存在局限，所以可观测性本身就是 Agent 系统中一个容易被忽视的能力，在迭代的过程中我们鼓励外环的 Agent 修改内环 Agent 的执行策略，让每一轮执行我们都有了更多且更清晰的 trace 以供分析，最后便是用了类似 [Self-Healing Harness](https://arxiv.org/html/2609.24130v1)的方法，在执行过程中生成属于自己的 Evaluation Corpus，保证我们的 Agent 在不影响过去功能的基础上多了解决新问题的能力。

当然，这次比赛仍然属于 Offline Self-Improvement ，和最 promising 的 Online Self-Improvement 比还有很大的差距，想要让渗透智能体真的在任务执行的过程中就实现知识和能力的双重进化还面临着很大的挑战，毕竟很多时候，AI 可能会越改越糟糕，所以，渗透智能体的 RSI 离我们还有多远？

如果所谓的 RSI 只是让 Agent 不断积累经验、修改 Skill，或者根据 benchmark 的结果不断优化自己的 Harness，那么其实我们已经能够做到这一点了。但如果我们所期待的是一个能够在真实环境中持续学习，自主意识到自身能力的不足，判断每一次修改的价值，并将过去的经验转化为解决未知问题的能力，同时保证整个进化过程始终处于可靠的安全边界之内的 Agent，那么我们还有很长的路要走。如今 AI 已经拥有了修改自身代码的能力，但能够修改自己，与知道如何让自己变得更强，仍然是两件截然不同的事情。或许 RSI 真正令人着迷的地方也正在于此：我们已经逐渐解决了如何让 AI 改变自己的问题，而接下来真正需要解决的，是如何让 AI 学会成长。
