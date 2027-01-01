---
title: '击碎共识: 从 Raft Leader 劫持到分布式系统接管'
author: X1r0z
blog_name: X1r0z Blog
blog_url: https://exp10it.io/
source_url: https://exp10it.io/posts/breaking-consensus-from-raft-leader-hijacking-to-distributed-system-takeover
published_at: '2025-03-03'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- Java
- Raft
- Deserialization
summary: '击碎共识: 从 Raft Leader 劫持到分布式系统接管'
license: 版权归原作者所有
content_hash: sha256:c1ff686273335462ed9b5158166087d9201825faade233564efc8a253ab4859c
---

> **原文标题**：击碎共识: 从 Raft Leader 劫持到分布式系统接管
> **作者 / 博客**：X1r0z（[X1r0z Blog](https://exp10it.io/)）
> **原文链接**：<https://exp10it.io/posts/breaking-consensus-from-raft-leader-hijacking-to-distributed-system-takeover>
> **发布日期**：2025-03-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

跟 [@yulate](https://www.yulate.com/) 师傅一块在 2025 阿里白帽大会上整了个议题

## 主要内容

1. Raft 协议以及 Raft Leader 抢占攻击手法的介绍
2. 结合多个 Java 组件的漏洞展示完整的 RCE 利用链
3. 给出了防范该类攻击手法的缓解措施与建议

## 议题 PPT

<https://github.com/X1r0z/presentations>

## 议题文字版

<https://www.yulate.com/post/yZCzSbTp9M>
