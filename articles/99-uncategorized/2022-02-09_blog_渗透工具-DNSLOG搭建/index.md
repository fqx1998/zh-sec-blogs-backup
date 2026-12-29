---
title: 【渗透工具】DNSLOG搭建
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/02/%E3%80%90%E6%B8%97%E9%80%8F%E5%B7%A5%E5%85%B7%E3%80%91dnslog%E6%90%AD%E5%BB%BA
published_at: '2022-02-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 工具
- 渗透
- viper
summary: Dnslog相信渗透的都不陌生，但我只是在Apache Log4j后才意识到这东西是有多好用 但是有些时候，知…
license: 版权归原作者所有
content_hash: sha256:b0748c9d1ddfd59a1e4230ac7a2043a3b400da03c900dd0150e2675a5e12f298
---

> **原文标题**：【渗透工具】DNSLOG搭建
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/02/%E3%80%90%E6%B8%97%E9%80%8F%E5%B7%A5%E5%85%B7%E3%80%91dnslog%E6%90%AD%E5%BB%BA>
> **发布日期**：2022-02-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Dnslog相信渗透的都不陌生，但我只是在`Apache Log4j`后才意识到这东西是有多好用
但是有些时候，知名的[dnslog.cn](/dnslogcn "dnslog")网站就会崩溃。
既然这样，干脆就自己搭一个，但是过程十分艰辛。
由于我设置了`@*`解析，我就不需要再对`ns1.xxx.cn/ns2.xxx.cn`进行解析
具体如下

![](./images/01.webp)

![](./images/02.webp)

然后我们就接着物色`dnslog`平台
[一个非常古老的BugScanTeam的DNSLOG](https://github.com/BugScanTeam/DNSLog/ "一个非常古老的BugScanTeam的DNSLOG")
于是乎，调了好久，6年前的代码，还要改cdn，还要改ssl（开发组历史遗留问题）
最后改完了，发现一直301，查看issue才发现要修改

```
SECURE_SSL_REDIRECT = False
```

然而，无论怎么修改数据库，还是进不去他的管理界面！
之后只好另谋出路，最后找到这个
[编译好的GO语言的DNSLOG](https://github.com/lanyi1998/DNSlog-GO)
再配上万能的堡塔和Nginx反代

![](./images/03.webp)

在经历了2h的磨难后

![](./images/04.webp)

对了最后记得开放UDP53端口(DNS服务)
开始休息了~
