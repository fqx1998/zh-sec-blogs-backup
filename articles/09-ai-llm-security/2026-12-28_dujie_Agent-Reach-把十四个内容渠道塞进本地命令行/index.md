---
title: Agent Reach 把十四个内容渠道塞进本地命令行
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/141.html
published_at: '2026-12-28'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: 一个今日新增近两千星的 Python 开源项目，把小红书、B站、V2EX、GitHub 等渠道的读取能力收进本机一个目录，顺便把登录态和付费边界划清楚。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:e6658bb56c52ba003a4117a1431949263982d87dedcd6278dc8f616f4cafda6f
---

> **原文标题**：Agent Reach 把十四个内容渠道塞进本地命令行
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/141.html>
> **发布日期**：2026-12-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月28日·6 分钟

一个今日新增近两千星的 Python 开源项目，把小红书、B站、V2EX、GitHub 等渠道的读取能力收进本机一个目录，顺便把登录态和付费边界划清楚。

[![Agent Reach 把十四个内容渠道塞进本地命令行](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-141.webp)

约 1,800 字6 分钟

GitHub Trending 今天的榜单里，Panniantong/Agent-Reach 新增 1,913 颗星，总星标到了 126,642，fork 11,475 个，open issue 293 条。仓库用 Python 3.10+ 写成，MIT 许可，2026 年 2 月 24 日建库，最近一次推送停在 12 月 24 日。作者 Panniantong 给它的定位很短，让 AI Agent 看得见小红书、B站、YouTube、Reddit 这些地方，装好之后通过一条命令行工具读取，不额外收 API 费用。README 顶部还挂了 Trendshift 的当日榜首徽章，以及 Star History 的曲线徽章，可见这波增长在社区里已经被单独记录过。

单独看星标数容易误判它是什么。README 开头摆的是几个具体卡点。要登录才能看全的小红书笔记与评论、社交平台动态和招聘 JD，通用搜索通常只给出几行碎片；B站与 YouTube 的字幕，YouTube 视频与小宇宙播客的语音转文字，靠网页搜索拿不到；雪球行情、V2EX 帖子和完整回复、GitHub 的 issue 与 PR 评论，则需要干净的结构化文本。这个项目的做法是把这些读取能力做成 Agent 能直接调用的命令，用户用大白话提需求，比如把某条 B站视频的字幕拉出来按要点总结，或者去 Reddit 和 V2EX 看大家最近怎么评价某款工具，再整理成优缺点对比。

渠道清单是它最值得细看的部分。开源版一共列出 14 个渠道，按可用程度分成默认、可选和实验三档。默认五档里，bilibili 支持搜索、视频信息、热门和字幕，字幕需要扫码登录；v2ex 支持热门、节点、帖子与回复、用户资料，无需登录；github 支持搜仓库、读 README、读 issue 与 PR 含评论，无需登录；youtube 支持视频信息、搜索、字幕和语音转文字，转文字要 Groq 或 OpenAI 的 Key；web 提供网页搜索和网页阅读兜底，无需登录。

可选档有六个渠道，每个都标清了门槛。xiaohongshu 能搜笔记、读正文、看评论，需要登录。xueqiu 的实时行情不用登录，热帖和热股要登录。boss 搜职位和 JD 需要登录。xiaoyuzhou 播客转文字要 Groq Key。linkedin 的公开职位免登录，站内搜索要登录。reddit 搜帖子、读正文、看评论和版块需要登录。剩下 twitter、facebook、instagram 被放进实验档，README 直说平台反爬更严，可能随时失效。愿意把不确定的渠道标成实验，比一口气宣称覆盖全平台更让人放心。

安装被压成了一句话。把 docs/install.md 这个地址发给自己的 Agent，安装和升级都重复这一句。过程中 Agent 可能会请求允许执行命令，电脑里没有 uv 就先装这个命令行安装器，装完再问要不要开启可选渠道。所有渠道工具、登录态和设置都收进 ~/.agent-reach/ 这一个目录，卸载前它会先列出要删的东西，等本人确认再动手。习惯手敲命令的人也能直接用 agent-reach channels 查看渠道，用 agent-reach bilibili search "大模型" 按渠道搜，或用 agent-reach read 加链接让程序自动选渠道。仓库特别提醒 PyPI 上那个同名 agent-reach 包属于另一位开发者，想装本项目得走 GitHub Release 的 zip 配 uv tool install。

凭据边界写得比多数同类项目细。README 把只读放在第一条，只搜索和读取，不发帖、不评论、不点赞、不私信。首次用到需要登录的网站时，它从本机 Chrome 复制这一个网站的登录态到独立后台专用浏览器，原浏览器不变，不读密码库，也不弹窗，只对这台电脑开放。需要重新登录会打开专用窗口由本人完成，Agent 不代登录、不要密码。作者仍建议用小号，因为复用过来的多半是主账号，而平台可能限制自动访问。Groq 之类的 Key 不要发在聊天里，自己在终端运行 agent-reach configure groq-key 填写。

能接进哪些 Agent，README 也列了核实名单。本机开源版和云端版都支持 Claude Code、Codex、Cursor、OpenClaw 和 WorkBuddy，以及任何能跑本地命令或接 MCP 的 Agent。云端版靠远程 MCP 或自定义连接器，另外覆盖 Grok Bot、Meta Muse、Claude 的 Cowork 与桌面端和网页端、ChatGPT、Manus、Perplexity Computer。文档同时给了简体中文、英语、日语、韩语、西班牙语、葡萄牙语和阿拉伯语七个语言入口，反馈渠道则指向 Discord 社区和 GitHub Issues。对一个主要靠命令行工具拼起来的项目来说，接入面和文档面的完成度反而比功能数量更能说明维护投入。

如果完全不想碰个人账号，README 还给了另一条路。云端版 agent-reach.ai 由作者团队托管，宣称除开源版的渠道外另提供 60 多数据源，包括抖音、TikTok、微信公众号与视频号，网页端和手机端 Agent 可以通过 <https://agent-reach.ai/mcp/> 这个远程 MCP 地址加 OAuth 接入。计费方式是无订阅按量扣费，空结果、报错和 24 小时缓存复用不收费。选择哪条路取决于使用场景，本机装开源版适合已经在 Claude Code、Codex、Cursor 或 WorkBuddy 里干活的人，云端版省掉了安装和登录维护，代价是把数据托管出去并按调用付费。

仓库里还有两处容易被忽略的细节。致谢名单列了 OpenCLI、bili-cli、boss-agent-cli、yt-dlp、Jina Reader 和 Exa，说明不少渠道能力是把现成命令行工具串起来用，而非从零重写。README 末尾专门写了防骗提醒，说明这个项目没有代币、钱包连接或领取手续费活动，也提醒形似域名与本项目无关。一个开源项目需要把这类提醒写进首页，多半是因为热度上来之后误装和仿冒已经成了真问题，PyPI 同名包就是眼下最现成的例子。

我的判断是，Agent Reach 值得试，但先试不需要额外凭据的那几块。B站公开视频信息、V2EX 帖子回复和 GitHub issue 讨论三处都免登录，装完就能验证它给出的结构化文本是不是干净。等这套流程跑顺了，再决定要不要为小红书或 Reddit 交出一份登录态。实验档渠道随时可能失效，作者已经把这句话写在表格下面，这算是一种诚实的预期管理。

素材来源

- Panniantong/Agent-Reach 仓库与 README <https://github.com/Panniantong/Agent-Reach>
- GitHub Trending 今日榜单 <https://github.com/trending?since=daily>
- 安装说明 docs/install.md <https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md>
- 云端版说明 <https://agent-reach.ai/zh/guide>

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
