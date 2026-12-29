---
title: Kivy笔记
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/25/Kivy%E7%AC%94%E8%AE%B0
published_at: '2023-10-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- GUI开发
summary: Kivy笔记配置虚拟环境安装虚拟环境 1pip install virtualenv 创建新虚拟环境 1python -m venv myenv 启动虚拟环境 1venv/Scripts/active.bat 退出虚拟环境 1deactivate.bat
  Kivy安装依赖项及Kivy安装 1234pip install...
license: 版权归原作者所有
content_hash: sha256:9e7268364b39c5642e1692cdd9feb8d33c9696a4f1269b456c05a98af04ddeda
---

> **原文标题**：Kivy笔记
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/25/Kivy%E7%AC%94%E8%AE%B0>
> **发布日期**：2023-10-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 配置虚拟环境

安装虚拟环境

```bash
pip install virtualenv
```

创建新虚拟环境

```bash
python -m venv myenv
```

启动虚拟环境

```bash
venv/Scripts/active.bat
```

退出虚拟环境

```bash
deactivate.bat
```

## Kivy安装

依赖项及Kivy安装

```bash
pip install docutils pygments pypiwin32 kivy_deps.sdl2==0.1.22 kivy_deps.glew==0.1.12
pip install kivy_deps.angle==0.3.3
pip install kivy
pip install kivy_examples
```
