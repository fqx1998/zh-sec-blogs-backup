---
title: 『图灵完备』完全攻略之处理器架构（四）
author: 鎏柏鱼
blog_name: C_LBY's BLOG
blog_url: https://c-lby.top/
source_url: https://c-lby.top/2024/Turing-Complete-4
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 我发现上面的关卡写完之后，前面的也会同步，所以直接展示图灵完备那一关，并且展示各个元件好了。至此，你完成了一台可运行的计算机。
license: 版权归原作者所有
content_hash: sha256:6a69d91cd167ab7342c84f1b109ad805eb46cd572ec98e09e8ac282e1b156274
---

> **原文标题**：『图灵完备』完全攻略之处理器架构（四）
> **作者 / 博客**：鎏柏鱼（[C_LBY's BLOG](https://c-lby.top/)）
> **原文链接**：<https://c-lby.top/2024/Turing-Complete-4>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

我发现上面的关卡写完之后，前面的也会同步，所以直接展示图灵完备那一关，并且展示各个元件好了。至此，你完成了一台可运行的计算机。

## OVERTURE架构

![图灵完备](./images/01.webp)

### 指令解码器

位于架构上方

![DEC](./images/02.webp)

### 条件跳转

架构左下角

![COND](./images/03.webp)

### 算数引擎

ALU，位于架构右上角

![ALU](./images/04.webp)

本博客采用 [知识共享署名-非商业性使用-相同方式共享 4.0
国际许可协议(CC BY-NC-SA 4.0) 发布.](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh)
因本人技术水平和知识面有限, 内容如有纰漏或者需要修正的地方, 欢迎大家指正。转载请注明来自[C_LBY's blog](https://c-lby.github.io)！
