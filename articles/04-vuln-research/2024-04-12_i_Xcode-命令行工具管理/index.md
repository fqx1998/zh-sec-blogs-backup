---
title: Xcode 命令行工具管理
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/04/xcode-cli
published_at: '2024-04-12'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- Fun
summary: 安装 Command Line Tools 版本 1 xcode-select --install 或者 App Store 安装 Xcode 显示当前生效的 Xcode 版本 1 xcode-select --print-path
  切换至 Xcode App Store 版本 1 sudo xcode-select...
license: 版权归原作者所有
content_hash: sha256:867cb510b6704d2ef70523c44cee7d4d38d891bb4ea8bb493633214736a0c1f2
---

> **原文标题**：Xcode 命令行工具管理
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/04/xcode-cli>
> **发布日期**：2024-04-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

April 12, 2024

[#Fun](/tags/Fun/)

4 min read

安装 `Command Line Tools` 版本

```shell
xcode-select --install
```

或者 `App Store` 安装 `Xcode`

显示当前生效的 `Xcode` 版本

```shell
xcode-select --print-path
```

切换至 `Xcode App Store` 版本

```shell
sudo xcode-select -s /Applications/Xcode.app/Contents/Developer
```

切换至 `Command Line Tools` 版本

```shell
sudo xcode-select -s /Library/Developer/CommandLineTools
```

[#Fun](/tags/Fun/)

### Similar articles:

- [配置 MitMProxy](/2024/04/mitmproxy-setup/)
- [在 VS Code 中优化 C++ 开发环境](/2024/03/cpp-vscode/)
- [MIFARE Classic EV1 1K Crad 探索、复制、与解密](/2023/12/mifare-classic-ev1-1k/)
- [有锁卡贴 iPhone 配合 Apple Watch 的一些问题](/2023/12/luckingi-phone/)
- [[CVE-2014-3529] Excel XXE](/2023/11/xxe/)
