---
title: 更丝滑的使用SageMath
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/geng-si-hua-de-shi-yong-sagemath
published_at: '2024-12-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Sage
summary: Linux VScode + SageMath WSL视为Linux，应该可以相同方法使用 Vscode安装SageMath Enhanced插件 github https://github.com/n WN/sagemath
  vscode enhanced 该插件提供了sage代码高亮，缓存文件自动清理等功能 直接新
license: 版权归原作者所有
content_hash: sha256:a39b05400d0c762dc646daf6a0094b5888221331ec6f5d3df36d419e2cf08133
---

> **原文标题**：更丝滑的使用SageMath
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/geng-si-hua-de-shi-yong-sagemath>
> **发布日期**：2024-12-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Linux

### VScode + SageMath

WSL视为Linux，应该可以相同方法使用

- Vscode安装SageMath Enhanced插件-[github](https://github.com/n-WN/sagemath-vscode-enhanced)
- 该插件提供了sage代码高亮，缓存文件自动清理等功能
- 直接新建 .sage文件然后在vscode中正常编辑
- 右上角点击Run SageMath File即可调试

## Windows

### VScode + Jupyter + SageMath

- 由于在Windows上不能通过命令行窗口直接运行sage文件，这就导致了上述的插件解决方法无法奏效。
- 这里的解决方法是使用VScode远程连接Jupyter内核
- 由于每次打开Jupyter内核都会生成token，VScode需要反复重新连接
- 对SageMath 9.3 Notebook快捷方式属性修改
- 在目标末尾加上`--NotebookApp.token='' --no-browser`
- 双击打开后用VScode连接Jupyter内核`http://localhost:8888/`
