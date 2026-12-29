---
title: 固件安全入门
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/03/07/%E5%9B%BA%E4%BB%B6%E5%AE%89%E5%85%A8%E5%85%A5%E9%97%A8
published_at: '2024-03-07'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- IoT
summary: 固件安全入门[HGAME 2023 week1]Help marvinSPI通信协议，拿PulseView打开，新建一条SPI解码器。一共4条线分别为： SCK时钟信号线，这里管脚选择D0，信号较为密集。 MISO主设备输入/从设备输出引脚，这里缺省。
  MOSI主设备输出/从设备输入引脚，这里管脚选择D2，信号较稀松。...
license: 版权归原作者所有
content_hash: sha256:a62d331f9a45907f525bfd501dacc039f058e79d112d66c0c6aa6a758d9e7827
---

> **原文标题**：固件安全入门
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/03/07/%E5%9B%BA%E4%BB%B6%E5%AE%89%E5%85%A8%E5%85%A5%E9%97%A8>
> **发布日期**：2024-03-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## [HGAME 2023 week1]Help marvin

SPI通信协议，拿PulseView打开，新建一条SPI解码器。一共4条线分别为：

SCK时钟信号线，这里管脚选择D0，信号较为密集。

MISO主设备输入/从设备输出引脚，这里缺省。

MOSI主设备输出/从设备输入引脚，这里管脚选择D2，信号较稀松。

Chip Select/CS_N片选信号线，这里管脚选择D1，只有零星的高电位。

16进制导出即可。
