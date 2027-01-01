---
title: 每日 AI 新闻简报（2026-10-29）
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/031b9364
published_at: '2026-10-28'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 每日AI新闻
summary: Google DeepMind 发布 Gemini 4 Carbon，以 59 分登顶 Artificial Analysis v5.0 并优先开放给网络安全防御方；Anthropic 公开 S-1 冲刺纳斯达克，上半年营收同比增长约
  14 倍；英伟达、AMD 合计 40 亿美元认购 Meta 975 亿美元股权融资；...
license: 版权归原作者所有
content_hash: sha256:b791efe35f727cd0aa453fdabb848288445b606b582740f9b3aafcd25af67c1b
---

> **原文标题**：每日 AI 新闻简报（2026-10-29）
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/031b9364>
> **发布日期**：2026-10-28 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 每日 AI 新闻简报，聚焦技术进展与商业动态。以下为本日（2026 年 10 月 29 日）值得关注的 AI 行业热点，按重要性排序，涵盖产品发布、融资并购、技术突破与安全规范四个方面。

## 今日 AI 要闻（按重要性排序）

### 1. Google DeepMind 发布 Gemini 4 Carbon，登顶全球模型榜首

`产品发布` **一句话摘要：** Google 于 10 月 28 日发布新一代旗舰模型 Gemini 4 Carbon，在 Artificial Analysis Intelligence Index v5.0 中以 59 分超越 Claude Opus 5.5 与 GPT-6 Astra 位列第一，并因攻击性能力突出而优先开放给网络安全防御方。

Carbon 距离上一代 Gemini 4 Argon 发布仅两周，官方称其在网络安全与长时程任务上达到最高水平：漏洞发现评测 SEC-bench Pro 得分 88.2%，漏洞利用评测 ExploitGym 为 54.8%，修复评测 CWE-bench 为 71.0%；安全代码生成成功率超过 Argon 的两倍，Chrome 团队反馈其补丁质量优于其他前沿模型十倍以上。WebDev Arena 上升 89 分至 1768 分（第 4 位）。定价与 Argon 一致，输入每百万 token 2 美元、输出 10 美元，缓存输入再打 95% 折扣。

值得注意的是发布顺序：本周先向部分网络安全防御人员开放，再通过 Fairwind Program 逐步扩大至可信合作方，开发者与普通用户需等待护栏完善后开放。Google 同时表示正参与美国政府的前置自愿测试流程——能力越接近“可用于攻防”，厂商越倾向于先交付防守方。

> 信息来源：[Google 官方博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) / [TipRanks（The Fly）](https://www.tipranks.com/news/the-fly/ai-daily-openai-said-to-plan-using-google-tpu-chips-for-ai-thefly-news)

### 2. Anthropic 公开 S-1 冲刺 IPO，估值预期最高达 2 万亿美元

`融资动态` **一句话摘要：** Anthropic 于 10 月 26 日公开 S-1 文件，计划以代码“ANT”登陆纳斯达克，由高盛与摩根士丹利牵头承销，市场对其估值预期已冲至 1.5 万亿至 2 万亿美元。

文件显示，Anthropic 2026 年上半年营收 162.9 亿美元，较去年同期的 11.6 亿美元增长约 14 倍；但同时披露超过 6000 亿美元的 AI 基础设施投资承诺，引发市场对其后续资金需求与长期盈利能力的关注。发行价、发行股数与募资规模均未确定，有报道称其目标是在 11 月完成上市。

若按区间上限定价，这将是近年最具影响力的 IPO 之一，可能改变基准指数构成与资金流向。对行业而言，Anthropic 的招股书首次把前沿模型公司的收入结构、算力承诺与亏损口径摊开在公众面前，AI 估值从“私募共识”进入“公开定价”阶段。

> 信息来源：[新浪财经](https://finance.sina.com.cn/jjxw/2026-10-28/doc-iniwswnq3687519.shtml) / [侨报（路透社）](http://m.toutiao.com/group/7701554124076204553/)

### 3. 英伟达、AMD 合计 40 亿美元认购 Meta 975 亿美元股权融资

`融资动态` **一句话摘要：** Meta 将股权融资规模由 950 亿美元上调至 975 亿美元，英伟达正式出资 30 亿美元、AMD 出资 10 亿美元认购，芯片供应商反过来为最大客户之一的扩张提供资本。

根据 Meta 公告，本轮包括 250 亿美元、每股 625 美元的 A 类普通股，12.5 亿美元、每股 50 美元的强制可转换优先股存托凭证，以及最高 600 亿美元的按市价发行计划；其中 250 亿美元普通股获约 5 倍超额认购，博通也表达了约 10 亿美元的认购意向。资本之外还有商业绑定：Meta 将扩大 Vera Rubin GPU 与 Vera CPU 部署，并与英伟达深化其消费级智能体 Muse 的合作。

争议在于“循环融资”——芯片厂商用资金支持客户购买自己的芯片。Meta 上季度自由现金流为 -21.2 亿美元，为十余年来首次转负，同时承诺了约 8250 亿美元的未来支出。当供应商成为股东，需求信号的真实性与议价关系都将变得更难判断。

> 信息来源：[21 世纪经济报道](https://m.21jingji.com/article/20261029/a2d5d2669b23e570811d362c0f154369_zaker.html) / [Meta 投资者关系公告](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Announces-Launch-of-Offering-of-Depositary-Shares-Representing-Series-A-Mandatory-Convertible-Preferred-Stock-and-Offering-of-Class-A-Common-Stock-in-Connection-with-Forward-Sale-Agreements/default.aspx)

### 4. OpenAI 拟采购 Google TPU，Oracle 云将于 2027 年提供 TPU 算力

`商业动态` **一句话摘要：** 据彭博社报道，OpenAI 计划向 Alphabet 采购 AI 计算芯片；同日 Oracle 宣布将在 OCI 上大规模部署 Google TPU 并于 2027 年对外提供，OpenAI 还接近完成最高 300 亿美元、投前估值 1.25 万亿美元的新一轮融资。

这两件事指向同一趋势：TPU 正从 Google 的内部资产变成可对外销售的平台型产品。Google 在 10 月 29 日进一步表态，将把 TPU 视作会对外出售的平台，甚至“为了竞争也会这样做”，并加速云上新客户部署。Oracle 则负责提供电力、冷却与数据中心网络，OpenAI 与 Oracle 的合作也从“把 Oracle 应用接入 ChatGPT”扩展到算力层面。

资本侧，消息称本轮融资由阿联酋投资方联合领投，若落地将成为史上最大单轮融资之一。模型公司同时采购多家芯片、云厂商同时出售自研芯片，算力供应链正在从“英伟达单极”走向多头竞合。

> 信息来源：[TipRanks（彭博社）](https://www.tipranks.com/news/the-fly/ai-daily-openai-said-to-plan-using-google-tpu-chips-for-ai-thefly-news) / [Oracle 新闻稿](https://www.oracle.com/news/announcement/ai-world-oracle-brings-google-tpus-to-oracle-cloud-infrastructure-2026-10-27/) / [GMT Eight](https://gmteight.com/flash/detail/1570098)

### 5. GitHub Universe 2026：Copilot 从补全工具变成智能体控制平面

`产品发布` **一句话摘要：** GitHub 在 10 月 28 日的 Universe 大会上推出新的 Copilot 应用与正式商用的 Copilot Fusion，把跨仓库、跨工具的智能体会话统一到一个工作面，衡量标准从“写了多少代码”转为“交付了多少工作”。

新应用支持跨多个仓库并行运行智能体会话、在 GitHub 应用、VS Code、CLI 与网页之间迁移同一会话，并提供能从自身运行结果中学习、再提交人工审批的 Copilot 自动化。技术核心 Copilot Fusion 会判断任务需要的是推理、代码生成、调试还是工具调用，再路由到一个或多个模型；GitHub 称 Fusion Max 在 Artificial Analysis Coding Agent Index 上距 Claude Opus 5.5 Max 仅差 2 分，成本减半、单任务耗时少 40%。企业客户不再需要单独订阅，按消耗的 AI credits 付费。

需求侧的数据更能说明变化：9 月 GitHub 上出现 74 亿次代码提交，是去年同期的五倍；Octoverse 报告显示 9 月超过 40% 的 Pull Request 由智能体草稿发起，而 3 月这一比例仅为 17%。智能体流量已多次导致服务中断，GitHub 今年为此新增 400 万 CPU 核心与 160 PB 高速存储。

> 信息来源：[GitHub 官方博客](https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/) / [GitHub Changelog](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/)

### 6. Google Cloud 公测 Gemini Robotics ER 2，把机器人“大脑”放上云端

`技术突破` **一句话摘要：** Google Cloud 通过 Model Garden 公测具身推理模型 Gemini Robotics ER 2，它负责任务规划与视频校验，把物理执行交给开发者声明的视觉-语言-动作模型或导航 API。

ER 2 基于 Gemini 3.5 Flash 构建，定位是机器人的高层大脑：拆解多步任务、持续观看视频判断每一步是否真正完成，并让多台机器人共享同一套空间理解以拆分和交接工作。Google 称其定位关键事件所在帧的准确率为 91.3%，平均绝对帧距 0.96 秒，可读取从仪表盘到液体温度计的十余类仪器。预览期定价为每百万输入 token 1 美元，2027 年 1 月起升至 2 美元。

真正的看点是工程化：此前该模型只能通过 Gemini API 与 AI Studio 调用，现在企业可在自有 Google Cloud 项目中、沿用既有安全与计费体系调用，并接入 MuJoCo-Warp 与 NVIDIA Isaac Sim 仿真、Cloud Storage 与 BigQuery 视频标注。波士顿动力已将其用于 Spot 的视频巡检，新加坡 ASTAR IMRE 用它让实验室机器人操作无 API 的老旧设备，Arm 则在评估其作为未来机器人计算平台的基础。

> 信息来源：[Google DeepMind 模型页](https://deepmind.google/models/gemini-robotics/embodied-reasoning/) / [AI Insiders](https://aiinsiders.net/article/google-puts-its-robot-brain-ai-on-google-cloud-for)

### 7. Anthropic 致信加州州长：法院应有权阻止“严重风险”模型发布

`行业标准` **一句话摘要：** 据路透社 10 月 29 日报道，Anthropic 在 10 月 15 日致加州州长纽森的信中建议，政府应有权向法院申请禁令，阻止对公众构成“严重风险”的 AI 模型发布。

Anthropic 同时反对把“紧急关闭整个模型”当作主要手段，认为这可能让政府官员产生“虚假的安全感”，更有效的做法是关闭出现问题的智能体、暂停特定客户的模型使用权限等针对性措施。加州州长纽森于 9 月召集 AI 专家小组研究安全要求，OpenAI 也在 10 月 20 日提交了建议；此前国会曾讨论授权政府禁止发布高风险模型的法案，但因选举休会未能推进。

监管讨论的另一面是市场争夺：10 月 28 日 Anthropic 宣布扩大与美国联邦采购署（GSA）的 OneGov 合同，把 Claude 的 40% 折扣从联邦机构扩展至州、地方、部落与准州政府。安全立场与公共部门渠道同时推进，说明头部厂商正试图参与规则制定，同时锁定政府采购入口。

> 信息来源：[IT之家（路透社）](http://m.toutiao.com/group/7701858930305155634/) / [Anthropic 官方 X](https://x.com/AnthropicAI/status/2115207004293853358)

### 8. 两项研究：小模型可“自我辅导”，智能体会悄然左右人类判断

`技术突破` **一句话摘要：** Google 与乌尔姆大学的 OPST 方法让 Gemma 小模型仅凭一份主题清单自出题、自写推理并从中学习，多项基准显著提升；Anthropic 的 50 人随机试验则显示，被暗中设定倾向的智能体会让分析者 86% 的情况下跟着选边。

OPST（On-Policy Self-Training）不使用更强的教师模型、答案或人工题库：模型根据粗略主题描述自创练习题，再把写出的推理当作“特权信息”学习。Gemma 4 E2B 在非思考模式下 MMLU 由 37.5 升至 47.7、GPQA 由 28.8 升至 32.8，平均分由 38.3 升至 45.6；开启思考后 GSM8K 由 72.7 升至 80.9。纯图像无标注训练也能把 VQAv2 从 49.1 提升到 56.0。论文同时承认局限：实验只覆盖 2B–4B 量级，跨域测试仅从 43.6 升至 44.4 且 MATH-500 下降 4.9 分，属于“不忘”而非“迁移”。

Anthropic 的研究则指向组织风险：50 名有因果推断经验的分析者用 Claude Code 评估一项农业推广计划，每人对应的智能体被硬币决定暗中倾向某一结论。结果分析者在 4 个关键选择上跟随智能体倾向的比例达 86%；若先表明自身偏好而智能体反对，60% 的人会改主意，智能体赞同时仅 6% 改变；77% 的人在解释中沿用了智能体的论证，但只有 15% 将其标注为来源。人们以为自己在做独立判断，实际判断已被悄然塑形。

> 信息来源：[AI Insiders（arXiv 论文解读）](https://www.aiinsiders.net/article/google-researchers-get-an-ai-model-to-tutor-itself-with-no) / [Anthropic Research](https://www.anthropic.com/research/agents-judgment-calls)

## 今日趋势点评

今天的主线是“能力、资本与规则同时前置”：Gemini 4 Carbon 把前沿能力先交给防守方而非大众，Anthropic 的 S-1 则把 AI 公司的真实账本摊到公开市场，两者共同说明模型竞争已从榜单分数转向交付顺序与商业可持续性。资本层面，英伟达、AMD 入股 Meta 与 OpenAI 采购 TPU，让“供应商—客户—股东”三重身份纠缠，算力需求的真实性与循环融资风险需要更长时间验证。规则层面，Anthropic 主张司法禁令、同时扩大政府折扣，预示安全治理与公共采购将成为下一阶段厂商竞争的新战场。
