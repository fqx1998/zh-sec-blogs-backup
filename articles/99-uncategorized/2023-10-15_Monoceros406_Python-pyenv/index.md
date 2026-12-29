---
title: Python-pyenv
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/15/Python-pyenv
published_at: '2023-10-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Python
summary: Python-pyenv这玩意巨难使，建议不要尝试 安装从Github上下载源码新建系统环境变量：PYENV PYENV_ROOT PYENV_HOME 均为.../pyenv-win添加用户环境变量：.../pyenv-win/shims和
  .../pyenv-win/bin打开pyenv-win\.versions...
license: 版权归原作者所有
content_hash: sha256:298c72c38cbef546f4a90a888b39754a8d17ae5634cfdb51da07375585976e7e
---

> **原文标题**：Python-pyenv
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/15/Python-pyenv>
> **发布日期**：2023-10-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**这玩意巨难使，建议不要尝试**

## 安装

从Github上下载源码
新建系统环境变量：`PYENV` `PYENV_ROOT` `PYENV_HOME` 均为`.../pyenv-win`
添加用户环境变量：`.../pyenv-win/shims`和 `.../pyenv-win/bin`
打开`pyenv-win\.versions-cache.xml` 把`https://www.python.org/ftp/python`替换为`https://registry.npmmirror.com/-/binary/python`
打开`pyenv-win\libexec\libs\pyenv-install-lib.vbs` 替换操作同上

## 命令

```bash
#查看pyenv版本，测试安装成功：
pyenv --version
#查看所有可安装的版本：
pyenv install --list
#列出已安装的所有版本：
pyenv versions
#安装特定版本：
pyenv install 3.7.10
#卸载特定版本：
pyenv uninstall 3.7.10
#创建shims，每次更新、pip后都要执行：
pyenv rehash
#全局默认版本：
pyenv global 3.7.10
#当前目录默认版本：
pyenv local 3.7.10
#当前shell会话临时版本（推荐）：
pyenv shell 3.7.10
```
