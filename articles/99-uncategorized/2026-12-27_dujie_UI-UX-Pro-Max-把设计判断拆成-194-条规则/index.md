---
title: UI UX Pro Max 把设计判断拆成 194 条规则
author: dujie
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/139.html
published_at: '2026-12-27'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 星标 17.3 万的 UI UX Pro Max 把 80 种界面风格、194 套调色板与 141 条体验规范做成可离线检索的数据表，再拼出一份带约束的设计系统。翻完 README 后，哪些工夫它替人省了、哪些还得自己盯，这里拆开看。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:11636f311b7d21d8d28ca912c6d67539ee7e9c74be46b688ce9f61b8031f2fe6
---

> **原文标题**：UI UX Pro Max 把设计判断拆成 194 条规则
> **作者 / 博客**：dujie（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/139.html>
> **发布日期**：2026-12-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月27日·6 分钟

星标 17.3 万的 UI UX Pro Max 把 80 种界面风格、194 套调色板与 141 条体验规范做成可离线检索的数据表，再拼出一份带约束的设计系统。翻完 README 后，哪些工夫它替人省了、哪些还得自己盯，这里拆开看。

[![UI UX Pro Max 把设计判断拆成 194 条规则](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-139.webp)

约 1,800 字6 分钟

## UI UX Pro Max 把设计判断拆成 194 条规则

GitHub 上的 nextlevelbuilder/ui-ux-pro-max-skill 今天仍在 Trending 榜上，单日新增 1299 星，总星标 173175，分叉 17970，开放问题 208 个，主语言标成 Python，仓库建于 2025 年 11 月 30 日，采用 MIT 协议。一个给 AI 编程助手用的设计技能能攒到这个量级，热度背后有件更具体的事。它把界面该长什么样拆成了可以检索、可以排序、可以版本管理的数据表，写进 CSV 和 Python 脚本，再由推理引擎拼成一份设计系统。README 首页挂着 194 条推理规则、80 种可检索风格、Python 3.x 三块徽章，这三个数字恰好说明了它的重心。

v2.0 的主功能是设计系统生成器。你给出一句需求，它会并行跑五路检索，分别匹配产品类型、风格推荐、配色、落地页结构和字体搭配，再按 BM25 给风格排序，滤掉行业反模式，最后吐出一份结构化结果。README 里贴了一份 Serenity Spa 的样例，主色 `#E8B4B8` 柔粉，辅色 `#A8D5BA` 鼠尾草绿，行动按钮 `#D4AF37` 金，背景 `#FFF5F5` 暖白，文字 `#2D3436` 炭灰，字体选 Cormorant Garamond 配 Montserrat，页首放主视觉，后面依次排服务、评价、预约和联系，末尾还附一份交付前检查表，写着不要用表情符号当图标、浅色模式文字对比度至少 4.5 比 1、键盘焦点要看得见、375 到 1440 像素都要能排开。这份样例里甚至列了要避开的项，霓虹亮色、生硬动画、深色模式和紫粉渐变都在其中。给默认值同时标出禁区，比只丢一句做得高级些管用。

支撑这些输出的是一张分了层的目录。80 种风格里，51 种处于活跃状态会进入常规推荐，29 种是补充项，只有明确指定变体或体系意图时才返回，另有 9 种已弃用，旧名字会重定向到现行条目。活跃集合包含 43 个通用视觉家族、2 个移动端专用风格、4 个平台原生设计系统和 1 种平台材质，Fluent 2、Shopify Polaris、Adobe Spectrum 与 Apple Native Experience 都在其中，Liquid Glass 被单独归为 Apple 平台材质，Spectrum 2 列在补充项。风格之外还有 194 套与产品类型一一对应的调色板、74 组字体搭配、25 种图表类型、141 条体验指南，以及单独存放的 34 个落地页结构。把可推荐、按需调用、已弃用分成三档，排序时就不会互相挤占。

数据还带了来源说明。仓库提交的目录摘要记录着 1934 个获批的 Google Fonts，另有 8 个因缺少匹配的授权元数据暂时不纳入。图标部分是 105 条精选行，其中 100 条是 Phosphor 的直连引用，其余给 React Native 与回退方案；另外那份 1512 个图标的上游清单只用来校验名称、字重和导入方式，不直接灌进检索结果。日常开发与拉取请求的持续集成完全离线，跑 `npm --prefix cli run verify:data` 就能校验快照哈希与生成数量。字体和图标的上游刷新被单独放进名为 refresh-catalogs 的工作流，定在每周一 03 点 17 分 UTC 执行，产出审阅产物供人工下载比对，工作流本身不提交、不推送、也不合并。数量容易堆，肯把剔除理由和权限边界写清楚的项目少见。

安装走命令行，`npm install -g ui-ux-pro-max-cli` 之后用 `uipro init --ai claude` 指定助手，列表覆盖 Claude Code、Cursor、Windsurf、Codex CLI、CodeBuddy、Kimi Code、MiniMax Code 等二十多个入口，也支持 `--global` 装到全局。检索脚本只依赖 Python 3 标准库，不装包也不发网络请求，这一点对离线环境很友好。人读的输出会把长字段截到 300 字符，要完整内容就加 `--json`。顺手的是 `--design-system --persist` 这一组参数，它能把结果写成 `design-system/<项目名>/MASTER.md`，配上 `--tokens dtcg` 输出 W3C Design Tokens JSON，配 `--tokens css` 输出同名的 `:root` 变量，`--preview` 还会生成静态预览页；具体页面若存在 `pages/` 下的覆盖文件，就以覆盖文件为准。把设计约定写进仓库文件，后续改组件时翻文件就能查，不必让助手重新回忆聊天记录。

给已有项目换主题时，README 给的路径是先盘点样式表、内联样式和 `bg-blue-600`、`text-[#1e293b]` 这类硬编码值，再映射到 background、surface、foreground、primary、border、ring 这些语义角色，按组件小批量替换，每个批次后核对对比度、悬停、焦点、禁用态和明暗两套主题。它特意提醒只改设计令牌并不会自动影响没引用令牌的样式，搜索结果提供的是设计建议，不会自己动手改写项目代码。版本维护走 semantic-release 与 Conventional Commits，dev 分支产出 2.6.0-beta.1 这类预发行版，main 分支产出 2.6.0 这样的稳定版，版本号在 skill.json、cli/package.json 等五处文件里同步。

README 的排障章节把代价写得很直白。v2.5.1 之前仓库内部使用符号链接，Claude Marketplace 安装会报压缩包含符号链接，改用 CLI 安装器才能绕开；直接把完整仓库 ZIP 传到 Claude.ai 又会撞上 200 个文件的上传上限，项目目前没有单独发布手动上传包。还有一类报错来自模型单条响应的输出上限，跟安装器无关，调大输出 token 限额或把任务拆小就能缓解。社区贡献的后台面板改造对比页也特意标了说明，那组 `--density 8 --motion 3 --variance 4` 的结果只作示例，不能算官方演示或基准测试。开源版与付费版的分界同样列在 README 里，核心检索、BM25 推荐、22 个技术栈指南和设计系统生成都免费，品牌识别、Logo、演示稿、自定义图标、图片资产生成和企业级令牌架构放在 uupm.cc 的付费档。

如果你正拿 React 加 Tailwind 写后台，值得先跑一次 `python3 .claude/skills/ui-ux-pro-max/scripts/search.py "SaaS dashboard" --design-system --persist --preview -p "MyApp"`，把生成的 MASTER.md 和 preview.html 看完再动组件。141 条体验指南里对长标题换行、窄屏文字溢出、标签组折行与 `+n` 展开、徽章不能只靠颜色表意、减少动态效果偏好这些细节写得相当具体，比多数通用提示词更能挡住上线前的返工。我把核对范围限定在 README 与仓库元数据，194 条行业规则没有逐条跑过，实际效果还得放到自己的项目里看。

## 素材来源

- [GitHub 仓库 nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- [README 原文](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md)
- [GitHub Trending 今日榜单](https://github.com/trending?since=daily)
- [项目主页 uupm.cc](https://www.uupm.cc/)

✿

感谢阅读，希望这篇记录对你有用。
