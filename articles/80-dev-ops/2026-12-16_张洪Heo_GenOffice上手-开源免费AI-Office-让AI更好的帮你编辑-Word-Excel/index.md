---
title: GenOffice上手：开源免费AI Office，让AI更好的帮你编辑 Word Excel PPT PDF
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/mbroswpd.html
published_at: '2026-12-16'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 评测
- 软件
- AIGC
- Mac
- 办公
summary: 之前我改 Office 文档一直用 WorkBuddy，主要图它改起来方便，改完也让人放心。装上 GenOffice 之后，我把手上的 Word、Excel、PDF 都丢给它试了一遍，然后把 WorkBuddy 卸了。 软件介绍GenOffice
  是 Genspark AI 开源的一套 AI Office，Apache...
license: 版权归原作者所有
content_hash: sha256:f319efbe16dea5b0377f144fa068b1c7741db1e6f666444e74e697360065c444
---

> **原文标题**：GenOffice上手：开源免费AI Office，让AI更好的帮你编辑 Word Excel PPT PDF
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/mbroswpd.html>
> **发布日期**：2026-12-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

之前我改 Office 文档一直用 WorkBuddy，主要图它改起来方便，改完也让人放心。装上 GenOffice 之后，我把手上的 Word、Excel、PDF 都丢给它试了一遍，然后把 WorkBuddy 卸了。

## 软件介绍

GenOffice 是 Genspark AI 开源的一套 AI Office，Apache-2.0 协议，macOS、Windows、Linux 都有客户端。它打开和保存的都是真正的 .docx、.xlsx、.pptx，另外还有 PDF、Markdown 和 HTML 编辑器。

![GenOffice 官网](./images/01.webp)

软件本身免费，没有广告和水印。AI 功能可以登录 Genspark 用它的额度，也可以填自己的 API key，Claude、OpenAI、Gemini、DeepSeek 这些都在支持列表里，OpenAI 兼容的接口和本地模型服务也能接。

官网：<https://genoffice.ai/>

GitHub：<https://github.com/genspark-ai/genoffice>

## 安装

我用 brew 装的：

```bash
brew install --cask genoffice
```

装完版本是 0.14.835，应用在 /Applications/GenOffice.app，同时自带一个 genoffice 命令。这个命令不用打开窗口就能读写文档，后面接 AI 用的就是它。

## 六个编辑器

Docs 和 Sheets 是我用得最多的。Docs 按 Word 的排版打开 .docx，样式、批注、修订、公式能原样往返，保存时只重写改过的部分。Sheets 是自研的 .xlsx 引擎，图表、数据透视表都有，让 AI 建预算表，公式会自己写。

Slides 用原生 .pptx，给个主题能生成一份还能继续改的演示文稿。PDF 能直接在页面上改文字和图片，保留原字体，本地转 Word、Excel、PowerPoint 也行。剩下两个是 HTML 和 Markdown 编辑器：前者生成单文件的落地页、海报，能导出 PDF 或 Word；后者支持 wiki 链接和反向链接，存回去还是纯 Markdown。

![六个编辑器](./images/02.webp)

## 内置AI

GenOffice 里的 AI 不是在旁边挂一个聊天框，它会直接读文档然后动手改。Docs 里的修改是一块一块落的，每一轮留快照，可以回滚，开着修订就是 Word 那样的修订标记。Sheets 里写进去的是活公式，不是算好的数字。Slides 生成的内容落在画布上，还能继续编辑。

![Docs 界面与 AI 面板](./images/03.webp)

首页可以把常用文件加星标，Ask AI 会跨这些文件回答问题，每条结论后面会标明来源文件，点一下就打开。本地文件搜索是用 SQLite 建的全文索引，中文也能搜。

![Sheets 界面](./images/04.webp)

打开、编辑、保存和格式转换都在本机完成，PDF 转 Word、Excel、PPT 也不上传，macOS 和 Windows 上扫描件走系统 OCR。只有调用 AI 的时候才会把内容发给选定的模型服务。官网 FAQ 里也写了，官方构建默认会发有限的匿名使用统计，介意的话在设置里关掉。

## AI联动

GenOffice 带的 genoffice 命令，每个子命令同时也是一个 MCP 工具。跑 genoffice mcp 就起一个 stdio 服务，Claude Code、Codex、Cursor、OpenClaw 这类支持 MCP 的客户端都能直接接上，不用装额外的运行环境，也不用开应用窗口。它有 –http 模式，给其他机器上的客户端用。这些工具走的是和客户端里 AI 同一套操作接口：先读文件拿到块索引，再提交一批 ops，最后用 check 和 render 验收。

接 MCP 的时候要先配好访问根目录：环境变量 GENOFFICE_ALLOWED_ROOTS 限定工具能读到的范围，根目录外的文件读不到，要么先挪过去，要么把路径加进去。握手完看工具列表，docs、sheet、slides、whiteboard 的读写，还有 render、convert、merge、pdf 都在。

改一份文档走下来是四步：docs_read 读结构和索引，docs_apply 提交一批操作，docs_check 检查，render 出每页 PNG 看效果。批处理默认是原子的，有一条 op 不合法，整批都不写，文件保持原样；dry_run 可以只校验不落盘。改字改数用按文本查找替换，没改到的部分字节级保留，不会把原文档重新生成一遍。

## 编辑实测

我拿一份带表格的示例文档完整跑过一遍：改数、增删表格行、换日期交给 GenOffice MCP。一批 ops 下去几秒就改完了，docs_check 跑了 10 项，零问题。

## 转换对比

单看转 PDF 这一件事，LibreOffice 更快、文件更小，GenOffice 胜在中文和图片不降级。

同一份带中文、表格、图片的 docx 转 PDF，两轮实测：

| 项目 | LibreOffice 26.8.3 | GenOffice 0.14.835 |
| --- | --- | --- |
| 单文件耗时 | 1.1–1.7 秒 | 约 12.3–12.5 秒 |
| 无字体映射时中文 | 变方块 | 正常，嵌入苹方 |
| 输出体积 | 0.50 MB | 1.57 MB |

速度上 LibreOffice 能批量跑，GenOffice 每次要冷启动一个隐藏进程，一次只能转一个文件，12 秒左右。

LibreOffice 变方块是裸跑 soffice –headless 没配字体映射时才会出现，加上字体映射之后中文也正常。GenOffice 什么都不用配，直接嵌入苹方。

体积差主要出在图片上。我把两边导出的 PDF 里那张图片拆出来看过：docx 原图就是 3508×2548、1,460,768 字节，GenOffice 输出里和原图 cmp 一致，LibreOffice 把它降采样到了 1772×1287。字体和正文那部分两边差不多，都是 110 到 124KB。要打印或者要保留原图清晰度，这个体积是值得的。

## 分页差异

同一份示例文档，GenOffice 比 LibreOffice 更容易多排出一页。LibreOffice 出来是 2 页，GenOffice 排成了 3 页，页脚那行日期被文末落款区前面的一个空段落顶到了第 2 页。

我先试了收下边距，从 1.5cm 调到 0.88cm，不够，还是 3 页。后来把落款区前面那个空段落块删掉，GenOffice 回到 2 页，用 LibreOffice 验这份改过的文件也还是 2 页。跑下来我的经验是，遇到分页溢出先查空段落和段前段后距，比动边距有用。压页只能往紧调，GenOffice 更严格，按它排得下 LibreOffice 也排得下；反过来往松调就要两个引擎都验一遍。

## 其他问题

GenOffice 转 PDF 慢，适合做终稿和检查，不适合批量跑。两个引擎的排版有差异，重要文件最好用 render 出图看一眼。MCP 的文件访问范围要提前配好，不在根目录里的文件直接调会被拦住。

## 现在的用法

现在 Word、PDF、Excel、PPT 的编辑和格式转换我都走 GenOffice，多数时候是让 OpenClaw 调 docs_read 和 docs_apply 改，改完 render 看一页再转 PDF。
