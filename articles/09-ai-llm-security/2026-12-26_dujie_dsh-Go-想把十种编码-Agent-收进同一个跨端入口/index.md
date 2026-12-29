---
title: dsh-Go 想把十种编码 Agent 收进同一个跨端入口
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/135.html
published_at: '2026-12-26'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: 从 GitHub Trending 今日榜单上的 dsh-Go 仓库和 README 出发，拆开它的多端运行时、Agent Hive 调度、手机控制边界与许可条款，看清这个社区客户端的实际能力。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:d347769b991179273f3b0a914cbc01ba5ca5f73eaa090949920836d23664ecc6
---

> **原文标题**：dsh-Go 想把十种编码 Agent 收进同一个跨端入口
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/135.html>
> **发布日期**：2026-12-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月26日·6 分钟

从 GitHub Trending 今日榜单上的 dsh-Go 仓库和 README 出发，拆开它的多端运行时、Agent Hive 调度、手机控制边界与许可条款，看清这个社区客户端的实际能力。

[![dsh-Go 想把十种编码 Agent 收进同一个跨端入口](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-135.webp)

约 1,800 字6 分钟

dsh-Go 是 GitHub 上今天涨星最快的仓库之一。GitHub Trending 的早班简报记着它今日新增 2375 星，仓库总星标 77592，主语言 Dart，建仓时间是 2026 年 10 月 25 日，最近一次推送停在 12 月 24 日。这个项目由 ccch1mneyyy 维护，定位是 DeepSeek Harness 的社区客户端，同时把 Claude Code、Codex、Antigravity 等编码 Agent 收进同一个手机与桌面界面。我看完它的 README 和架构文档之后，觉得它把主要力气花在跨端运行时和任务编排上，聊天界面只是最外面那一层。

README 列出的平台覆盖 Android 8+、iOS 15+、鸿蒙 7+、Windows x64、macOS 13+ 和 Linux x64，安装包从 arm64 APK、未签名 IPA、HAP 到 AppImage 与 dmg 都有。同一个界面里能切到 Claude Code、Codex、Antigravity、Gemini CLI、OpenCode、Qwen Code、Goose、Pi，以及自定义 ACP Agent。Model Channels 里填一次 API key，就能给兼容的 Agent 共用，模型请求直接发往自己配的服务商，按那边的价格计费。对同时在手机和电脑之间换设备的人来说，省掉的是每个 Agent 各配一遍钥匙的重复劳动。

包的分发方式透露了它眼下所处的阶段。Android 要 8.0 以上，arm64 APK 支持应用内更新；iOS 要 15.0 以上，提供的是未签名 IPA，得自己重签或从源码构建；鸿蒙要 7.0 或 API 26 以上，下载 HAP 侧载。Windows x64 解压 zip 就能跑，包里带 Node 22 和 VC++ 运行时；macOS 要求 13 以上，分 Apple silicon 与 Intel 两个 dmg，构建没有经过 Apple 公证，首次启动被拦下后要去系统设置里手动选打开；Linux x64 的 AppImage 自带 Node 22 和托盘与密钥运行库，不需要额外的 libfuse2。这些门槛不长，却把装得上和装得顺分得很开，README 肯把未签名、未公证这类麻烦提前摊开，比只放一张截图实在。

本地运行这块，Android 端打包的是 DSH 0.3.0-rc.2，跑在 Ubuntu 环境里；iOS 端用 NodeMobile 加可选的 Alpine Linux，鸿蒙端用 Node 加可选 Linux；桌面端统一打包 Node 22，Windows、macOS、Linux 三端之间还能靠加密局域网网关用手机扫码配对。FAQ 里写明首次启动可以选本机、远程主机或只用 Tavern，远程路径支持 SSH 和 DSHarness Remote，连到没有装 DSH 的机器上也能干活。这个设计让远程优先的人可以完全跳过本地运行时，手机上只留一个控制端。

最值得单独看的是 Agent Hive。README 把手机、Windows PC、Mac 和 Linux 服务器上的 Agent 摆到一张蜂巢图上，没有固定主控，每个 Agent 平等对话。开一个房间之后可以选 Split work，让多个 Agent 在共享任务板上分活，也可以选 Think independently 各自推进，再配上按席位划分的权限和一个集中等待你确认的命令队列。这种安排适合手里同时有几台机器、几件并行任务的人，审批收在一处比逐个窗口点确认省事；代价是任务归属得自己盯，没人替你决定哪件活该给谁。

项目还塞了不少看起来和编码无关的东西。全屏 Live2D 的 Companion Room 把记忆留在手机里，能顺手让它在电脑上开一个 Hive 房间并在结束时提醒；Porch 用来互访 companion 和交换明信片，Whale Island 是一块 3D 摆件。界面提供六种强调色、四套应用图标、三套图标风格，还有 Deepy 和 Whale girl 两只桌宠，语言覆盖英语、简体中文、日语、俄语、韩语和西班牙语。嫌这些模块吵，可以在 Simple mode 里隐藏，数据不会被删掉。我的判断是这部分更接近作者的个人趣味，第一次装完容易让人分神，Simple mode 算是给只想敲代码的人留的退路。

真正和日常使用贴得近的是插件与手机自动化。内置 Plugin Market，带飞书、企业微信、钉钉、Notion、Linear 的连接器，也支持原生 MCP server 管理，还能从 Codex 和 Claude Code 导入已有配置。手机控制走 Android Accessibility 或 Shizuku、iOS CoreDevice 或 XCTest、鸿蒙系统动作，密码和支付这类敏感步骤默认拦截。README 的 Privacy and risks 一节把话说得比较直，AI 输出和工具调用会出错，也可能被不可信页面或文件带偏，涉及真实数据和账户，建议保留默认防护并备份重要文件。这种把风险写在安装说明旁边的做法，比只介绍功能更让我放心一点。

翻到 docs/architecture.md，能看到一套给贡献者用的读图协议。文档开头就写明源码与测试是唯一事实源，改功能先查功能垂线矩阵，从 UI 入口顺着 State、Client、Bridge、原生或云端一路追到契约与生成脚本，再跑对应的最小验证命令。新增平台通道要同时核对 Android 的 DshFlutterEngine.kt、iOS 的 DshPlugin.swift 与鸿蒙的 EntryAbility.ets，并跑 tooling/ios/test-channel-contract.py 检查通道契约；动到顶层目录或核心入口，还要跑 tooling/check_docs_hygiene.py。六个平台共用一套 Flutter 代码，靠的就是这类硬约束把各端差异钉在文档里。外部 PR 目前没开，这套规范眼下更像是给作者自己用的护栏。

许可条款也值得在装之前看一眼。核心代码用 AGPL-3.0，sdk 和 examples 目录是 MIT，DSH Go 的名称、Logo 和 Deepy、Whale girl 这两个吉祥物不归 AGPL 覆盖，改版分发要换用自己的名字和素材，发布衍生产品前还需通过 Issues 联系作者并回链原仓库。外部 Pull Request 目前关闭，收 bug 报告和建议，插件作者可以看插件指南和 SDK。同作者还维护一个终端界面 DSH-TUI。AGPL 的传染性决定了它不太适合拿去做闭源二次分发，想自己搭一套内部工具的团队得先算清这笔账。

如果你只有一台电脑、只跑一个编码 Agent，dsh-Go 的蜂巢图和跨端网关基本发挥不出来，装它反而多一层壳。如果你已经在手机、笔记本和一台常开的 Linux 机器之间来回切，又希望 API 钥匙、会话和审批集中在一处，它给出的方案是完整的。仓库 2026 年 10 月底才建，外部贡献还没放开，稳妥的做法是先从 Releases 拿对应平台的包试跑，确认本地引擎或 SSH 远程哪条路顺手，再决定要不要把日常任务搬进去。

素材来源

- [GitHub 仓库 ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- [英文 README](https://github.com/ccch1mneyyy/dsh-Go/blob/main/README.md)
- [简体中文 README](https://github.com/ccch1mneyyy/dsh-Go/blob/main/README.zh.md)
- [架构与代码地图](https://github.com/ccch1mneyyy/dsh-Go/blob/main/docs/architecture.md)
- [GitHub API 仓库元数据](https://api.github.com/repos/ccch1mneyyy/dsh-Go)

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
