---
title: raea 把视频、3D 和游戏都写成 React 组件
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/147.html
published_at: '2026-12-30'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 从 Hello 示例的九十帧到 0.1.6 的手剪时间线，拆开 shinyobjectz/raea 的仓库数据、GPU 渲染分层、安装门槛与 2.0 候选版许可。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:eb1a92d1f128cf7cd3ef88567f9d3c9ff4a37b99910a3b78e895725d51a6cf01
---

> **原文标题**：raea 把视频、3D 和游戏都写成 React 组件
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/147.html>
> **发布日期**：2026-12-30 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月30日·6 分钟

从 Hello 示例的九十帧到 0.1.6 的手剪时间线，拆开 shinyobjectz/raea 的仓库数据、GPU 渲染分层、安装门槛与 2.0 候选版许可。

[![raea 把视频、3D 和游戏都写成 React 组件](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-147.webp)

约 1,800 字6 分钟

shinyobjectz/raea 今天在 GitHub Trending 上多出 295 颗星，仓库接口显示总星标 7,751、fork 593、开放 issue 19，主语言标成 TypeScript，建库于 2026 年 10 月 18 日，最近一次推送停在 2026 年 12 月 29 日 18 点 02 分。README 把用途写得很直白，让 AI 说出想做什么，视频、动态图形、三维场景和游戏都用 React 与 TypeScript 写成，渲染跑在自己机器的显卡上，底层是 Rust 加 Bevy，覆盖 macOS、Linux 与 Windows。这几件事指向同一个位置。agent 生成内容时最费人工的环节，是拿到能跑的源码，再反复导出成片。raea 想让模型直接交出前者。

README 的 Hello 例子把入口压得很短。一个 React 组件用 `useCurrentFrame()` 拿到当前帧号，`interpolate(f, [0, 20], [0, 1])` 让白色 Hello 在头二十帧淡入，`registerRoot` 注册 `Composition`，参数写死 `width={1920}`、`height={1080}`、`fps={30}`、`durationInFrames={90}`。命令行执行 `raea render hello.tsx -o hello.mp4`，README 称在 Apple Silicon 的 Mac 上这九十帧大约一秒渲完。同一个文件还能换三种用法，`raea play` 当游戏实时跑，`-o frame.png --frame 45` 只出第 45 帧给模型看，`raea check hello.mp4` 对成品做质量检查。一处源码同时承担视频、静帧和交互，省掉的是反复导出再导入的工夫，代价是得接受它这套以帧号为轴的组件写法。

质量检查的具体项目也写在 README 里，`raea check` 会抓文字被裁切、对比度过低、安全区越界、画面冻结和响度异常，`raea cut` 按画面里说了什么来剪素材。这两条命令透露了设计取向，raea 把审片标准写成了可执行的检查项，交回给 agent 的因此是一份能逐项对照的结果。README 还写明它画出来的每一样东西都保持可查询的数据结构，agent 可以渲一帧、看一眼、改代码再渲，不需要人守在旁边点确认。

给 agent 用的工具还单独铺了一层。仓库 `skills/` 目录里的技能教模型写、渲和查 raea 作品，安装脚本会放进 `~/.claude/skills`，别的 agent 可以用 `raea skills install --agent NAME` 安装。Claude Code 里执行 `/plugin install raea --marketplace shinyobjectz/raea` 能把技能和钩子一并装进来，模型打开媒体会交给 raea 应用，一轮对话结束时由 `raea check` 对照需求里的目标。动手前还有两条查询命令，`raea guide` 打印每次修改要守的底线，以及提案、讲解、故事、游戏、动效、音乐和排版七类指南，`raea context PROJECT` 告诉你接手某个项目前该先读哪些文件。碰到引擎自身的毛病，`raea bug TITLE --text TEXT` 会带上版本与系统发给服务端，路径、邮箱和密钥先被剔除，`--dry-run` 能先打印将要发送的内容。

目录结构说明这个范围靠什么撑起来。`engine/core/` 放纯基础件，包括一套叫 K 的内核语言，在 CPU 上解释执行、编译时落到 WGSL，还有缓动动画、形状、字体与场景格式；`engine/gpu/` 管一个共享的 GPU 设备和它的遥测；`engine/io/` 负责解码编码，列出 VideoToolbox、软件编解码器、AV1 和封装器；`engine/runtime/` 用 V8 接住 JavaScript，把 React 和 HTML 跑在 Bevy 上，串起烘焙、编码和实时游玩。三维部分依赖 Bevy 0.20，README 列出相机、灯光、材质、glTF 模型、高斯泼溅，以及编译进引擎的 Bevy 插件，three.js 那边则通过 `<R3F>` 与 `<Three program>` 直接跑。

声音与示例这块也有具体接线。README 写它给实时游玩和离线渲染共用一套混音器，带乐器、效果器，以及用于拟音和乐器音符的本地模型，命令分别是 `raea make sao` 和 `raea make tokensynth`。成品展示放在 media.raea.io，里面有短片、音乐录像、一份教程和一款游戏，其中六部作品的源码收在 `raea-films`，代码按 Apache-2.0 开放，可以直接读、渲染和拆开，模型、贴图与声音则需要免费的 raea 账号。源码仓库的行为规格用 Gherkin 写在 `.feature` 文件里，紧贴对应代码摆放，从源码构建时还能直接拿 `sdk/react/bench/games/pong/edit.tsx` 试渲一段 pong.mp4。

安装入口分成两条。macOS 与 Linux 下执行 `curl -fsSL https://raea.io/install | sh`，脚本把 `raea` 命令装到 `~/.raea`，链进 `~/.local/bin`，顺手把技能文件放进 `~/.claude/skills`，让读这个目录的编码 agent 学会写、渲和查 raea 作品；Windows 10 或 11 在 PowerShell 跑 `irm https://raea.io/install.ps1 | iex`，装到 `~\.raea` 并加进 PATH，同时要求 DirectX 12 或 Vulkan 的显卡驱动，依赖里的 Visual C++ 运行时、FFmpeg 和 uv 放在 `bin\` 目录。Linux 发行版另外附带 x86_64 AppImage。想从源码编译，README 要求 Rust 版本由 `rust-toolchain.toml` 锁定，再备 bun 与 CMake，Ubuntu 上还得装 ALSA、fontconfig、udev、xkbcommon、Vulkan 库和 NASM。自己带显卡这五个字听着轻巧，落到驱动和系统库上是一串具体的门槛。

桌面应用这边的功能按版本号逐条堆起来。0.1.3 加入能走进去的三维场景。agent 把场景发出来，人可以走过去钉评论、亲手挪动部件，改动写回场景代码；0.1.4 给了可手剪的时间线，裁切、分割、移动片段、速度曲线、冻结帧和关键帧都摆在每个影片、声音和场景下面；0.1.5 把聊天放到首位，侧边是项目列表，中间是对话，用 `/goal` 让 agent 一直跑到设定条件成立，同一版还带来 Index，在 Mac 上按内容检索文件夹、磁盘与 Apple Photos，README 称一台 M5 Pro 索引一万张图片用不到一分钟；0.1.6 加上 Review 标签页和单独的导出窗口，并把闲置时的 CPU 占用压低 34%。这几条合起来看，它在把人和 agent 放进同一间剪辑室，改动都落在同一份源码上。

发行节奏快得近乎粗糙。GitHub Releases 显示 v0.2.0 在 2026 年 12 月 13 日发布，12 月 29 日又给出 v2.0.0-rc1，更新说明只写这是一个可供试更新的候选版本，没有向任何人主动推送，这中间夹着 v0.1.17 的五个 rc 标签和 v0.1.16 的多个 rc。README 自己提醒应用目前不稳定，Linux 与 Windows 上尤其容易碰到毛边。许可用的是 Functional Source License 1.1 配合两年后转 Apache-2.0 的条款，版权归 Shane Murphy，允许使用、修改和再分发，排除与 raea 竞争的产品。应用和引擎免费，Pro 与 Team 才提供云存储、跨设备检索和发布，Team 最多五人共用一份方案。遥测这块写得明白，raea 自己不发数据，设置 `RAEA_OFFLINE=1` 会拒绝全部联网动作。

我的判断是，raea 眼下适合两类人。一类是愿意跟着版本折腾的独立开发者，另一类是做短片和交互演示的人，尤其是已经让编码 agent 写前端、又苦于成片反复返工的那种。它把渲染、检查和打包收进同一套命令行，Hello 例子和 `raea-films` 里六份 Apache-2.0 源码让上手路径可查；但 v2.0.0-rc1 仍是候选版，README 也把跨平台不稳定写在最前面，拿它交付正式片子还得先在自己的显卡和驱动上验证。本文没有在这台环境安装或跑过 GPU 渲染，版本号、数值与命令均来自仓库接口、README 和 Releases 页面。

素材来源

- GitHub 仓库与星标 fork issue 数据 <https://github.com/shinyobjectz/raea>
- README 与 Hello 示例 <https://github.com/shinyobjectz/raea/blob/main/README.md>
- Releases 版本与日期 <https://github.com/shinyobjectz/raea/releases>
- 今日 Trending 榜单选自本次采集简报 state/brief-2026-12-30-morning.json

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
