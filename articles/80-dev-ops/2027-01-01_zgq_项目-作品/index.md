---
title: 项目 & 作品
author: zgq
blog_name: gq's blog
blog_url: https://zgq.me/
source_url: https://zgq.me/works
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- zgq354
- gq
- react
- typescript
- javascript
- nodejs
- web development
summary: 关于 gq 做过的东西
license: 版权归原作者所有
content_hash: sha256:6519c18641d9dbfa5a353699457f87334153117fcf48f265154ac4cd33965818
---

> **原文标题**：项目 & 作品
> **作者 / 博客**：zgq（[gq's blog](https://zgq.me/)）
> **原文链接**：<https://zgq.me/works>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 个人数字基建

围绕长期上下文沉淀与 Agent 协作，构建不绑定单一工具或模型的个人知识基础设施。

### qbase

本地优先、AI 友好的个人知识库框架。在文件系统上以 Git 承载 Markdown 文本、以独立内容寻址素材库承载图片与附件，裸 Obsidian 零插件开箱可读；通过标准 `AGENTS.md` 与 `qbase-vault` Agent Skill 兼容主流 AI Agent，将编辑器与模型退回可替换视图层。

[官网与文档](https://qbase.zgq.me/) · [源码仓库](https://github.com/zgq354/qbase) · [快速上手](https://qbase.zgq.me/quickstart.html)

延伸阅读：[从知识管理到个人数字基建](/posts/personal-digital-infrastructure/)

---

## Agentic Fullstack Engineering

探索 Agent 驱动的全栈 Web 应用交付，涵盖工程约束、验证反馈与可复用组件。

### DS Demo

桌面与移动端 Design System 及交互运行时演练场，覆盖 Design Token、基础组件、同构骨架屏、自适应壳层与栈式手势导航。

[在线体验](https://ds.zgq.me/)（公开 live demo，源码暂未开源）

### FWA Kit

全栈 Web App 工程工具集（monorepo，`0.1.0-beta`），已在弦音地图、DS Demo 等应用中落地：

- [**Local Edge**](https://www.npmjs.com/package/@fullstack-webapp/local-edge)：接入 Vite 构建与 Service Worker，将 PWA 作为可离线保存、原子更新的应用包运行，默认离线启动、后台静默更新。[demo](https://github.com/fullstack-webapp/fwa-kit/tree/main/apps/local-edge-demo)
- [**Document Shell**](https://www.npmjs.com/package/@fullstack-webapp/document-shell)：构建时编译与运行时同构的静态外壳，消除启动白屏并在真实界面就绪后平滑交接。[接入指南](https://github.com/fullstack-webapp/fwa-kit/blob/main/packages/document-shell/docs/integration.md)

[源码仓库](https://github.com/fullstack-webapp/fwa-kit)

### 弦音地图

通过麦克风、触控或 MIDI 输入，将音高实时映射到吉他指板、钢琴键盘与五线谱，帮助初学者建立听觉、手感与谱面的联系。以 Agentic Engineering 方式一天跑通首个原型（Web Audio、SVG、MIDI 与 Basic Pitch 多音转录），上线后持续完善边界、测试与 Local Edge 离线能力。

[在线体验](https://fret-app.zgq.me/) · [源码](https://github.com/zgq354/fret-app) · [技术架构](https://github.com/zgq354/fret-app/blob/main/docs/architecture.md)

---

## 0xFFFF 社区

[0xFFFF](https://0xffff.one/) 是面向计算机自学者与技术人的在线社区，自 2018 年起持续维护。

- **论坛与社群**：承载技术分享、长期讨论与日常群聊，曾组织多期线上线下技术小聚。[论坛](https://0xffff.one/) · [活动与项目](https://0xffff.one/t/events-and-projects)
- **技术维护**：维护 Flarum 定制版本 [Flarum 0x](https://github.com/0xffff-one/flarum-0x) 及 Docker、CDN、S3、Redis 队列等运行环境。
- **Wiki 与共学**：维护 [0xFFFF Wiki](https://wiki.0xffff.one/) 与 [CS 入门指南](https://wiki.0xffff.one/getting-started/)，曾组织 Missing Semester、CS50 等课程共学。[Missing Semester](https://0xffff.one/d/1159) · [CS50](https://0xffff.one/d/1028)

---

## 早期作品

学生时代的个人项目，围绕建站与内容工具展开：

- [**Weibo to RSS**](https://github.com/zgq354/weibo-rss)：基于 Node.js 与 LevelDB 的轻量微博 RSS 生成器。
- [**Typecho Theme Next**](https://github.com/zgq354/typecho-theme-next)：Hexo NexT.Mist 主题的 Typecho 移植版，补齐评论、分类、归档与标签页。
- [**APlayer Typecho Plugin**](https://github.com/zgq354/APlayer-Typecho-Plugin)：Typecho 音乐播放器插件，支持短代码插入歌曲、歌词与网易云音乐。

[更多 GitHub 项目](https://github.com/zgq354)
