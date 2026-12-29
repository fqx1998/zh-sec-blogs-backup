---
title: Android反调试
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/11/14/Android%E5%8F%8D%E8%B0%83%E8%AF%95
published_at: '2023-11-14'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- 移动安全
summary: Android反调试12345678protected void onCreate(Bundle arg4){ ApplicationInfo v1=this.getApplicationInfo(); int v2=v1.flags&2;
  v1.flag2=v2; if(v2!=0){ Process.killPro...
license: 版权归原作者所有
content_hash: sha256:e591b21bc8ac2cfe4eef89e104833c5af071599e89263c58caea49096719206b
---

> **原文标题**：Android反调试
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/11/14/Android%E5%8F%8D%E8%B0%83%E8%AF%95>
> **发布日期**：2023-11-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```java
protected void onCreate(Bundle arg4){
    ApplicationInfo v1=this.getApplicationInfo();
    int v2=v1.flags&2;
    v1.flag2=v2;
    if(v2!=0){
        Process.killProcess(Process.myPid());
    }
}
```
