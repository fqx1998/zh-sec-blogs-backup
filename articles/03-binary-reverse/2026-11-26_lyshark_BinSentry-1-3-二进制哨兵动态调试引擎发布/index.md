---
title: BinSentry 1.3 二进制哨兵动态调试引擎发布
author: lyshark
blog_name: LYSHARK®
blog_url: https://www.lyshark.com/
source_url: https://www.lyshark.com/post/c20d3ead.html
published_at: '2026-11-26'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 项目发布
summary: 二进制哨兵（BinSentry）是首款面向 AI Agent 智能化场景的原生动态调试引擎，聚焦解决传统调试工具无法被智能体直接调用、接口非标准化、协同与规模化能力不足等问题。项目底层核心采用 C++ 开发，共包含 156 个源文件，有效代码量
  99854 行。产品以调试能力接口化、大模型调用原生化为核心设计理念，完整...
license: 版权归原作者所有
content_hash: sha256:69beb44c8c2b4bbaf098b5bcd586c1590cfb373a6195027c7a4189c0ee6ff573
---

> **原文标题**：BinSentry 1.3 二进制哨兵动态调试引擎发布
> **作者 / 博客**：lyshark（[LYSHARK®](https://www.lyshark.com/)）
> **原文链接**：<https://www.lyshark.com/post/c20d3ead.html>
> **发布日期**：2026-11-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

二进制哨兵（BinSentry）是首款面向 AI Agent 智能化场景的原生动态调试引擎，聚焦解决传统调试工具无法被智能体直接调用、接口非标准化、协同与规模化能力不足等问题。项目底层核心采用 C++ 开发，共包含 156 个源文件，有效代码量 99854 行。产品以调试能力接口化、大模型调用原生化为核心设计理念，完整封装 500 个通用调试接口，将专业级进程调试、逆向分析、内存操作、反汇编、样本追踪等能力，封装为 HTTP+JSON 标准化工具接口；同时内置标准 MCP Server 并支持多传输协议接入，专门面向 Windows x86/x64 平台提供原生调试支持。大模型与 AI Agent 无需适配复杂调试交互，即可像调用普通服务接口一样，自主驱动分析等任务，最大化释放安全专家生产力，实现逆向分析效率指数级提升。

- 当前版本: 1.3.0 Release version (2026/11/26 19:50)
- 编程环境：Visual Studio 2013
- 编程语言：C/C++
- 调试支持平台：Windows
- 官方网站: [https://sentry.lyshark.com](https://sentry.lyshark.com/)
- 版本记录: <https://github.com/lyshark/BinSentry/releases>

## ✨ v1.3.0 核心更新与能力亮点

**标准化 MCP 多传输接入**

内置完整 MCP Server，支持 stdio、SSE、Streamable HTTP、auto 四种传输模式，可适配 Claude Desktop、Cursor、Cline 等主流 MCP 客户端；既可本地由客户端拉起，也可作为独立远程 HTTP 服务接入分布式智能体。默认服务端口 8000，支持通过命令行参数、环境变量自定义地址、端口与密钥。

**500 个通用调试接口，13 大类能力全覆盖**

全部调试能力拆分为 13 大类 API，合计 500 个通用调试接口，包含 441 个具名工具 + 59 个通用调用入口，附带标准化参数 Schema，原生支持 AI Agent Function-Calling，覆盖 Windows x86/x64 调试全链路。

## 🎯 典型应用场景

- Windows x86/x64 二进制程序深度逆向分析、交叉引用梳理、PE 文件结构解析
- 漏洞挖掘、崩溃复现、定点断点验证、利用条件测试
- Windows 恶意样本自动化分析、脱壳辅助、行为追踪、内存取证
- 批量样本流水线、自动化回归测试、安全工具链集成

欢迎提出宝贵意见！
