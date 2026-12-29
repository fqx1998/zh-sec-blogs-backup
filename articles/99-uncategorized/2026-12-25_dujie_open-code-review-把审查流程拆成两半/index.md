---
title: open-code-review 把审查流程拆成两半
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/133.html
published_at: '2026-12-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 一个 61100 星的开源代码审查工具，用确定性工程管住文件选择和定位，把上下文判断交给模型
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:35c3951134c0b65f038598695d88bac9862214dfd2cd3629190e76ac84fbb945
---

> **原文标题**：open-code-review 把审查流程拆成两半
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/133.html>
> **发布日期**：2026-12-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月25日·6 分钟

一个 61100 星的开源代码审查工具，用确定性工程管住文件选择和定位，把上下文判断交给模型

[![open-code-review 把审查流程拆成两半](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-133.webp)

约 1,800 字6 分钟

打开 alibaba/open-code-review 的 GitHub 页面，先看到几个硬数字。这个仓库建于 2026 年 5 月 18 日，主语言 Go，用 Apache 2.0 协议开源，到 12 月 25 日已经有 61100 颗星、4723 次 fork 和 329 个未关闭的 issue，最后一次推送停在北京时间 19 点 28 分。仓库标签里列着 agent、agent-skills、code-review、harness 和 repository-level-context。README 交代了它的来历，工具脱胎于集团内部用了两年的 AI 代码审查助手，期间服务数万名开发者，标出数百万个代码缺陷，经过大规模生产验证后才开源出来。

我关心的是它怎么把 AI 审查里最容易飘的那几步摁住。README 把通用 Agent 做代码审查的毛病归纳成三条，大改动时只挑部分文件看，报告的行号和实际代码对不上，同一套提示词换几个字结果就忽好忽坏。这三类情况在 CI 里都常见，尤其第二条，定位一漂，评论再多也没人愿意逐条去翻。项目的判断很直接。纯靠语言驱动，流程就少了硬约束。于是它把架构写成确定性工程加 Agent 的混合体，两边各管各擅长的事。

确定性那半边先管入口。哪些文件进审查、哪些被过滤，由代码精确决定，不留给我模型临场发挥。相关文件还会被捆成一个审查单元，README 举的例子是 message_en.properties 与 message_zh.properties，两个文件放进同一个 bundle，每个 bundle 跑一个独立上下文的子 agent。大改动因此能拆开并发处理，上下文也不会被无关文件撑满。

确定性那半边还管命中与定位。规则匹配改由模板引擎按文件特征派发，模型注意力被收窄，比在提示词里罗列一堆要求更可预测。外部定位与反思模块单独负责校正 AI 反馈的行号和结论。内置多语言规则集覆盖空指针、线程安全、XSS 和 SQL 注入几类常见问题，也支持自定义规则加路径过滤，把注意力指到具体目录。

模型那半边只做它需要动态判断的事。README 提到两处调优。提示词针对审查场景改过。工具集则从生产环境的 tool-call 记录里提炼，统计调用频率、单工具重复率，还有新工具对整条调用链的影响，最后挑出一套专用于审查的工具，比通用 Agent 的工具包更稳定。Agent 可以读完整文件、搜代码库、翻同批其他改动，给出精确到行的结构化评论，不必只盯着 diff 表面。ocr scan 则负责没有有效 diff 的场景，对整个代码库或指定目录做全文件扫描，用来摸陌生项目。

审查范围的划分也写在 CLI 里。ocr review 直接跑工作区里 staged、unstaged 和 untracked 的全部变化；ocr review --from main 看当前分支相对 main 的分叉后改动，--to 缺省指向 HEAD；加上分支范围则走 merge-base 模式，也能用 ocr review --commit 加哈希只看单次提交。中断之后先跑 ocr session list 找会话编号，再带 --resume 续上。要交给别的 AI 工具接续处理，可以用 ocr review --format json --output result.json 落一份结构化结果。安装前置条件不复杂，Windows、macOS、Linux 都支持，Git 要 2.41 以上，CLI 用 npm install -g @alibaba-group/open-code-review 装好，另有安装脚本、GitHub Release 二进制和源码编译几条路。范围选择也有代价，workspace 模式会把 staged、unstaged 和 untracked 的变化一起收进来，没写进 .gitignore 的临时文件和构建产物同样会被送审，跑之前得先把工作区收拾干净。

用起来的分叉点在认证。Native 模式对应 open-code-review 这个 skill，需要自己跑 ocr config provider 和 ocr config model 配好模型端点，兼容 OpenAI 与 Anthropic 接口，交互界面会引导选内置或自定义 provider、填 API key、选模型并测试连通性。Delegation 模式对应 open-code-review-delegate，直接借用宿主 coding agent 已有的模型和登录态，用 ocr delegate preview 和 ocr delegate rule 先预览范围与规则。这套模式下 OCR 提供文件选择、规则解析、覆盖要求和结构化报告这些护栏，分析、定位和汇报交给宿主 agent。README 特意提醒，宿主订阅不会自动变成 native 模式的 API 凭证，想省这一步就老实走 delegation。适配的宿主包括 Claude Code、Codex、Cursor、Google Antigravity、Kimi Code 和 OpenCode。

质量怎么验，项目给了可查的办法。它用 AACR-Bench v2.1 在多个语言的真实开源 PR 上评测，把开发者评论和多个模型生成的评论一起清洗，由高级工程师交叉核对缺陷标注，再用 Claude Sonnet 5.5 当裁判模型。五项指标各有分工，F1 看精确率与召回率的调和平均，Avg Time 关系 CI 流水线的等待时长，Avg Token 直接影响 API 账单。数据集在 Hugging Face 上公开，README 却没有贴出具体分数，只把榜单放在官网，所以好不好用还得看自己那套代码跑出来的结果，这一点我不替它下结论。

集成面铺得比较开，GitHub Actions、GitLab CI、GitFlic CI 和 Gerrit 都有接法，另有 MCP Server 用外部工具扩展审查 agent，OpenTelemetry 做观测，以及能在浏览器里回放审查会话、把评论标成已修或忽略的 Session Viewer。标记之后，这些评论在处理 findings 时会隐藏，记下来的判断还能接着用。Delegation 模式省掉了单独配置 provider，却省不掉宿主 agent 自身的认证、调用限制和费用，README 把这句话也写在了前面。文档里还留了个不大但真实的边界，ocr session list 的缓存失效只做到尽力而为，如果只改了大型 journal 中间一段而文件大小、时间戳和首尾采样都没变，列表可能显示旧摘要，删掉仓库 session 目录下的 .ocr-list-v1.cache 才能在下一次重建。肯把这种边角写进 README，比多写几句夸赞更有用。

我的判断是，这套东西值得看的地方在于分工。把文件覆盖、分组、规则命中这些必须稳定的步骤交给代码，把读上下文和写结论留给模型，比单纯堆提示词更经得起改动变大。真要接进日常流程，我倾向先从 delegation 模式跑起，看清它报出来的行数和误报比例，再决定要不要单独配模型端点；行级定位再准，也得有人对照源码核一遍。

素材来源

[alibaba/open-code-review 仓库](https://github.com/alibaba/open-code-review)
[Open Code Review 官网](https://open-codereview.ai)
[AACR-Bench 数据集](https://huggingface.co/datasets/Alibaba-Aone/aacr-bench)

✿

感谢阅读，希望这篇记录对你有用。
