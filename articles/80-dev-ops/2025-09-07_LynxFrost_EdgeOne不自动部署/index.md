---
title: EdgeOne不自动部署
author: LynxFrost
blog_name: RF极客日志
blog_url: https://blog.itrf.cn/
source_url: https://blog.itrf.cn/posts/6931
published_at: '2025-09-07'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- EdgeOne
- 编程技术
- 软件开发
- 前端开发
- 后端开发
- 算法设计
- 开源项目
- 个人博客
- 人工智能
- 大数据
- 云计算
- 移动应用开发
summary: EdgeOne 不会自动触发部署，更新仓库内容，EdgeOne不会自动部署。
license: 版权归原作者所有
content_hash: sha256:e774a932fba05dbbb00426005fc20d519e4a498fa6b4d7ed567e13b34c25a15e
---

> **原文标题**：EdgeOne不自动部署
> **作者 / 博客**：LynxFrost（[RF极客日志](https://blog.itrf.cn/)）
> **原文链接**：<https://blog.itrf.cn/posts/6931>
> **发布日期**：2025-09-07 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[学习心得](/categories/%E5%AD%A6%E4%B9%A0%E5%BF%83%E5%BE%97/)[零碎知识](/tags/%E9%9B%B6%E7%A2%8E%E7%9F%A5%E8%AF%86/)LynxFrost2025-09-072026-10-24

## 现象复现

绑定 GitHub 仓库，推送到`page`分支(非主分支)，EdgeOne 不会自动触发部署；更新仓库内容，EdgeOne不会自动部署。

> 注意在项目设置中正确配置域名所对应的分支

## 修复方案

### 方案 1：原生 Git 集成（Webhook 方式，优先）

1. EdgeOne 断开 Git 关联
2. GitHub 应用`EdgeOne Makers`授权，确保该仓库拥有权限
3. EdgeOne 重新绑定仓库，生产分支指定`page`，开启自动部署
4. 确认 GitHub 仓库出现 EdgeOne Webhook
5. push 代码到`page`分支，观察`Recent Deliveries`和 EdgeOne 部署列表

### 方案 2：兜底方案（原生 Webhook 持续异常时使用）

绕过 GitHub 仓库 Webhook，使用**部署钩子 + GitHub Action**

1. EdgeOne 项目设置 → 部署钩子，创建钩子，复制 POST 地址
2. 在仓库新建`.github/workflows/edgeone-deploy.yml`，监听`page`分支 push，调用该 POST 地址触发部署。

> 由 GitHub Action 主动调用接口触发部署，不再依赖仓库 webhook。
