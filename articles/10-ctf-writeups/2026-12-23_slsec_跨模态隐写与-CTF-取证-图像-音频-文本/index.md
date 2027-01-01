---
title: 跨模态隐写与 CTF 取证 · 图像 / 音频 / 文本
author: slsec
blog_name: SLsec 实验室
blog_url: https://slsec.top/
source_url: https://slsec.top/slides/steglab.html
published_at: '2026-12-23'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- 隐写分析
- 信号处理
- 信息安全
- 隐写术
summary: 系统剖析图像、音频、文本三大模态的信息隐藏机制、CTF 取证顺序与常见工具链的交互式演示文稿。内容与 StegLab 轻量 CTF 工具箱同步：图像 LSB / PNG Chunk / EOF / 通道位平面 / LSB 扫描，音频
  WAV LSB / STFT 高频语谱图，文本零宽字符 / 同形字 / 行尾空白，以及...
license: 版权归原作者所有
content_hash: sha256:0bd354daac0740f870ab835f4d629dc2ad44a6df68b3abb5fb662b8446b4623c
---

> **原文标题**：跨模态隐写与 CTF 取证 · 图像 / 音频 / 文本
> **作者 / 博客**：slsec（[SLsec 实验室](https://slsec.top/)）
> **原文链接**：<https://slsec.top/slides/steglab.html>
> **发布日期**：2026-12-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[SLsec 实验室](https://github.com/PDSU-SLsec)2026/12/23大约 3 分钟幻灯片隐写术信息安全信号处理隐写分析

---

系统剖析**图像、音频、文本**三大模态的信息隐藏机制、CTF 取证顺序与常见工具链的交互式演示文稿。内容与 StegLab 轻量 CTF 工具箱同步：图像 LSB / PNG Chunk / EOF / 通道位平面 / LSB 扫描，音频 WAV LSB / STFT 高频语谱图，文本零宽字符 / 同形字 / 行尾空白，以及文件头尾、strings、内嵌文件提取。

##

[🚀 新窗口全屏打开](/slides/steglab/index.html)[🖼 图像隐写 / 取证 (P4–P6)](/slides/steglab/index.html#/4)[🎵 音频隐写 / 取证 (P7–P9)](/slides/steglab/index.html#/7)[📝 文本隐写 (P10)](/slides/steglab/index.html#/10)[📊 全景矩阵 (P11)](/slides/steglab/index.html#/11)

使用提示

点击上方幻灯片画面后，可直接用键盘 **`←` / `→`** 翻页、**`T`** 实时切换 4 套主题（浅色学术讲义 / 极简纯白 / Tokyo Night / 工程蓝图）、**`O`** 打开可搜索总览、**`N`** 展开当前页讲者逐字稿；点击底栏「**演讲者**」或按 **`S`** 可弹出带 `CURRENT` / `NEXT` 同步预览与计时器的独立演讲者控制台。页内图表（X 光三视图、位平面切片、PNG Chunk 剖析、LSB 扫描、STFT 语谱图）均可直接点击交互。

##

| 页码 | 章节 | 核心理论要点 |
| --- | --- | --- |
| P01 | 课程导论 | 三大模态隐写原理地图：视觉冗余、听觉掩蔽与字符编码缝隙 |
| P02 | 基础理论 | 密码学 vs 隐写术、不可感知性/容量/鲁棒性三角权衡与 UTF-8 透视演示 |
| P03 | 编码理论 | 载荷定界（裸流 `\0` vs 结构化帧头 + CRC32）、流加密与 PRNG 槽位洗牌 |
| P04 | 图像 · 空域 | 空间域 LSB 嵌入、MSE/PSNR 度量、位平面切片、差分热点与 PoV 成对值效应 |
| P05 | 图像 · 结构域 | PNG 二进制块规范、第 5 比特大小写兼容语义、Chunk 注入 vs EOF 尾附 |
| P06 | 图像 · CTF 取证 | 魔术字节、文件尾、strings、内嵌文件 carve、通道/位平面、差分与 LSB 快速扫描 |
| P07 | 音频 · 时域 | 16-bit PCM 量化本底、SNR 信噪比定量分析与 MP3/AAC 心理声学清洗脆弱性 |
| P08 | 音频 · 时频域 | ISTFT + Hann 窗高频绘制（12–18 kHz）、全局相位对齐与时频测不准原理 |
| P09 | 音频 · CTF 取证 | WAV 头尾、STFT 高频语谱图直读、1–2 bit LSB 提取与试听/CLI 复核 |
| P10 | 文本隐写 | 零宽字符（`U+200B/C/D/FEFF`）、Unicode 同形异体字与 IDN 钓鱼、SNOW 行尾空白 |
| P11 | 全景对比 | 9 项跨模态隐写/取证矩阵（嵌入域、容量、脆弱点与分析手段） |

最近更新: 2026/12/23 13:28

贡献者: kanaDE
