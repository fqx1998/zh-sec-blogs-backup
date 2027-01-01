---
title: NexShell 1.9 大模型驱动的运维终端发布
author: lyshark
blog_name: LYSHARK®
blog_url: https://www.lyshark.com/
source_url: https://www.lyshark.com/post/6f5a5de0.html
published_at: '2026-11-26'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 项目发布
summary: NexShell 是一款永久免费、内置 AI Agent 的远程运维工作台，项目采用 C++ 开发，共包含 106 个源文件，有效代码量 47113 行。可用于服务器管理，支持 SSH、Telnet、串口 Console 三类连接协议，可接入云主机、Linux
  服务器、交换机、路由器等网络设备。和传统 SSH 客户端不...
license: 版权归原作者所有
content_hash: sha256:dbcd2874607106dac797057e3cf8c99cc2fae984b6913d682c99acd153f5830a
---

> **原文标题**：NexShell 1.9 大模型驱动的运维终端发布
> **作者 / 博客**：lyshark（[LYSHARK®](https://www.lyshark.com/)）
> **原文链接**：<https://www.lyshark.com/post/6f5a5de0.html>
> **发布日期**：2026-11-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

NexShell 是一款永久免费、内置 AI Agent 的远程运维工作台，项目采用 C++ 开发，共包含 106 个源文件，有效代码量 47113 行。可用于服务器管理，支持 SSH、Telnet、串口 Console 三类连接协议，可接入云主机、Linux 服务器、交换机、路由器等网络设备。和传统 SSH 客户端不同，它支持自然语言对话完成设备配置、环境维护、服务部署、批量巡检、故障排查等运维工作，解决运维人员命令记忆困难、故障定位慢、多工具切换繁琐等痛点；内置运维 AI Agent，支持对接 llama.cpp、Ollama、vLLM 等多达 11 种模型后端，本地模型可完全离线运行，也可接入兼容 OpenAI 协议的云端大模型，兼顾运维效率与数据安全，是运维管理的理想的工作平台。

- 当前版本: 1.9.126 Release version (2026/11/26 20:33)
- 编程环境：Qt Creator 4.7.2 (Enterprise)
- 编程语言：C/C++
- 运行平台：Windows
- 技术依赖：Qt 5.11 SDK、libssh2、SQLite、Windows DPAPI
- 官方网站: [https://nexshell.lyshark.com](https://nexshell.lyshark.com/)
- 版本记录: <https://github.com/lyshark/NexShell/releases>

## 🚀 核心能力亮点

**三协议合一终端，兼容服务器与网络设备**

- SSH：密码、公钥、键盘交互认证，支持跳板机、known_hosts 指纹校验、断线重连；
- Telnet：适配老旧网络设备，IAC 协商、窗口尺寸上报、本地回显、CRLF 切换；
- 串口 Console：直连 COM 口，波特率、校验位、流控可调，支持 Break、DTR、RTS 电平控制；
- 内置网络设备模板：Cisco / 华为 / H3C / 锐捷 / 通用，自动关闭分页、抓取配置、`show`/`display`自动翻页，AI 自动适配设备命令体系，不会错误下发 Linux 命令。

**一体化运维工具集，告别多软件拼凑**

- 双栏 SFTP：本地 / 远程并排浏览，拖拽上传下载，内置文本编辑器远端原子保存，支持递归传输、失败重试；
- 端口转发：本地转发、远程转发、SOCKS 动态转发，流量与连接数可视化；
- 广播批量执行：输入同步下发全部会话，AI 支持多主机并发巡检，结果汇总输出；
- 会话管理：SQLite 本地存储、分组、搜索，支持导入 OpenSSH 配置、会话 JSON 导入导出；
- 编码兼容：UTF-8、GBK、GB18030、Big5、Shift-JIS、EUC-KR 多编码实时切换。

**安全可控的 AI 运维 Agent（核心特色）**

- 只读命令直接执行，配置变更类命令必须人工确认；高危命令默认拦截；
- 两种交互模式：自然语言生成候选命令、命令报错自动解释并给出修复方案；
- 支持 Tab 本地补全、Shift+Tab 交给大模型智能补全；
- 11 类模型后端自由切换，支持完全离线本地大模型，敏感数据不主动外发；
- 设备会话独立命令白名单，默认仅放行查询类指令。

**全链路本地安全与审计**

- 凭据加密：密码、私钥口令、模型 Key 使用 Windows DPAPI 加密落盘，不存储明文；
- 主机指纹校验：指纹变更触发高危告警，防止中间人劫持；
- 审计日志：自动剥离 ANSI 转义序列、敏感信息脱敏；日志大小上限管控；
- 数据库自动备份：每日备份，保留最近 7 份快照，支持一键导出诊断包；
- 数据边界清晰：会话、凭据、记忆、日志全部保存在本机，仅在你主动选择云端模型时，终端上下文才会发送至你配置的接口地址。

## 🎯 典型应用场景

- 云主机、Linux 服务器日常运维、文件传输、跳板内网访问、批量巡检；
- 机房交换机、路由器等网络设备通过 SSH/Telnet/Console 配置、信息采集；
- 隔离内网、离线环境运维，本地部署大模型实现无外网 AI 辅助排错；
- 运维新人学习服务器与网络设备命令，降低上手门槛。

欢迎提出宝贵意见！
