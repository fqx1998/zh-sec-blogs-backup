---
title: Arjun入门
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/19/Arjun%E5%85%A5%E9%97%A8
published_at: '2024-01-19'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 渗透测试
summary: Arjun入门检测可能的传参变量，例如id等： 1arjun -u http://www.wangehacker.cn/sqli-labs/Less-1/ 可指定某种方式，如GET POST JSON XML等。 1arjun
  -u http://www.wangehacker.cn/sqli-labs/Less-1/...
license: 版权归原作者所有
content_hash: sha256:eb41c871f26519f68e467486b68b83047c95b67224fc0a1e10ed845c7dc53256
---

> **原文标题**：Arjun入门
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/19/Arjun%E5%85%A5%E9%97%A8>
> **发布日期**：2024-01-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

检测可能的传参变量，例如id等：

```bash
arjun -u http://www.wangehacker.cn/sqli-labs/Less-1/
```

可指定某种方式，如GET POST JSON XML等。

```bash
arjun -u http://www.wangehacker.cn/sqli-labs/Less-1/ -m POST
```

多线程，默认2：

```bash
arjun -u http://www.wangehacker.cn/sqli-labs/Less-1/ -t 10
```

自定义标头：

```bash
arjun -u http://www.wangehacker.cn/sqli-labs/Less-1/ --headers "Accept=Language: en-US\nCookie: null"
```

控制查询块大小，可能最多达到500个参数而达到服务器最大URL长度限制，例如限制到250：

```bash
arjun -u http://www.wangehacker.cn/sqli-labs/Less-1/ -c 250
```
