---
title: 一款轻量RSS阅读器 ：selfoss
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/81
published_at: '2022-03-11'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Hugo
- FixIt
- 知识
summary: '##介绍 RSS(Really Simple Syndication)简易信息聚合（也叫聚合内容）是一种基于XML的标准，在互联网上被广泛采用的内容包装和投递协议。 可以像报纸一样订阅你个人喜爱的内容。 selfoss是一款网页rss阅读器，部署简单，功能丰富。
  ##docker部署 拉取镜像部署 docker run...'
license: 版权归原作者所有
content_hash: sha256:d8c04657bfffb3576495ee07c953df8cdc7321617c71126a0809c7b2c1b0fceb
---

> **原文标题**：一款轻量RSS阅读器 ：selfoss
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/81>
> **发布日期**：2022-03-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2025-01-31，文中内容可能已过时。

##介绍
RSS(Really Simple Syndication)简易信息聚合（也叫聚合内容）是一种基于XML的标准，在互联网上被广泛采用的内容包装和投递协议。
可以像报纸一样订阅你个人喜爱的内容。
**selfoss**是一款网页rss阅读器，部署简单，功能丰富。
##docker部署
拉取镜像部署

```
docker run
    --name selfoss
    -d
    -p 8000:8888
    -e CRON_PERIOD=30m
    -v /root/selfoss:/selfoss/data hardware/selfoss
```

分别是访问端口8000，自动刷新间隔30min，以及数据存储目录
配置文件和数据存放在`/root/selfoss`

想追加登录用户和密码，访问ip:8000/password生成哈希密码，
编辑`/root/selfoss/config.ini`文件

> username=moerats
> password=kjl1289$swpaf4JPllpKJQp94h/LF1
> 保存后重启docker即可

[![selfoss](http://blog.shenghuo2.top/usr/uploads/2022/03/2673900952.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/2673900952.png?size=large)
