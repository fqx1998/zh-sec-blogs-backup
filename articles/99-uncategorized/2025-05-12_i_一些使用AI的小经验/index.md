---
title: 一些使用AI的小经验
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2025/05/ai-tips
published_at: '2025-05-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 需要删除所有注释（AI写的注释还是太细致入微了） 1 \/\/.* 或者 1 //.*?(?=\n|$) 会匹配到 URL，那么如何使其不匹配到 URL 呢？ 如果我们思路是向前检测是否存在 HTTP(S) 那么你会发现还有别的协议
license: 版权归原作者所有
content_hash: sha256:bf8ff2827ad1fc6962b7b4383436aa7467e173ea517a140d226670e61434515f
---

> **原文标题**：一些使用AI的小经验
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2025/05/ai-tips>
> **发布日期**：2025-05-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

May 12, 2025

4 min read

需要删除所有注释（AI写的注释还是太细致入微了）

```re
\/\/.*
```

或者

```re
//.*?(?=\n|$)
```

会匹配到 URL，那么如何使其不匹配到 URL 呢？

如果我们思路是向前检测是否存在 HTTP(S) 那么你会发现还有别的协议

其实只需要匹配：

要么一行刚开始就是 `//`

要么注释前会有空格，向前检测是否存在一个空格即可

```re
(^\/\/[^\r\n]*|\s\/\/[^\r\n]*)
```

---

删除后有很多空行，format（for cpp）

```bash
clang-format -i test.cpp
```
