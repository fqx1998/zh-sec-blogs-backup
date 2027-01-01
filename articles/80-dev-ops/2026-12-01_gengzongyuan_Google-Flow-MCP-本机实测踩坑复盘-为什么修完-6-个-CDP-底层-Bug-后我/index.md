---
title: Google Flow MCP 本机实测踩坑复盘：为什么修完 6 个 CDP 底层 Bug 后我还是停用了它？ · BigTree
author: gengzongyuan
blog_name: BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes
blog_url: https://gengzongyuan.github.io/
source_url: https://gengzongyuan.github.io/posts/google-flow-mcp-cdp-postmortem
published_at: '2026-12-01'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 复盘本机调试社区开源 Google Flow CDP 自动化脚手架连修 6 个底层故障的全过程，剖析主力账号风控红线、选择器腐烂成本与果断停用伪提效自动化的 ROI 边界。
license: 版权归原作者所有
content_hash: sha256:dacf890f665d1d97bc6a2bfd0a283b65290dfa76670ea04ee87b3b3cc6299e98
---

> **原文标题**：Google Flow MCP 本机实测踩坑复盘：为什么修完 6 个 CDP 底层 Bug 后我还是停用了它？ · BigTree
> **作者 / 博客**：gengzongyuan（[BigTree (Zongyuan Geng) · AI Builder & Bilingual Engineering Notes](https://gengzongyuan.github.io/)）
> **原文链接**：<https://gengzongyuan.github.io/posts/google-flow-mcp-cdp-postmortem>
> **发布日期**：2026-12-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Google Flow MCP 本机实测踩坑复盘：为什么修完 6 个 CDP 底层 Bug 后我还是停用了它？

中文   Notes  发布于 2026-12-01 · 约 5 分钟阅读

#MCP#浏览器自动化#CDP#工程复盘

在把工作流全面工具化的时候，工程师很容易掉进“万物皆要接 MCP 自动化”的执念里。前几天为了把视频素材生成也塞进本地 Agent 流水线，我在 Mac 上实测了社区开源的 `google-flow-mcp-http`——花了半天把原仓库里从 TypeScript 编译报错到隐藏 reCAPTCHA 误抓、Chrome 代理流下载等 **6 个底层 Bug** 全部修通跑绿后，我得出的最终工程结论却是：**立刻停用这套自动化，回到网页端手动点生成。**

这篇手记复盘那 6 个真实的浏览器自动化暗坑，以及什么时候应该果断对“伪提效自动化”踩刹车。

## 一、架构底牌与账号风控红线

先看清事实边界：Google Flow 目前没有官方公开的 API Key 或原生 MCP 接口。社区里所有所谓的开源 MCP 方案，本质上都是通过 **Chrome DevTools Protocol (CDP)** 强行接管一个已登录 Google 主力账号的本地浏览器实例。

这直接引出了一条绝不能碰的**账号风控底线——严禁在云厂商机房 VPS 上登录主力账号跑无头自动化**：

- 数据中心机房 IP（IDC ASN）+ 全新 Linux 容器指纹 + 高频 CDP 自动化点击，是触发异常风控、连环 reCAPTCHA 验证乃至主力账号连带封禁的最高危组合；
- 同时会话 Cookie 落在公网机器上会凭空放大凭证暴露面。

即便退一步只在家用宽带的本机 Mac 上做隔离 Chrome Profile（`~/.google-flow-mcp/chrome-profile`）运行，前端 UI 自动化固有的脆弱性依然给你准备了一整排坑。

## 二、半天连修 6 个底层 Bug：未经端到端实测的开源脚手架有多脆？

原仓库只有寥寥几个初始 Commit，拉下来甚至连 `npm run build` 都过不了。为了跑通一次端到端出片，我连续修补了 6 处故障：

| 故障现象 | 根因定位 | 本地修复手段 |
| --- | --- | --- |
| **1. TypeScript 直接编译失败** | `okEnvelope` 入参类型写死 `Record<string, unknown>`，无法接收 `FlowJobRecord` 接口 | 修正 `src/server/mcp-factory.ts` 类型签名与转换，恢复构建 |
| **2. 裸跑服务完全不读 `.env`** | `npm start` 直接跑 `node dist/index.js`，导致积分护栏上限与 Bearer 鉴权全部失效 | 在启动脚本补上 Node 原生 `--env-file-if-exists=.env` |
| **3. 提示词输入框抓到隐藏验证码框** | 页面底部藏着 `0×0` 的 `<textarea name="g-recaptcha-response">`，原版 `.last()` 抓错节点卡死超时 | 选择器排除 `g-recaptcha-response`，并强制 `.filter({ visible: true }).first()` |
| **4. 参数面板悬空未切且遮挡主按钮** | 设置图标正则只认旧版 `tune|settings`；核心切换函数里写了 `void kind` 根本没点 Video/Image 与数量 `x1`；单次 `Escape` 关不掉外层浮层 | 重写触发器匹配，补齐模式/比例/数量点击序列，收尾连发两次 `Escape` 加空白区点击收起浮层 |
| **5. 成片下载撞上证书错配与代理断流** | 原版 `page.context().request.get(url)` 走 Node 进程直连而非 Chrome 内部代理栈，拉取媒体域名直接失败 | 移除 Node 直连，新增 `downloadMediaViaChrome` 改走同源页内 `fetch` 与浏览器原生下载管道 |
| **6. 新视频生成完成判定偶发漏判** | 仅靠比较 `domTilesCount > baselineTileCount`，在瀑布流虚拟列表 DOM 复用时失灵 | 改为快照记录初始去重媒体 URL 集合，轮询比对新出现的 URL 差集 |

顺带一提一个常被误传的规则细节：代码 `.env` 里写的 `FLOW_MAX_CREDITS_PER_CALL=25` 与 `FLOW_DAILY_CREDIT_CAP=200` 只是作者自己写的本地防刷爆护栏，并非官方规则；官方实际采用“每日固定 50 免费积分（不结转）+ 订阅档月度积分池（Plus 200 / Pro 1,000 / Ultra 10,000～25,000）”的叠加机制。

## 三、算清维护总账：为什么修通了反而决定停用？

把 6 个 Bug 全修完、看着终端成功拉回第一条 MP4 时，工程师很容易陷入沉没成本谬误，觉得“既然都修好了就一直用吧”。但冷静算一笔 **ROI 与脆弱性总账**：

1. **生成频率根本跨不过维护回本线**：视频分镜素材不是一天跑五百次的 CI 单测，日常真正需要精调生成的镜头每周不过寥寥数次，网页端亲手选比例、看首帧预览只需两分钟。
2. **选择器腐烂速度远快于业务收益**：没有官方语义契约保护的富交互生成式前端，只要上游改一次弹层动画或图标类名，上述第 3、4、6 条补丁随时会再次静默失效，届时又要花一小时抓 DOM 修脚本。
3. **预览筛选本来就需要人眼介入**：生成式视觉素材天然存在抽卡属性，网页端所见即所得地挑图，远比让 Agent 盲目拉回一堆废片再本地翻文件夹高效。

及时停掉一个自己亲手修通的玩具，把 `3100` 端口关掉、只留一份排障备忘，把自动化配额留给像 Git 队列、单测门禁和静态构建这样**契约稳定、日均高频、100% 确定性**的环节——这大概是重度使用 Agent 之后最重要的一条减法纪律。

 [← 上一篇

全季收官：为什么单条 Trace 通了不算完，必须验完 Dataset Score 回读？](/posts/end-to-end-dataset-score-readback-closure/) [下一篇 →

Apple Silicon 本机离线声纹克隆（Qwen3-TTS MLX）与“以音定画” Manim 视频合片流水线](/posts/apple-silicon-qwen3-tts-manim-pipeline/)
