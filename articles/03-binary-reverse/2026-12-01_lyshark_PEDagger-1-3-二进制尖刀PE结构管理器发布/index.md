---
title: PEDagger 1.3 二进制尖刀PE结构管理器发布
author: lyshark
blog_name: LYSHARK®
blog_url: https://www.lyshark.com/
source_url: https://www.lyshark.com/post/580bbdfe.html
published_at: '2026-12-01'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 项目发布
summary: PEDagger（二进制尖刀）是一款永久免费的PE文件管理工具、通过把 Windows PE32/PE32+ 的静态解析与改写封装成 HTTP 服务的能力底座，项目采用 C++ 开发，共包含 28 个源文件，有效代码量 30441
  行，并提供 158 个接口、覆盖14类PE结构解析能力，并原生提供MCP服务端工具，不同...
license: 版权归原作者所有
content_hash: sha256:7420869b4797c1228d814c7c16c3aa9e470363ceb961164a8ca352d5f0325478
---

> **原文标题**：PEDagger 1.3 二进制尖刀PE结构管理器发布
> **作者 / 博客**：lyshark（[LYSHARK®](https://www.lyshark.com/)）
> **原文链接**：<https://www.lyshark.com/post/580bbdfe.html>
> **发布日期**：2026-12-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

PEDagger（二进制尖刀）是一款永久免费的PE文件管理工具、通过把 Windows PE32/PE32+ 的静态解析与改写封装成 HTTP 服务的能力底座，项目采用 C++ 开发，共包含 28 个源文件，有效代码量 30441 行，并提供 158 个接口、覆盖14类PE结构解析能力，并原生提供MCP服务端工具，不同于点选式 PE 工具，它把查看与修改结构都做成可编排的调用，一次请求取回头、节表、导入导出、资源、重定位与签名信息，在内存镜像里改节区、打补丁、重建布局Save才落盘，Revert 可回滚，并搭配系统托盘后台常驻能力，适配长期稳定运行场景。

- 当前版本: 1.3.0 Release version (2026/12/01 16:30)
- 编程环境：Visual Studio 2013
- 编程语言：C/C++
- 运行平台：Windows
- 官方网站: [https://pedagger.lyshark.com](https://pedagger.lyshark.com/)
- 版本记录: <https://github.com/lyshark/PEDagger/releases>

## 🚀 核心能力亮点

- 统一调用契约：合计 158 个接口，统一使用 `interface` + `params` + `session` 请求结构，默认 `X-Auth-Token` 鉴权
- PE 结构全覆盖：支持 PE 头、节表、导入导出、资源、重定位、TLS、调试、CLR、加载配置、附加数据等读写
- 内存事务机制：修改仅作用于内存镜像，支持节区增删、内存补丁、布局重建、校验和更新；`Save` 落盘、`Revert` 回滚
- 配套分析能力：集成 Capstone 反汇编、RVA/FOA/VA 地址换算、特征码检索、哈希、Authenticode 签名审计
- AI 适配：158 个接口映射 160 个 MCP 工具，支持 stdio/HTTP/SSE；只读模式开放 95 个工具
- 会话管理：多会话并行隔离，空闲 600 秒自动回收

## 🎯 典型应用场景

- 恶意样本批量体检，输出 JSON/CSV 结构化报告
- CI 流水线 PE 合规卡口，校验对齐、校验和、调试标记等
- PE 结构改写、补丁修改、重定位重建，另存对比验证
- 对接 AI 客户端，通过 MCP 用自然语言分析 PE 样本
- PE 原理教学、二进制安全研究

欢迎提出宝贵意见！
