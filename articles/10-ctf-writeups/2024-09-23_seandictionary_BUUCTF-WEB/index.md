---
title: BUUCTF-WEB
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/buuctf-web
published_at: '2024-09-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- BUUCTF
- Web
- WriteUp
summary: 1.\ 极客大挑战 2019\ EasySQL SQL注入 在输入的时候，先用1“，1‘，1测试SQL语句闭合方式，只有1’出现SQL报错 发现闭合方式是单引号（一般情况为单引号） 注入 1' or True 得到flag{938bf795
  3f35 4edd abd3 b23640b93d11}
license: 版权归原作者所有
content_hash: sha256:f0476680a690955880665e36e1fe1985faf92b51a78746c0290a58169ae86672
---

> **原文标题**：BUUCTF-WEB
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/buuctf-web>
> **发布日期**：2024-09-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1.[极客大挑战 2019]EasySQL

- SQL注入
- 在输入的时候，先用1“，1‘，1测试SQL语句闭合方式，只有1’出现SQL报错
- 发现闭合方式是单引号（一般情况为单引号）
- 注入`1' or True #`
- 得到flag{938bf795-3f35-4edd-abd3-b23640b93d11}
