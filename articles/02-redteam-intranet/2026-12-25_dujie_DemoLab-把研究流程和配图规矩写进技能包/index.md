---
title: DemoLab 把研究流程和配图规矩写进技能包
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/134.html
published_at: '2026-12-25'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: google-gemini/demolab 收录四个面向编码代理的技能，附带盲测数字、停止条件和配色约束，把报告与网页的完成标准写成了可安装文件。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:05b4ef41d846b4a7abec893da9cc8cb9ac9d97e11d3aa8027e66f14b1f3cd3a3
---

> **原文标题**：DemoLab 把研究流程和配图规矩写进技能包
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/134.html>
> **发布日期**：2026-12-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[AI](/category/AI)

![](./images/01.webp)

渡劫·2026年12月25日·6 分钟

google-gemini/demolab 收录四个面向编码代理的技能，附带盲测数字、停止条件和配色约束，把报告与网页的完成标准写成了可安装文件。

[![DemoLab 把研究流程和配图规矩写进技能包](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-134.webp)

约 1,800 字6 分钟

`google-gemini/demolab` 今天出现在 GitHub Trending 上。简报记录它今日新增 882 星，总星标 9,836，我打开仓库页面时计数器是 9,834，和简报差 2 星。仓库主要用 JavaScript，采用 Apache 2.0 许可，README 把自己的定位写得很直白，是 Gemini 团队搭建和复现模型演示时用的 skills、prompts 和 scripts 集合。

README 里列出的技能一共四个。`deep-research` 让多个子代理并行查资料、核对原始出处，再合成带引用的报告。`gemini-frontend-design` 管网页和 Web 应用的首屏格式、版式、配色、字体、配图、文案与动效。`nano-banana-parallax` 用滚动驱动做 4K 多层 2.5D 视差叙事。`research-visuals` 跟在深研后面，把核实过的证据做成图表、示意图、硬件剖面、插画和地图。README 对 skill 的解释也简短，它是给编码代理补充工艺与工作流指导的轻量开放格式，按任务需要加载，不必把每句话都塞进提示词。

`deep-research` 的成绩来自数百次盲测，评审偏好带这个技能生成的结果超过 90%。我更看重它 `SKILL.md` 里那些不性感的细节。宽泛题目先拆成 3 到 5 个互不重叠的子问题，慢模型或高推理模型压到 2 到 3 个，每个子代理最多给 8 到 12 次搜索或工具步骤，碰到预算就交回已核实的片段和剩下的缺口，别原地打转。某个分支卡住时直接取消它，继续汇总其他分支。来源不一致或资料缺失要单列一段 Unresolved。交出来的报告还要带两句话的顶层摘要和行内可点击引用，写入产物目录时，聊天窗口只留一个路径和关键决定。把什么时候停、交什么格式写死在文件里，比指望代理自觉收手靠谱得多。

`gemini-frontend-design` 给的是另一组数字。README 写明这个技能针对 Gemini 4 系列的前端设计偏好调过，盲测里用户偏好它生成的界面比不用技能高 67%，对比流行的第三方前端设计技能高 75%。前端任务里好看很难一句话说清，把排版、留白和动效的选择权收进一份可安装文件，至少让复现有了起点。这两组数字都由仓库方给出，换模型或换任务类型不一定复现，我还没拿自己的页面做过对照。

打开这个技能的 `SKILL.md`，里面全是能直接照做的硬限制。全站最多用 2 套字体，正文最多锁 3 个字号，正文字号控制在 65 个字符宽度以内，首屏不许出现小于 13px 的文字，主文字与次要文字的对比度要满足 WCAG AA 的 4.5 比 1。它还点名了模型容易自动滑向的两种配色习惯，米色配赤陶色、深色板岩配霓虹紫，要求按题目本身取材去选色。博客首页、仪表盘和文档这类页面被明确要求直接展示正文，别用整屏营销横幅把内容压下去。这些条款比一句「做克制一点」有用得多。

`nano-banana-parallax` 的实现路径写得相当具体。它依赖 Gemini Nano Banana 3 的原生图像透明能力，用 Node.js 加 sharp 搭 RGBA 管线，再用 Playwright 做像素对比检查，目标是 4K 多层 2.5D 的滚动叙事站。README 说它默认偏摄影驱动的叙事，需要时也让代理补结账这类页面。它的 `SKILL.md` 把画面拆得更细，默认规划 5 到 6 个场景，包含全幅开场、至少 3 个中段故事场景和收尾，每个场景按 3840 乘 2160 的画幅安排背景、中景、近景三层，近景的漂移速度是背景的 2 到 3 倍。开场时顶部控件全部隐藏，滚动之后才露出左上角字标和右上角一两个按钮，巨型标题被夹在背景与前景之间。这个技能最有参考价值的地方，是把透明图怎么进网页、怎么检查排版有没有错位固定成一套流程，留给代理发挥的主要是选题和文案。

`research-visuals` 与 `deep-research` 搭配时，README 给出一组相当细的盲测结果。40 个主题、Gemini 4 系列模型、多模态评审，80 次定向比较里赢了 78 次，交换顺序的配对是 38 胜 0 负 2 平，胜率 97.5%。换成早期 57 行的旧版本，39 个配对主题上的结果是 54 胜 17 负 7 平，交换顺序后 24 胜 6 负 9 平。DeepSearchQA 子集准确率保持 5 分之 5，纯文字请求输出 0 张图。

最后这项零输出，在 `research-visuals/SKILL.md` 里被写成了硬规矩。纯文字请求出 0 张图，文字为主的主题出 0 到 2 张，其余情况给 2 到 4 种不同视觉类型。表格和规格矩阵必须写成原生 Markdown 或 HTML，不许转成 PNG。图表、精确数据和流程图用独立 HTML 加内联 CSS 与 SVG，再以 `google-chrome --headless=new --disable-gpu --no-sandbox --force-device-scale-factor=2 --window-size=960,640 --hide-scrollbars --screenshot=visuals/01_<slug>.png` 渲成 2 倍图。配色也被限死，纯白 `#FFFFFF` 底、`#111111` 主文字、`#575B5F` 次文字、`#D8DCE0` 细线，不要卡片框、阴影、渐变和花哨标签。这份约束的可取之处在于可以直接搬去管自己的报告生成流程，哪怕完全不用 Gemini 的模型。

安装入口不止一个。README 给了 Vercel skills CLI 的 `npx skills add google-gemini/demolab --skill deep-research`，Context7 的 `npx ctx7 skills install /google-gemini/demolab deep-research`，Antigravity 的 `agy plugin install https://github.com/google-gemini/demolab`，Claude Code 的 `/plugin marketplace add google-gemini/demolab`，Cursor 里直接 `/add-plugin google-gemini/demolab`，Codex 用 `codex plugin add demolab@demolab`。一个技能包同时照顾六条工具链，面向的是编码代理的共同格式，不绑定某一款编辑器。README 末尾也写明这不是 Google 官方支持的产品，也不在开源漏洞赏金计划范围内，打算当生产依赖的话得自己留后手。

翻完四个技能文件和两份 `SKILL.md`，我愿意留下的是那些能直接核对的界线，搜索步骤上限、胜负计数、纯文字零配图、表格不许转图。演示站做得漂不漂亮是一回事，把做到什么程度算完提前写清楚是另一回事，后者更容易迁移。DemoLab 的评测数字我无法独立复现，上面这些约束倒是可以今天就拿去改自己的提示词和模板。

素材来源

- [google-gemini/demolab 仓库与 README](https://github.com/google-gemini/demolab)
- [deep-research/SKILL.md](https://github.com/google-gemini/demolab/blob/main/skills/deep-research/SKILL.md)
- [gemini-frontend-design/SKILL.md](https://github.com/google-gemini/demolab/blob/main/skills/gemini-frontend-design/SKILL.md)
- [nano-banana-parallax/SKILL.md](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md)
- [research-visuals/SKILL.md](https://github.com/google-gemini/demolab/blob/main/skills/research-visuals/SKILL.md)
- [GitHub Trending 当日榜](https://github.com/trending?since=daily)

✿

感谢阅读，希望这篇记录对你有用。
