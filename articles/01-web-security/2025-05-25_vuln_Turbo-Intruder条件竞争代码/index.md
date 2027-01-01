---
title: Turbo Intruder条件竞争代码
author: vuln
blog_name: Ca1s1'Blog
blog_url: https://vuln.top/
source_url: https://vuln.top/posts/burpsuiteturbointruder
published_at: '2025-05-25'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- Burpsuite
summary: 'Turbo Intruder 条件竞争 不知道哪个版本Turbo Intruder少了这个默认的模版记录下。 def queueRequests(target, wordlists): engine = RequestEngine(endpoint=target.endpoint,
  concurrentConnecti...'
license: 版权归原作者所有
content_hash: sha256:277b90f71e4306f9b97bfc22a36a44a75a2359ec6119afe4ef8f6b2457133ee3
---

> **原文标题**：Turbo Intruder条件竞争代码
> **作者 / 博客**：vuln（[Ca1s1'Blog](https://vuln.top/)）
> **原文链接**：<https://vuln.top/posts/burpsuiteturbointruder>
> **发布日期**：2025-05-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Turbo Intruder[⌗](#turbo-intruder)

## 条件竞争[⌗](#条件竞争)

不知道哪个版本Turbo Intruder少了这个默认的模版记录下。

```
def queueRequests(target, wordlists):
    engine = RequestEngine(endpoint=target.endpoint,
                           concurrentConnections=30,
                           requestsPerConnection=100,
                           pipeline=False
                           )

    # the 'gate' argument blocks the final byte of each request until openGate is invoked
    for i in range(30):
        engine.queue(target.req, target.baseInput, gate='race1')

    # wait until every 'race1' tagged request is ready
    # then send the final byte of each request
    # (this method is non-blocking, just like queue)
    engine.openGate('race1')

    engine.complete(timeout=60)

def handleResponse(req, interesting):
    table.add(req)
```
