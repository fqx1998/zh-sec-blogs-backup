---
title: Horizon 用五套编辑档案把信息流压成一份每日简报
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/140.html
published_at: '2026-12-27'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Thysrael/Horizon 今日新增 1578 星，用可自定义的处理档案给十路来源打分、去重、限额，再生成中英双语每日简报。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:a357fdfd3c9ef26ca28f14eb24221fa5d739cee0ea97650c4508d041e84ced6c
---

> **原文标题**：Horizon 用五套编辑档案把信息流压成一份每日简报
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/140.html>
> **发布日期**：2026-12-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月27日·6 分钟

Thysrael/Horizon 今日新增 1578 星，用可自定义的处理档案给十路来源打分、去重、限额，再生成中英双语每日简报。

[![Horizon 用五套编辑档案把信息流压成一份每日简报](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-140.webp)

约 1,800 字6 分钟

`Thysrael/Horizon` 今天出现在 GitHub Trending 日榜，简报记录它主语言 Python，今日新增 1,578 星，总星标 20,287，fork 2,775。我抓了仓库 README 和当日榜单复核，数字一致。项目主页把自己的用途写成一句，用 AI 构建你专属的新闻雷达，并说明每天生成英文和中文简报。README 提供英文、简体中文、日语和法语四个版本，另有公开演示站 thysrael.github.io/Horizon/，许可证徽章标着 MIT。把它从普通聚合器里分出来的，是编辑判断被拆成了可配置的档案。

README 的 What's New 只挂了一条更新，v2.0.0 Custom Profiles，文档里还留了从 1.x 旧配置迁移的升级指南。内置档案有五个，tech-news 侧重技术动态和背景，tech-blog 抽取问题、方案与可迁移的经验，finance-news 面向市场与公司信息，ai-creator 服务内容创作选题，flightsim-news 针对飞行模拟爱好者的插件与硬件。每个档案占 `profiles/<id>/` 一个目录，固定四个文件，`profile.json` 定义输出契约，`match.md` 写路由范围，`analysis.md` 写打分标准，`enrichment.md` 写生成块的写法。复制一份目录改 Markdown 提示词和 JSON 块定义就能加新档案，不必动 Python 代码。

采集端列了十路来源，Hacker News 按分数取热门故事并带前若干条评论，RSS 与 Atom 接任意订阅并可选全文抽取，Reddit 和 Telegram 也能取公开内容与评论，Twitter 与 X 支持 Apify 或 Playwright 两种抓法，关键词搜索只走 Apify，Bluesky 公开时间线无需登录，GitHub 覆盖用户动态、发布和 Trending，另外还有 OpenBB、GDELT 与 Google News。全文抽取默认用 `trafilatura`，已包含在基础安装里，抽取失败会退回订阅摘要。来源宽并不意味着一股脑塞进简报，每条内容在进模型前都要先过档案匹配。

`docs/scoring.md` 把打分流程拆成六步。每条内容先确定档案，显式指定的直接用，缺省或设为 `auto` 时由模型按各档案的 `match.md` 自动挑，也可以给候选列表缩小范围。`analysis.md` 按 0 到 10 分评价并返回分数、理由、一句话摘要和标签，内置 tech-news 的刻度写得相当直白，9 到 10 分给重大版本或突破，7 到 8 分给有分量的技术深度文章，5 到 6 分给有用但不紧急的改进，3 到 4 分是常规更新，0 到 2 分归为噪音。模型调用失败会指数退避重试，返回结构不合要求只允许一次修复，修不好就把分数留空，不让一条坏响应中断整轮采集。

分数只是入口，真正决定篇幅的是后面两道闸门。README 的最小配置给 tech-news 设了 `threshold` 7.0 并打开 `topic_dedup`，评分文档里的示例把它抬到 8.0，也可以填 `null` 只打分不过滤。过滤之后由 `src/processing/selection.py` 里的 `DigestSelector` 按档案做主题去重，再套分组配额和总量上限。示例配置把 `max_items` 定在 20，ai 组和 finance 组各限 5 条，未分组的默认组只留 3 条，顺序是先按档案过滤、再均衡配额、然后进入内容扩写。这套限制解决的是常见毛病，某个高产出来源把整份简报占满，其他订阅连露面机会都没有。

配置层面还有几处替人挡坑的设计。README 特别说明 `api_key_env` 填的是环境变量名，真正的密钥写进 `.env`，`data/config.json` 里任意字符串都能用 `${VAR_NAME}` 引用环境变量，常用于 `ai.base_url`、私有 RSS 地址、webhook 端点和自定义请求头。来源的 `profile` 字段可以钉死一个档案，也可以省略或写 `auto` 让全部档案参与匹配，还能传数组只在指定档案里挑。最小示例把模型写成 `gpt-5.6-sol`，换 Gemini 时要改 `provider` 为 `gemini`、模型为 `gemini-2.0-flash`、密钥变量为 `GOOGLE_API_KEY`。分析并发与扩写并发分别由 `ai.analysis_concurrency` 和 `ai.enrichment_concurrency` 控制，分析阶段的结果顺序会被保留。

送进模型的文本也有预算。`analysis.md` 之外，档案还能用 `content.analysis_max_chars` 和 `content.sampling` 控制篇幅，采样可以只取开头，也可以从开头、中段、结尾各截一段。给工程博客用的 tech-blog 档案输入预算更大，配的是首中尾采样，独立评论列表会单独成段，互动数据另列。想自己控制某一步，可以绕开整条命令行，通过 MCP 单独调采集、分析、扩写等阶段，MCP 调用里传入的阈值会覆盖配置文件里所有档案的阈值，但主题去重和配额仍然生效。

上手路径写得短。环境要求 Python 3.11.5 以上，推荐用 `uv`，三步分别是 `git clone` 后 `uv sync`、`uv run horizon-wizard` 交互式配置兴趣与来源、最后 `uv run horizon` 出简报。命令行默认抓最近 24 小时，`--data-dir` 默认 `data`，`--log-level` 默认 `WARNING`，想每天定时跑就把 `.github/workflows/daily-summary.yml.disabled` 改名成 `daily-summary.yml`。给编码代理准备的入口是 Node.js 22.20 以上执行 `npx skills add Thysrael/Horizon --skill horizon -g`，让代理帮忙装依赖、配来源或写新档案。Docker 方式把 `trafilatura` 一并装好，但 `twitter` 扩展需要 Playwright 浏览器和系统包，默认镜像里没有，OpenBB 则要用 `uv sync --extra openbb` 单独装。

推送渠道的边界也写在了文档里。邮件订阅除了发简报，还用 SMTP 与 IMAP 处理订阅和退订来信；webhook 卡片区分成功与失败，可投递到飞书、钉钉、Slack、Discord 或自定义端点；微信推送走 iLink Bot，扫码登录并先由你发一条消息才能启用，回复条数受平台限制。X 的时间线抓取给了两条路，Apify 省事但要付费，`docs/twitter-cookies.md` 则教人用 Playwright 配已登录账号，省掉这笔开销，代价是得自己维护 cookie。

产物落盘到 `data/summaries/`，也可以复制进 `docs/`，让 GitHub Pages 变成每天更新的简报站。这里有个取舍值得说清，档案把筛选标准写成了 Markdown 和 JSON，改口味比改代码容易，可它仍依赖模型对分数和摘要的判断。阈值调高会漏掉冷门但扎实的长文，调低又把整理工作推回给读者。我还没把自己的订阅源完整迁进去实测，对中文摘要的准确度不下定论。评分刻度、配额数字和四文件档案结构都在文档里摊开，愿意核对的人可以逐条验证。

素材来源

- [Thysrael/Horizon 仓库与 README](https://github.com/Thysrael/Horizon)
- [README 原文](https://raw.githubusercontent.com/Thysrael/Horizon/main/README.md)
- [评分系统文档](https://raw.githubusercontent.com/Thysrael/Horizon/main/docs/scoring.md)
- [处理档案文档](https://raw.githubusercontent.com/Thysrael/Horizon/main/docs/profiles.md)
- [GitHub Trending 当日榜](https://github.com/trending?since=daily)

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
