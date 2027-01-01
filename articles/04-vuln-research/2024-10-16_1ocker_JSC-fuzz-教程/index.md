---
title: JSC fuzz 教程
author: 1ocker
blog_name: 1ocker的博客
blog_url: https://diaoqi129.github.io/
source_url: https://diaoqi129.github.io/2024/10/16/JSC%20fuzz%20%E6%95%99%E7%A8%8B
published_at: '2024-10-16'
archived_at: '2027-01-01'
category: 04-vuln-research
tags: []
summary: 挖个坑先
license: 版权归原作者所有
content_hash: sha256:4bedb33a0325a46577cf1c20a00077f5d3e287c8e89b9705abb0db596be11b24
---

> **原文标题**：JSC fuzz 教程
> **作者 / 博客**：1ocker（[1ocker的博客](https://diaoqi129.github.io/)）
> **原文链接**：<https://diaoqi129.github.io/2024/10/16/JSC%20fuzz%20%E6%95%99%E7%A8%8B>
> **发布日期**：2024-10-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 挖个坑先

[Previous

php代码审计初探，fastadmin代码审计记录](/2024/10/24/php%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E5%88%9D%E6%8E%A2%EF%BC%8Cfastadmin%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E8%AE%B0%E5%BD%95/ "php代码审计初探，fastadmin代码审计记录")

[Next

JS原型链污染](/2024/10/12/JS%E5%8E%9F%E5%9E%8B%E9%93%BE%E6%B1%A1%E6%9F%93-1/ "JS原型链污染")

![avatar](./images/01.webp)

1ocker

[Articles

11](/archives/)[Tags

0](/tags/)[Categories

0](/categories/)

[Follow Me](https://github.com/xxxxxx)

Announcement

web菜鸟不定期更新

Contents

Recent Post

[Windows 内核初探](/2025/03/30/Windows-%E5%86%85%E6%A0%B8%E5%88%9D%E6%8E%A2/ "Windows 内核初探")2025-03-30

[SyzKaller windows fuzz相关代码阅读](/2024/12/08/SyzKaller-windows-fuzz%E7%9B%B8%E5%85%B3%E4%BB%A3%E7%A0%81%E9%98%85%E8%AF%BB/ "SyzKaller windows fuzz相关代码阅读")2024-12-08

[NtFuzz阅读笔记](/2024/12/08/NtFuzz%E9%98%85%E8%AF%BB%E7%AC%94%E8%AE%B0/ "NtFuzz阅读笔记")2024-12-08

[SAGE论文阅读笔记](/2024/12/05/SAGE%E8%AE%BA%E6%96%87%E9%98%85%E8%AF%BB%E7%AC%94%E8%AE%B0/ "SAGE论文阅读笔记")2024-12-05

[从plt到ret2libc](/2024/12/01/%E4%BB%8Eplt%E5%88%B0ret2libc/ "从plt到ret2libc")2024-12-01
