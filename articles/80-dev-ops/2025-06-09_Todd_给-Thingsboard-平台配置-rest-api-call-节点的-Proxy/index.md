---
title: 给 Thingsboard 平台配置 rest api call 节点的 Proxy
author: Todd
blog_name: 去找Todd
blog_url: https://blog.findtodd.com/
source_url: https://blog.findtodd.com/2025/06/09/note-thingsboard-proxy-for-rest-api-call
published_at: '2025-06-09'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Hexo Theme Keep
summary: 把生命浪费在美好的事物上
license: 版权归原作者所有
content_hash: sha256:001175d740dc5a1fa77a30caf4013a91d7a5ce05da070807dd566cfaf78344a2
---

> **原文标题**：给 Thingsboard 平台配置 rest api call 节点的 Proxy
> **作者 / 博客**：Todd（[去找Todd](https://blog.findtodd.com/)）
> **原文链接**：<https://blog.findtodd.com/2025/06/09/note-thingsboard-proxy-for-rest-api-call>
> **发布日期**：2025-06-09 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Thingsboard 的官网手册里并没有关于如何给 rest api call 设置 proxy 的说明。
虽然 提供了 `Enable proxy` 的设置，但是设置了并没有卵用。
只能再开启 `Use system proxy settings` 的设置。
然后需要给 Thingsboard 的配置文件添加 proxy 的设置。我是用的 Docker 需要配置：

```yaml
# JVM 选项
JAVA_OPTS: "${JAVA_OPTS:--Xms1G -Xmx2G -Djava.security.egd=file:/dev/urandom -Dhttp.proxy=192.168.1.100 -Dhttp.proxyPort=80 -Dhttps.proxyHost=192.168.1.100 -Dhttps.proxyPort=80}"
```

就行了。 然后就可以愉快的使用 rest api call 了。
