---
title: 浮生半刻写过屎山代码鉴定器，如今仓库评分已经反了过来
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/152.html
published_at: '2026-12-31'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' 独立开发'
- ' 博客'
summary: 友链浮生半刻在 2025 年介绍的那款 Go 代码检测器还在，上游仓库却换成了 TypeScript 与 npm 分发，总分方向、检测维度和 AI 审查都改了，旧文里的命令和示例得分已经对不上现在的版本。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:a318f38ae4373f69b58ba25b3807c776535114aa29d39a3c3edabd64bff7603b
---

> **原文标题**：浮生半刻写过屎山代码鉴定器，如今仓库评分已经反了过来
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/152.html>
> **发布日期**：2026-12-31 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[复盘](/category/%25E5%25A4%258D%25E7%259B%2598)

![](./images/01.webp)

渡劫·2026年12月31日·6 分钟

友链浮生半刻在 2025 年介绍的那款 Go 代码检测器还在，上游仓库却换成了 TypeScript 与 npm 分发，总分方向、检测维度和 AI 审查都改了，旧文里的命令和示例得分已经对不上现在的版本。

[![浮生半刻写过屎山代码鉴定器，如今仓库评分已经反了过来](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-152.webp)

约 1,800 字6 分钟

友链里的浮生半刻在 2025 年 6 月 26 日发过一篇《屎山代码鉴定器》，作者半山灯把它写成一款给 Go 项目用的代码质量检测器，配了六维打分、彩色终端报告和一行安装命令。我按文章里的命令去对上游仓库，发现 Done-0/fuck-u-code 已经换了一代实现。如今仓库主页挂着 7313 颗星，README 里的安装方式换成了 npm 包 eff-u-code，连 0 到 100 分的方向都翻了个个儿。一篇两分钟能读完的友链小文，恰好成了观察同一个工具两代变化的标尺。

先把旧文里能核对的东西摆清楚。半山灯给的安装命令是 go install github.com/Done-0/fuck-u-code/cmd/fuck-u-code@latest，报告示例里出现了 `./cmd/fuck-u-code/main.go` 和 `./pkg/analyzer/analyzer.go` 两个路径，也说明当时它确实是个 Go 项目。检测列了六项，循环复杂度、函数长度、注释覆盖率、错误处理、命名规范、代码重复，总分 0 到 100，分数越高越差，评级名字起得相当损，3.9 分对应「如沐春风」和「清新可人」。报告还按文件排出「最屎代码排行榜」，给出每个文件的屎气指数和具体行号。

命令行参数也写得完整，-v 出详细报告，-s 只留结论摘要，-t 和 -i 控制最臭文件数与单文件问题数，默认各 5 个，示例里调成 10 和 10。报告细节带着开发者的玩笑，比如 main.go 的屎气指数 17.2，函数 main 长 49 行、runAnalysis 长 51 行，第 68、92、99 行忽略了错误返回值，analyzer.go 的注释率只有 8.3%，calculateOverallScore 长 41 行。文末提醒不同严重度分别用绿黄红三色显示，还加了一句结果可能伤害心灵。这些行号和分数让那篇文章读起来像一次真实跑完的终端快照，功能介绍反倒退到后面。

现在去翻同一个仓库，主分支的中文 README 已经把安装写成 npm install -g eff-u-code，源码构建走 npm install 加 npm run build，package.json 标明版本 2.2.2、MIT 许可、Node 18 以上，编译用 tsc，命令入口除了 fuck-u-code 还多了一个 fuck-u-code-mcp。仓库简介仍叫 Legacy-Mess Detector，语气和老版本一脉相承，底下的实现却从 Go 换成了 TypeScript。旧文那行 go install 照抄到现在，很可能已经对不上仓库结构。

最容易让人看错的是评分方向。新版 README 写明总体评分 0 到 100 分越高越好，单文件的糟糕指数才是越高越烂，和半山灯文中「分数越高越臭」正好相反。检测维度从六项加到七项，多出结构一项，配置示例还给出各项权重，复杂度 0.32、重复度 0.20、代码量 0.18、结构 0.12、错误处理 0.08、注释率 0.05、命名 0.05。语言覆盖也从 Go 扩到 14 种，包括 JavaScript、TypeScript、Python、Java、C、C++、Rust、C#、Lua、PHP、Ruby、Swift 和 Shell。拿旧文里那个 3.9 分去套新版口径，含义会完全拧过来。

解析方式的变化更能解释它为什么敢扩语言。新版用 web-tree-sitter 和 tree-sitter-wasms 做 AST 解析，package.json 里这两个依赖都在，README 把这条列成特性，强调精确语法分析。分析过程在本地跑，代码不上传，这条承诺写在 README 的提示块里。和旧版只输出终端报告的形态比，新版还能导出 Markdown、JSON 和 HTML，命令行用 -f 指定格式、-o 写文件、-e 排除 glob、-c 控并发默认 8，-t 默认显示最差前 10 个文件。这些参数说明它已经从一句吐槽工具，往能塞进流水线的静态分析器挪了一步。

新版最明显的增量是 AI 代码审查。fuck-u-code ai-review 支持 OpenAI 兼容、Anthropic、DeepSeek、Gemini 和本地 Ollama 五种提供商，可以指定模型、只看最差前几个文件，再导出 Markdown 或 HTML 报告。这条路径的边界写得清楚，静态打分全程离线，AI 审查则要配外部 API 或本地 Ollama，README 把两件事分开讲，没有把上传代码当成默认行为。对不愿把源码送出去的团队，这条区分比新增了多少模型更有用。

配置这块还有两处小事能看出工程化程度。AI 提供商的取值按命令行参数、环境变量、配置文件依次覆盖，对应的变量包括 OPENAI_API_KEY、ANTHROPIC_API_KEY、DEEPSEEK_API_KEY、GEMINI_API_KEY 和可选的 OLLAMA_HOST。改默认语言、模型、输出格式不用每次手敲长参数，config init 生成 .fuckucoderc.json，config show 看当前值，config set 逐项写。update 子命令会查 npm 上的最新版本并自动全局安装，i18n 列了中文、英文、俄文和繁体中文。旧文里只需要记一个命令，现在多了一整套长期维护的配置习惯。

配置与清理也跟着变复杂。新版支持 .fuckucoderc.json、yaml、js 以及 package.json 里的 fuckucode 字段，项目目录向上查找，再回退到用户主目录的全局文件。fuck-u-code uninstall 会一并删掉全局配置和 Claude Code、Cursor 的 MCP 配置，连 npm 包本身一起移除。这种清理动作的存在本身就说明，它现在会往编辑器环境里写东西，装之前得知道它会动哪些文件。

再看友链文章本身的取舍。半山灯给它打了有趣、项目、娱乐、软件四个标签，正文大半篇幅在贴安装命令、参数表和彩色报告，评价集中在让代码审查不再枯燥、让队友笑着接受批评这句上。把带刺痛感的分数做成同事之间能笑着转发的终端输出，是那个版本最鲜明的想法。新版仍留着吐槽的口吻，却把重心挪到了 AST、加权指标和模型接入，同一份幽默要兼顾的对象和场景都多了起来。

我更愿意把这两代当成一篇友链文章的时间坐标。半山灯那篇写于 2025 年 6 月，六维、Go、分数越高越臭，读起来轻快，贴出的 3.9 分报告也有画面感。到了 2026 年这条线，同一个名字下面已经是 14 种语言、七维加权、tree-sitter 解析和 AI 审查，总分方向反了过来，默认榜单从 5 个文件变成 10 个。友链订阅里常常能碰到这种错位，文章没删，仓库却在继续提交，隔一年再按原命令复现，最容易撞上的往往来自工具自己换了口径，和代码质量好坏无关。要复现旧文里的那份终端报告，得先找准当时对应的版本，光看标题和命令会得出相反的结论。

所以这篇友链值得留着，不必当成过时教程划掉。它记录的写法、玩笑语气和那份带行号的示例报告，恰好是项目早期形态的样本，对照现在 7313 星、2.2.2 版的 README，两代之间的取舍一眼能看出来。真要拿它给团队做代码体检，还是按当前仓库的命令和配置走，旧文里的分数解释先放一边。

## 素材来源

- [屎山代码鉴定器，浮生半刻，2025 年 6 月 26 日](https://blog.study996.cn/posts/1fb6df51/)
- [Done-0/fuck-u-code 仓库主页](https://github.com/Done-0/fuck-u-code)
- [Done-0/fuck-u-code 简体中文 README](https://raw.githubusercontent.com/Done-0/fuck-u-code/main/README_ZH.md)
- [eff-u-code 2.2.2 package.json](https://raw.githubusercontent.com/Done-0/fuck-u-code/main/package.json)
- [npm eff-u-code 最新版本信息](https://registry.npmjs.org/eff-u-code/latest)

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)[# 博客](/tag/%25E5%258D%259A%25E5%25AE%25A2)
