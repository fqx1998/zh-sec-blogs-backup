---
title: cursor/plugins 把六百零七个插件排进一张清单
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/150.html
published_at: '2026-12-31'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- ' 独立开发'
summary: 今天新增 2574 星的项目把插件规范、目录清单和自动合并条件全写进一个仓库。表格里 590 个第三方目录共用一套 manifest 与只读验证门槛，读它的 README 比逐个装插件更划算。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:571f96436e11ea0cbdad8e52a35b61c5ad25243c379a935cdf608dca5f5c2a56
---

> **原文标题**：cursor/plugins 把六百零七个插件排进一张清单
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/150.html>
> **发布日期**：2026-12-31 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月31日·6 分钟

今天新增 2574 星的项目把插件规范、目录清单和自动合并条件全写进一个仓库。表格里 590 个第三方目录共用一套 manifest 与只读验证门槛，读它的 README 比逐个装插件更划算。

[![cursor/plugins 把六百零七个插件排进一张清单](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-150.webp)

约 1,800 字6 分钟

GitHub Trending 今天的榜单里，cursor/plugins 新增 2,574 颗星，总星标 32,613，语言标记为 TypeScript。仓库描述只有一句，Cursor plugin specification and official plugins。点开 README 会发现，这里几乎没放多少可编译的代码，主体是一张 607 行的插件表，外加一份写给提交者的合并规则。我更愿意把它当成一份带校验流程的插件索引来看，星标涨得快，靠的是表里那些真实可用的入口。

把 README 表格按列数一遍，607 条里 590 条指向 third_party/ 下的目录，剩下 17 条放在仓库根目录。分类一栏里 Integrations 占 574 条，Developer Tools 16 条，Productivity 10 条，其余 7 条分散在 Utilities、Research 等小类。作者一栏有 600 条写着 Cursor，另外 4 条来自 Eric Zakariasson，Lauren Tan、Dylan Gattey 和 Artlist 各 1 条。这个分布说明仓库的重心在连接外部服务，而表头把 description 明确标成 from marketplace，意味着每一行都要和机器可读的清单对得上。

根目录的 17 个插件更能看出维护者想让 Agent 干什么。teaching 归在 Utilities，描述是技能映射、练习计划和学习复盘。continual-learning 由 Eric Zakariasson 提交，做的是按对话记录增量更新 AGENTS.md，只保留高信息量的要点。pr-review-canvas 把 PR 差异按重要程度排成审查画布，docs-canvas 把文档渲染成可浏览的画布，orchestrate 则把大任务拆给并行的云端 Agent，分规划、执行、验证和交接几步。advisor 的用途更直接，在重大改动前、卡住时和宣布完成前，先去问一个更强的模型。

同一张表里还有几处值得对照。thermos 做的是分支审查，写明包含深度正确性与安全核查、严格的代码质量评分、并行子 Agent，以及可选合并就绪流程。cursor-team-kit 收的是团队内部工作流，覆盖 CI、代码评审、发布、本地自动化和验证。agent-compatibility 用命令行扫描仓库兼容性，再让 Agent 对照现状核对启动、校验和文档。ralph-loop 用自引用的迭代循环推动任务，create-plugin 负责脚手架和校验新插件，cursor-sdk 则面向 TypeScript SDK 写应用、脚本和自动化。把这些名字摆在一起看，根目录更像维护者自己用来打磨 Agent 工作方式的试验台。

cli-for-agent 我会先装，它同样出自 Eric Zakariasson，README 列出的要点有非交互参数、带例子的分层帮助、管道、可读报错、幂等和 dry-run。我拉了它的 .cursor-plugin/plugin.json 核对，字段里 version 是 1.0.0，license 是 MIT，category 写成 developer-tools，skills 指向 ./skills/，keywords 列了 cli、command-line、agents、automation、terminal、flags、help，author.name 是 Eric Zakariasson。这些字段不多，却把安装时该关心的东西摊开了，谁写的、什么许可、带不带技能目录，一眼能查。

仓库结构章节给了一棵目录树，根目录 .cursor-plugin/marketplace.json 负责列出全部插件，每个插件目录自己带 .cursor-plugin/plugin.json，下面可以放 skills 里的 SKILL.md、rules 里的 .mdc 文件、mcp.json、README.md、CHANGELOG.md 和 LICENSE。marketplace.json 的 owner 写着 Cursor 和 [plugins@cursor.com](mailto:plugins@cursor.com)，元数据把项目描述为 developer tools、framework rules、MCP integrations 和 agent skills 的市场，plugins 数组的每项只有 name、source 和 description 三个键。README 表格与这三个键一一对应，改一处就得改另一处，这也是后面自动合并条件里要求描述一致的原因。

真正决定仓库吞吐量的，是 Auto-merging new third-party plugins 这一节。工作流 .github/workflows/auto-merge-new-plugins.yml 允许在没有人工评审的情况下合并拉取请求，前提相当细。改动只能新增一个 third_party/<name>/ 目录、在 marketplace.json 加一条、在 README 表格加一行，不能编辑或删除任何其他文件。新目录里只允许 plugin.json、mcp.json、README.md、CHANGELOG.md、LICENSE 和 assets/ 下的图片，不许符号链接或可执行文件，不许带 skills、rules、hooks、commands、agents，所有 MCP 服务器都必须是固定的 https 地址而不能是本地命令。

第三方目录里挑几个看用途，差异也挺直观。playwright 负责在真实浏览器里导航、点击、截图和测试，github 管仓库、issue、拉取请求和 Actions，google-search-console 查搜索表现、检查网址和管理站点地图，excalidraw 能直接在对话里画并导出手绘草图。feishu 和 lark 分别对应飞书与 Lark 的文档检索和消息读取，readwise 用来搜划线和 Reader 文档，mixpanel 查事件、漏斗、留存和实验。描述也有写得极长的，比如 Gopuff 那条把可下单的品类、配送时长都铺开，末尾还不忘要求用户确认后再提交订单。表格长度不齐，说明它更像汇总入口，逐条精修的产品文案还得去各自的 README 看。

光有路径检查还不够，合并还要求 Validate plugins 工作流通过，并且评审机器人在头提交上贴出 plugin-review/tests 的 success 状态，且这是该状态下最新的一条。机器人做的事写得很具体，连上 MCP 服务器、列出工具、执行一次只读调用，成功时的示例描述是 Connected, listed 12 tools, read-only call passed。每次新推送都会让旧状态失效，得重新测。仓库还留了一道限制，只有 PLUGIN_REVIEW_BOT_LOGINS 变量里列出的账号才被认可，没设置之前不会有任何自动合并。想提前看结果，可以在本地跑 node scripts/check-new-plugin-pr.mjs origin/main <head>。

状态回写本身也有权限门槛。README 写明，只有对这个仓库有写权限的账号，或装在上面且具备提交状态权限的 GitHub App 才能贴状态，贡献者和来自 fork 的工作流贴不了。示例命令用的是 gh api repos/cursor/plugins/statuses/<head-sha>，带上 state=success、context=plugin-review/tests 和一条简短描述。不想直接合并也可以先在 Actions 页手动跑一次工作流，填上拉取请求编号并把 merge 关掉，看它会怎么判。这些细节对普通使用者或许琐碎，却解释了为什么 590 个第三方目录能持续进来而不把仓库拖乱。

把这几段连起来看，这个仓库的边界画得比多数插件集合清楚。能自动进来的第三方插件被限定在纯远程 MCP 连接，碰不到本地命令，也没有技能或钩子可以改编辑器行为；带 skills、rules、hooks 的那 17 个目录仍然留在根目录，改动它们需要人来看。对使用者来说，挑插件的顺序也随之变简单，先读 mcp.json 看连接地址，再翻 plugin.json 看作者、许可和 skills 字段，最后看 CHANGELOG.md 有没有持续更新。590 个第三方目录里 description 长短差别很大，有的只有一句话，有的写了一整段用法，表格本身只能当索引。

我的判断是，cursor/plugins 今天最值得读的是那套合并规则，607 个入口反倒只是结果。绝大多数条目是远端服务连接，真要装进本机之前，多花两分钟核对 manifest 和验证状态，比照着星标直接点安装稳妥。仓库末尾的 License 写明 MIT，提交者想自己照着做一套插件，也能从 create-plugin 和这份合并规则里拿到现成的模板。

素材来源

- GitHub Trending 当日榜单 <https://github.com/trending?since=daily>
- cursor/plugins 仓库与 README <https://github.com/cursor/plugins>
- README 原始文件 <https://raw.githubusercontent.com/cursor/plugins/main/README.md>
- 插件市场清单 <https://raw.githubusercontent.com/cursor/plugins/main/.cursor-plugin/marketplace.json>
- cli-for-agent 的 plugin.json <https://raw.githubusercontent.com/cursor/plugins/main/cli-for-agent/.cursor-plugin/plugin.json>
- 自动合并工作流 <https://github.com/cursor/plugins/blob/main/.github/workflows/auto-merge-new-plugins.yml>

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
