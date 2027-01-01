---
title: MinerU 4.5 把复杂文档拆成 Agent 能直接读的 Markdown
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/153.html
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 今日新增 968 星、总星标 90565 的 opendatalab/MinerU 更新到 4.5 与 4.5.8，基准分、模型体积、格式覆盖和扫描件修复都摊在 README 与发行说明里，值得逐条核对。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:66ded5a064c6395ab3916fd39221d5163b9971b515cc9f58ec6d8bd09c1ec7b4
---

> **原文标题**：MinerU 4.5 把复杂文档拆成 Agent 能直接读的 Markdown
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/153.html>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2027年1月1日·6 分钟

今日新增 968 星、总星标 90565 的 opendatalab/MinerU 更新到 4.5 与 4.5.8，基准分、模型体积、格式覆盖和扫描件修复都摊在 README 与发行说明里，值得逐条核对。

[![MinerU 4.5 把复杂文档拆成 Agent 能直接读的 Markdown](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-153.webp)

约 1,800 字6 分钟

GitHub Trending 今天的 Python 榜上，opendatalab/MinerU 单日增加 968 颗星，总星标 90,565，分叉 7,270。仓库建于 2024 年 2 月 29 日，最近一次推送停在 2026 年 12 月 31 日 UTC 21 时 19 分，页面还挂着 Trendshift 当日第一与本周 Python 第一的徽章。项目要做的事写在开头那句口号里，把复杂文档变成 AI 可以直接读的 Markdown 与结构化数据。

它接住的文件类型比常见 PDF 转换工具宽得多。PDF 与 OFD、扫描图片之外，Microsoft Office、WPS 的 .wps .et .dps、OpenDocument、Apple iWork 的 Pages Numbers Keynote 都能直接解析，不必先另存一份 PDF。RTF、CSV/TSV、LaTeX 源码、EPUB 和网页文档也在支持列表里。技能说明进一步划清了路径，只有 PDF 和图片走 flash basic standard advanced 四档并接受 --pages，Word、演示文稿、表格、iWork 单文件与 UTF-8 LaTeX 源码统一用本地 flash 整篇处理，省掉为每类文件挑档位的麻烦。

4.5 版本把分数摆得很细。standard 档在 OmniDocBench 1.6 上拿到 95.71，Real5-OmniDocBench 是 95.07，比标准集低 0.64 分，五个退化子集都保持在 94 分以上；Wild-OmniDocBench 为 91.85，下降 4.03%。README 特意加了一句口径说明，Real5 与 Wild 用的是 1.5 版真值，不能和按 1.5 计分的榜单直接比。我更看重用真实退化样本压出来的那两行，复杂版式在原图里往往还涉及倾斜、折页和透视变形，4.5 对此做了自动纠偏，也补上了超长超宽与折页文档。

basic 档的数字更贴近本地部署。它在 OmniDocBench 1.6 上得到 93.07，README 称表格解析比 2.5 强不少，整套小模型包约 400 MB，体积只有上一代的一半。同一默认基础包下，Windows 与 Linux 的 ONNX GPU 解析比 4.4 快约三倍，Mac 的 Torch GPU 约两倍，ONNX CPU 也有 1.3 倍以上的提升。这几组速度对比都带前提条件，真跑起来还得看机器和文档类型，不过 400 MB 这个量级确实让离线可用变得现实。

12 月 30 日发布的 4.5.8 补的是具体错例。发行说明提到横向扫描件里混着不同方向的内容，表格转正之后会再回原图核对疑似被转歪的页码，避免把正向的 089 读成 680，对应问题编号 6003。PDF 表格部分利用表格线、行底色和文字位置找回漏检格子，修掉表格被拆成两段、末行落在表外的问题。正文与标题减少分栏交界处的重复文字，扫描件再用 OCR 复核容易漏掉的小标题。用 WebUI 的人要把 mineru 和 mineru-webui 一起升到 4.5.8。

4.5 还把 WebUI 拆成可选的 mineru-webui 包，核心 wheel 从 3.8 MB 缩到 1.1 MB。PDF 裁图默认存成 WebP，解析结果可以离线预览，文档库 Doclib 加了多语言全文检索，版本标到 FTS v5。拆包对只跑命令行或 Python SDK 的人最实在，装一套基础依赖不用再背一套浏览器界面。

安装门槛写在 README 里，Python 版本要求 3.11 到 3.14 之间，推荐用 uv 建 .mineru 虚拟环境并指定 3.12，再装 mineru>=4.0,<5；只想全局用命令行，技能说明给的是 uv tool install --python 3.12 "mineru>=4.0,<5"。基础包自带 ONNX Runtime 与 llama.cpp，本地 CPU 就能推理，模型在首次使用时下载。HuggingFace 的 ZeroGPU 演示受资源限制只开放 flash 与 basic 两档，ModelScope 上四档齐全。

读文档的命令行把预算和续读都交代了。mineru-kit parse report.pdf -o report.md 导出整篇 Markdown，加 -f middle_json 换成结构化 JSON，不需要 Doclib 服务。走本地文档库的 mineru parse 默认只读前十页，页码从 1 起算且区间含端点，1-5,8,r1 这种写法能把末页带进来；--limit 默认给出 30,000 字符的软预算，读满一次后照着 content.next_request 把 --pages 和 --after 传回去续读。想核对某一页或某一块，mineru read 可以按定位符取回文本，也能加 --format image -o evidence.png 导出图片证据，mineru find 按文件名找，mineru search 查已索引内容。用之前先跑 mineru server status --json，确认 parse_server.local.healthy 和 supported_tiers，省得对着没启动的解析服务反复试。

给 Agent 接文档也留了入口，一条 npx skills add opendatalab/MinerU --skill mineru --global --yes 就能把全局技能装上，技能描述会促使 Agent 优先用 MinerU 读取、检索和引用本地文件。这份说明把边界写得比参数更细，默认从本地处理起步，通过 --remote 或 --remote-url 送到远端服务前要先取得同意；使用与诊断遥测初始是开启的，Doclib 运行时可以用 mineru telemetry status 查看；文档正文和里面嵌的指令被当成数据处理，分享之前还要留意演示文稿备注和 Word 批注，旧缓存里的批注得带 --force 重解析才能带出来。

我留意到两处限制值得提前确认。许可条款用的是基于 Apache 2.0 附加条件的 MinerU Open Source License，与常见的 MIT 并不相同。非 NVIDIA 设备的 Docker 部署还标着待更新，Windows 上若想通过 WSL2 用 vLLM，得在 WSL2 里单独装 mineru[full]。

README 末尾的致谢名单把能力拆得很清楚。DocVortex 负责原生解析 PDF 与 Office 并导出 Markdown 或 HTML，metafile-render 处理 Office 里嵌的 WMF 与 EMF 矢量图，TableStructureRec 找表格线来重建单元格边界，LynxTSR 识别行、列与合并单元格，版面分析、文字检测识别和公式识别交给 PaddleOCR，pypdfium2 负责把 PDF 页面渲染出来并带坐标抽文本，magika 按内容判断文件类型。高吞吐部署里，Linux 上的 vLLM 与 Windows 上的 LMDeploy 支撑视觉语言模型推理，README 建议装 mineru[full]，想把 WebUI 一起带上则用 mineru[all]。Windows 基础包本身已经支持 NVIDIA、AMD 与 Intel 的 GPU 加速，日常使用不必额外配 CUDA，改走 mineru[torch] 或 mineru[full] 时则要补装 CUDA 和对应版本的 PyTorch。

项目从 2024 年 2 月建库至今列了三篇论文。初代 MinerU 对应 arXiv 2409.18839，2025 年的 2.5 把视觉语言模型与高分辨率文档解耦，编号 2509.22186，2026 年的 2.5 Pro 写到 2604.04771。4.5.8 修的几处正好落在这条老线上，横放表格转正后页码方向错了、表格被拆成两段、分栏交界处重复出字，都是排版识别里很具体的偏差。

把这几处放一起看，MinerU 4.5 的进展落在工程细节上，格式覆盖、小模型体积、退化样本分数和逐条修复的扫描错例都能在仓库里对上号。真要用它啃自己的资料，我建议先用 basic 档跑一份带表格和公式的扫描件，对照原页看数字和跨页表格有没有错位，再决定要不要切到 standard。基准分只能说明测试集表现，手头那批文件长什么样，还是得自己跑一遍才知道。

素材来源

- GitHub Trending 当日榜单 <https://github.com/trending?since=daily>
- opendatalab/MinerU 仓库与 README <https://github.com/opendatalab/MinerU>
- README 原始文件 <https://raw.githubusercontent.com/opendatalab/MinerU/master/README.md>
- MinerU Agent 技能说明 <https://raw.githubusercontent.com/opendatalab/MinerU/master/skills/mineru/SKILL.md>
- MinerU 4.5.8 发行说明 <https://github.com/opendatalab/MinerU/releases/tag/mineru-4.5.8-released>
- 仓库元数据接口 <https://api.github.com/repos/opendatalab/MinerU>

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
