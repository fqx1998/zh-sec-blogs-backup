---
title: VirtualSandboxManager 1.0 虚拟化控制器测试版发布
author: lyshark
blog_name: LYSHARK®
blog_url: https://www.lyshark.com/
source_url: https://www.lyshark.com/post/25c52631.html
published_at: '2026-11-20'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 项目发布
summary: Virtual Sandbox Manager 是一款永久免费的虚拟化沙盒控制工具，项目共包含 34 个文件，有效代码 31257 行，基于 C/C++ 开发，依托 Oracle VirtualBox 7.2 开发工具包构建，是面向底层驱动调试场景的虚拟化沙盒控制器。软件将原生虚拟化管理能力封装为一套独立的本地
  HTT...
license: 版权归原作者所有
content_hash: sha256:73956709242387cd81738d2e7c58b5fe022e4ed20b4f533ced4f43325d83f64a
---

> **原文标题**：VirtualSandboxManager 1.0 虚拟化控制器测试版发布
> **作者 / 博客**：lyshark（[LYSHARK®](https://www.lyshark.com/)）
> **原文链接**：<https://www.lyshark.com/post/25c52631.html>
> **发布日期**：2026-11-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Virtual Sandbox Manager 是一款永久免费的虚拟化沙盒控制工具，项目共包含 34 个文件，有效代码 31257 行，基于 C/C++ 开发，依托 Oracle VirtualBox 7.2 开发工具包构建，是面向底层驱动调试场景的虚拟化沙盒控制器。软件将原生虚拟化管理能力封装为一套独立的本地 HTTP 接口服务，同时内置专属 MCP Server 服务端，把 MCP 协议能力和虚拟机控制能力深度打通，支持大模型直接调用、管控沙盒虚拟机。

传统开发方式中，开发者想要操控 VirtualBox，需要编写复杂的 COM 组件调用代码；使用本软件后，用户仅需向预设接口端点发送标准 JSON 请求，就可以调用内置的 478 项通用虚拟化操作能力，一站式完成虚拟机全生命周期管理：包含虚拟机新建、启动 、暂停、关机、硬件设备参数配置、客户机内部指令下发、运行状态采集、内存与磁盘取证等操作。

- 当前版本: 1.0.0 Beta version (2026/11/20 22:25)
- 编程工具：Visual Studio 2019
- 版本记录: <https://github.com/lyshark/VirtualSandboxManager/releases>

本项目主要作用是为后续的企业级杀毒软件、及EDR终端检测与响应系统驱动的开发、测试与调试而搭建自动化测试环境。底层内核驱动调试存在极高风险，错误的驱动代码极易直接触发系统蓝屏、崩溃，而通用大模型本身又不具备直接操作、接管、重置物理调试主机的能力，无法独立完成驱动调试闭环。

Virtual Sandbox Manager 正是为解决该痛点而设计，通过提供一套可由大模型自主接管的虚拟环境，让大模型直接获得虚拟机的完整调试控制权。当驱动测试运行触发蓝屏、异常崩溃时，可以自动保存现场、快速重置环境，无需人工介入恢复。在底层安全驱动开发场景下，该自动化控制器，是驱动级产品迭代、回归测试、异常捕获的最优测试基础设施。

欢迎提出宝贵意见！
